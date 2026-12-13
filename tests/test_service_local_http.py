"""Actual HTTP handler guards local credential preparation; fixtures only."""
import http.client
import json
import sys
from pathlib import Path
from threading import Thread
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'runtime'))
import dev_harness as app

TOKEN = '7' * 64


@pytest.fixture(autouse=True)
def _acplus_edition(monkeypatch):
    # The local service-mode guards are AC+ behaviour; exercise them in the edition
    # that actually ships Service Mode. The base AC edition's 404 gate is asserted
    # separately by test_ac_edition_hides_service_mode_endpoints.
    monkeypatch.setattr(app, 'SERVICE_MODE_AVAILABLE', True)


@pytest.fixture
def server(monkeypatch):
    monkeypatch.setattr(app, '_HOST_SESSION_TOKEN', TOKEN)
    instance = app.AscentHTTPServer(('localhost', 0), app.Handler)
    thread = Thread(target=instance.serve_forever, daemon=True)
    thread.start()
    yield instance
    instance.shutdown(); instance.server_close(); thread.join(timeout=5)


def request(server, method, path, *, token=None, body=None, origin=None):
    connection = http.client.HTTPConnection('localhost', server.server_address[1], timeout=3)
    headers = {'Content-Type': 'application/json'}
    if token is not None: headers['X-Ascent-Host-Token'] = token
    if origin is not None: headers['Origin'] = origin
    connection.request(method, path, json.dumps(body) if body is not None else None, headers)
    response = connection.getresponse()
    result = response.status, json.loads(response.read())
    connection.close()
    return result


@pytest.mark.parametrize('token', [None, '8'*64, 'bad', TOKEN + 'x'])
def test_native_client_without_host_secret_cannot_touch_store(server, monkeypatch, token):
    monkeypatch.setattr(app, '_host_credential_store', lambda: pytest.fail('unauthorized store access'))
    for method, path in [('GET', '/api/service-mode/local/status'), ('POST', '/api/service-mode/local/prepare')]:
        status, doc = request(server, method, path, token=token, body={'confirmed': True})
        assert status == 403 and doc['error'] == 'DESKTOP_HOST_SESSION_REQUIRED'


def test_confirmation_required_before_store_access(server, monkeypatch):
    monkeypatch.setattr(app, '_host_credential_store', lambda: pytest.fail('must not touch store'))
    status, doc = request(server, 'POST', '/api/service-mode/local/prepare', token=TOKEN, body={'confirmed': False})
    assert status == 409 and doc['error'] == 'LOCAL_PREPARATION_CONFIRMATION_REQUIRED'


def test_layout_receiver_requests_require_desktop_and_confirmation(server, monkeypatch):
    monkeypatch.setattr(app, '_receiver_service', lambda: pytest.fail('unconfirmed receiver access'))
    for method, path, body in [
        ('GET', '/api/widgets/layout/map-status', None),
        ('POST', '/api/widgets/layout/apply', {'confirm': True}),
    ]:
        status, doc = request(server, method, path, body=body)
        assert status == 403 and doc['error'] == 'DESKTOP_HOST_SESSION_REQUIRED'
    status, doc = request(server, 'POST', '/api/widgets/layout/apply', token=TOKEN, body={})
    assert status == 400 and doc['error'] == 'CONFIRMATION_REQUIRED'


def test_foreign_origin_with_token_still_refused(server, monkeypatch):
    monkeypatch.setattr(app, '_host_credential_store', lambda: pytest.fail('must not touch store'))
    assert request(server, 'POST', '/api/service-mode/local/prepare', token=TOKEN,
                   body={'confirmed': True}, origin='http://foreign.invalid')[0] == 403


def test_authorized_local_status_does_not_claim_receiver_access(server, monkeypatch):
    class Store:
        def status(self): return {'credential_present': False, 'receiver_access': False}
    monkeypatch.setattr(app, '_host_credential_store', Store)
    status, doc = request(server, 'GET', '/api/service-mode/local/status', token=TOKEN)
    assert status == 200 and doc['ok'] is True
    assert doc['receiver_access'] is False and doc['receiver_setup_available'] is False
    assert TOKEN not in json.dumps(doc)


def test_no_host_session_disables_even_matching_request(server, monkeypatch):
    monkeypatch.setattr(app, '_HOST_SESSION_TOKEN', '')
    monkeypatch.setattr(app, '_host_credential_store', lambda: pytest.fail('must not touch store'))
    assert request(server, 'GET', '/api/service-mode/local/status', token=TOKEN)[0] == 403


def test_host_proof_authenticates_backend_without_exposing_secret(server):
    import hmac, hashlib
    challenge = '9' * 64
    status, doc = request(server, 'GET', '/api/app/host-proof?challenge=' + challenge)
    assert status == 200
    assert doc == {'proof': hmac.new(TOKEN.encode(), ('ascent-host-proof:' + challenge).encode(), hashlib.sha256).hexdigest()}
    assert TOKEN not in json.dumps(doc)
    assert request(server, 'GET', '/api/app/host-proof?challenge=bad')[0] == 403
    same_origin = 'http://localhost:%s' % server.server_address[1]
    status, doc = request(server, 'GET', '/api/app/host-proof?challenge=' + challenge,
                          origin=same_origin)
    assert status == 403 and doc.get('error') == 'HOST_PROOF_UNAVAILABLE'


def test_settings_render_truth_and_escaping():
    import subprocess
    source = Path(__file__).resolve().parents[1]
    result = subprocess.run(['node', 'tests/service_local_preparation_render.cjs'], cwd=source, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_backend_disables_persistent_bytecode():
    # The actual packaged Windows workflow additionally checks the on-disk tree.
    assert app.sys.dont_write_bytecode is True


@pytest.mark.parametrize('method,path', [('GET','/api/service-mode/local/status'),
                                        ('POST','/api/service-mode/local/receiver/inspect')])
def test_widget_origin_without_token_cannot_reach_privileged_adapters(server, monkeypatch, method, path):
    monkeypatch.setattr(app,'_host_credential_store',lambda:pytest.fail('widget touched credentials'))
    monkeypatch.setattr(app,'_receiver_service',lambda:pytest.fail('widget acquired controller'))
    status, body = request(server,method,path,body={},origin='https://widget.invalid')
    assert status == 403 and TOKEN not in json.dumps(body)


def test_existing_credential_action_adopts_only_selected_legacy_pair(server, monkeypatch, tmp_path):
    from types import SimpleNamespace
    from ascent_core import service_credentials as credentials

    monkeypatch.setattr(app.local_settings, 'config_root', lambda: tmp_path)
    monkeypatch.setattr(app, 'SESSION', SimpleNamespace(device=SimpleNamespace(identity={
        'device_name': 'Ascent_VRX', 'firmware': 'Ascent_G_Gnd_19_2_14',
    })))
    private, public = app._legacy_credential_paths('ecdsa')
    private.parent.mkdir()
    private.write_bytes(b'fixture-protected-key')
    public.write_bytes(b'ecdsa-sha2-nistp256 fixture')
    store = SimpleNamespace(status=lambda: {'credential_present': False})
    monkeypatch.setattr(app, '_selected_service_credential', lambda kind: store)
    monkeypatch.setattr(credentials.CurrentUserDpapi, 'unprotect', lambda _, wrapped: b'fixture-raw-key')
    adopted = []

    def adopt(destination, credential, *, device_name, firmware):
        assert destination is store and device_name == 'Ascent_VRX'
        assert credential.public_key == 'ecdsa-sha2-nistp256 fixture'
        assert credential.private_key == b'fixture-raw-key'
        adopted.append(firmware)

    monkeypatch.setattr(credentials, 'adopt_windows_credential', adopt)
    path = '/api/service-mode/local/credential'
    body = {'action': 'adopt-legacy', 'key_type': 'ecdsa', 'confirmed': True}
    assert request(server, 'POST', path, body=body)[0] == 403
    assert request(server, 'POST', path, token=TOKEN, body={**body, 'confirmed': False})[0] == 409
    assert request(server, 'POST', path, token=TOKEN, body={**body, 'key_type': 'ed25519'})[0] == 409
    assert not adopted
    code, result = request(server, 'POST', path, token=TOKEN, body=body)
    assert code == 200 and result['receiver_access'] is False
    assert adopted == ['Ascent_G_Gnd_19_2_14']
    assert private.read_bytes() == b'fixture-protected-key'
    assert public.read_bytes() == b'ecdsa-sha2-nistp256 fixture'


def test_ac_edition_hides_service_mode_endpoints(server, monkeypatch):
    # In the base AC edition every local service-mode route answers 404 ahead of
    # the host-session check, so the receiver first-access path is unreachable even
    # with a valid host token. Enabling it requires the AC+ (acplus) edition.
    monkeypatch.setattr(app, 'SERVICE_MODE_AVAILABLE', False)
    for method, path in [('GET', '/api/service-mode/local/status'),
                         ('POST', '/api/service-mode/local/credential'),
                         ('POST', '/api/service-mode/local/receiver/inspect'),
                         ('POST', '/api/service-mode/local/prepare'),
                         ('POST', '/api/service-mode/local/activate')]:
        status, doc = request(server, method, path, token=TOKEN, body={'confirmed': True})
        assert status == 404 and doc['error'] == 'SERVICE_MODE_NOT_AVAILABLE'


@pytest.mark.parametrize('enrolled', [True, False])
def test_saved_enrollment_is_scoped_to_desktop_and_selected_receiver(server, monkeypatch, enrolled):
    from contextlib import contextmanager
    from ascent_core.service_access import AccessDenied

    target = object()

    class Service:
        _selector = None

        def capture(self):
            return target

        @contextmanager
        def enrolled(self, selected, *, key_type):
            assert selected is target and key_type is None
            if not enrolled:
                raise AccessDenied('RECEIVER_ENROLLMENT_REQUIRED')
            yield

    service = Service()
    service._selector = service
    monkeypatch.setattr(app, '_receiver_service', lambda: service)
    path = '/api/service-mode/local/status?view=enrollment'
    assert request(server, 'GET', path)[0] == 403
    assert request(server, 'GET', path, token=TOKEN) == (200, {'ok': True, 'enrolled': enrolled})


@pytest.mark.parametrize('device_name', ['Ascent_VRX_max_WF', 'Ascent_VRX'])
@pytest.mark.parametrize('installed,runtime,bound', [(False, True, False), (True, False, False), (True, True, True)])
@pytest.mark.parametrize('archive', [None, 'ascent-mapster-bench-65c5fc1.zip', 'ascent-mapster-bench-b7078c9.zip'])
def test_mapster_desktop_keeps_receiver_tabs_behind_verified_runtime(monkeypatch, device_name, installed, runtime, bound, archive):
    from types import SimpleNamespace
    from ascent_core.mapster_status import MAPSTER_DESKTOP_ARCHIVE

    target = {'device_name': device_name, 'serial_number': 'fixture'}
    captured = ('binding fixture', target)
    calls = []
    monkeypatch.setattr(app, 'SERVICE_MODE_AVAILABLE', True)
    monkeypatch.setattr(app, '_receiver_service', lambda: SimpleNamespace(
        capture_mapster_view=lambda: captured,
        mapster_max_widget=lambda **_: {'ok': True, 'installed_version': '1.2.2' if installed else None},
        mapster_max_runtime_verified=lambda **_: runtime,
        mapster_classic_inventory=lambda **_: {'ok': True, 'installed_version': '1.2.5' if installed else None,
                                              'runtime_active': runtime},
        mapster_renderer_status=lambda **_: {'renderer': 'IDLE'},
    ))
    handler = SimpleNamespace(
        path='/api/widgets/packages/load',
        headers=SimpleNamespace(get_all=lambda name, default: ['100'] if name == 'Content-Length' else default),
        _read_json_body=lambda: {'name': archive or MAPSTER_DESKTOP_ARCHIVE, 'source': 'application'},
        server=SimpleNamespace(server_address=('127.0.0.1', 49179),
                               reviewed_widget_views=SimpleNamespace(load=lambda *args, **kwargs: calls.append(kwargs))),
    )
    assert app.Handler._local_widget_package_request(handler, 'load') == {'ok': True}
    assert ('mapster_binding' in calls[0]) is bound
    if bound:
        assert calls[0]['binding'] == captured


def test_tracker_home_requires_edition_desktop_and_same_origin(server, monkeypatch):
    path = '/api/widgets/tracker/home'
    monkeypatch.setattr(app, '_tracker_home_request', lambda body: ({'ok': True}, 200))
    assert request(server, 'POST', path, body={'action':'read'})[0] == 403
    assert request(server, 'POST', path, token=TOKEN, origin='http://other.invalid', body={'action':'read'})[0] == 403
    assert request(server, 'POST', path, token=TOKEN, body={'action':'read'})[0] == 200
    monkeypatch.setattr(app, 'SERVICE_MODE_AVAILABLE', False)
    assert request(server, 'POST', path, token=TOKEN, body={'action':'read'})[0] == 404
