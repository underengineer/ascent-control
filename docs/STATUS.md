# Current status

## Fork 0.50.15-ru1

This fork keeps one Russian UI. There is no language picker and the shell does
not fall back to an English locale. The connection bar carries a link to
https://t.me/nedoinzhener42 instead of an application self-update control; that
control was not present, and receiver firmware update stays on Manage Firmware.
The installer product version is 0.50.15 because Windows Installer rejects a
textual suffix. The window shows 0.50.15-ru1. The channel mark in the header,
About panel, window icon and installer icon is the supplied 320×320 logo.
Upstream copyright and the GPL-3.0 notice stay in the footer. No on-device
qualification is claimed.

## Widget Manager independence and desktop replacement candidate

The selected receiver and boot are captured independently of NetRunner's
inventory. A NetRunner-only observation failure leaves its state unknown while
Picker and Mapster are checked independently; identity or boot changes still
invalidate the complete observation. Reviewed combined packages already in the
library can prepare their pinned desktop components without overwriting a
different file. The desktop section distinguishes package version from the
active build and offers an explicit open or update action.

A replacement view starts with receiver callbacks disabled. The previous view
remains active if the replacement fails or its callbacks are busy; otherwise
the host revokes the old callbacks, activates the replacement and closes the
old view. Synthetic fixtures exercise these transitions and package conflict
refusals. No receiver payload is changed by the desktop operation. Widget-owned
PC data isolation during staged startup, remote update discovery and physical
receiver qualification remain open.

## Widget SDK contract discovery

The SDK CLI exposes the local validator contract as JSON. Validation and
runtime authorization continue to use their existing boundaries. The generated
example and validator share the same schema, manifest SDK and view type.
Conformance tests validate packages built from the discovered contract.

## 0.50.1 core test candidate

Issue #66 tracks a Windows AC prerelease for general desktop and receiver
feedback. The MSI version and runtime version are pinned to 0.50.1. Release
assets require inspection of the final installer before upload. The public
AC+ profile lacks the first-access provider, so factory-fresh one-click AC+
activation is outside the test scope.

## VRX MAX HF device artwork

The exact Ascent VRX MAX HF identity now uses the operator-approved Caddx PC Tool
3.0.6 C image with exact artwork provenance. The PNG matches the vendor bundle
byte-for-byte. MAX WF and generic MAX retain their existing artwork. The image
is part of the reviewed Windows publish inventory.

## Windows publish verification on pull requests

Changes to the reviewed Windows build inputs run the pinned publish and payload
verification on the hosted Windows runner. This workflow uses public downloads
and read-only repository permissions. The shared builder exits before WiX and
product MSI creation in publish-only mode.

## Widget Manager action feedback

Missing and unverified NetRunner downloads identify the exact ZIP the operator
can add or replace. Widget Manager explains changed receiver state and returns
keyboard focus to the result after an action removes its buttons. The receiver
selection, enrollment and archive verification contracts are unchanged.

## NetRunner release archive status

Widget Manager verifies each profile-approved local archive before offering
an install, update or rollback. Missing and invalid downloads have separate
status. Deployment verifies the selected archive again before it enters
receiver enrollment. The catalog preview remains independent.
The public host suite passed 1,034 tests and 55 subtests with 25 skips. An
isolated Windows publish verified all 395 pinned files, and the packaged
reader accepted a real pinned ZIP and refused its replacement with a simulated
receiver. Physical receiver behavior was outside this review.

## Windows source staging and Widget SDK regression

The Windows source-copy inventory includes the six files already listed in the
reviewed shipping payload and refreshes stale source hashes. A regression checks
that every shipped source is staged and every pinned source matches the checkout.
A separate HTTP regression verifies that a declarative preview at a pinned
NetRunner filename is refused before receiver enrollment. The focused suite
passed 47 tests. The full public host suite passed 1,033 tests and 55 subtests
with 25 skips. These changes update the build inventory and tests.

## Repeater Ethernet bind

HF Bind and MF Bind accept fresh status with either radio linked. Reverse Roles
requires both radio links to be idle. Host regression checks cover every
active/idle combination for both bind requests and refusal of Reverse Roles
with an active link. Bind acknowledgments do not verify pairing.

## Current public checkpoint

PRs #24 and #25 are merged. Public `main` contains the reviewed AC+ service-mode
foundations and non-executing widget SDK preview. The reviewed follow-up is
`8e5691c39d6b06287904bcacbf05daa024a44659`; the verified post-merge main checkpoint
is `a6d87d63887fe46ab7b956de1ed649df0f0dddcc`.

The downloadable public ASCENT Control release is 0.43.63. Its Widget Manager
inspects local SDK preview packages. Receiver widget deployment remains part of
private AC+.
See [transition status](PUBLIC_TRANSITION_STATUS.md) for the remaining work.

The operator-supplied independent follow-up review reports no blocking findings
on 8e5691c. Prior host validation was 865 tests/55 subtests with 21 compiled native
policy cases; these are host evidence, not browser isolation or hardware approval.
The privacy-cleared source snapshot was checked against 39 local identifiers with
zero known matches across 982 source/history/metadata items. CI has no private
operator denylist; every subsequent publication needs its own local check.

## Public transition cleanup validation

Tracking issue: [#26](https://github.com/TelaMechanica/ascent-control/issues/26).
The README now separates current public source from the released 0.43.62 MSI and
uses the release tag for release-build instructions. Current queue/transition docs
supersede stale publication holds without deleting historical evidence.

Synthetic HID private-configuration/inventory checks were added; runtime behavior
is unchanged. Targeted checks: 140 passed. Full host suite: 846 passed, 24 skipped,
55 subtests passed in 43.16 seconds. The first sandbox run could not open test
sockets (16 failures/55 errors); its evidence is retained locally. The unrestricted
host retest passes. Optional platform/SSH/native checks remain skipped in this
run; prior opt-in Windows/native results above are separate historical evidence.
Runtime/camera inventories, source privacy, local documentation links and whitespace
checks pass. Local privacy review uses 39 identifiers, zero known matches and the
same seven exact-current-source dispositions. No new suppression is introduced.
No browser isolation, receiver operation, production MSI or hardware PASS is claimed.

## SDK candidate compatibility check

Widget repositories can run `python tools/widget_sdk.py check ZIP` against a
pinned desktop source revision. The command uses the same SDK inspector as
desktop catalog discovery and emits the whole archive digest and validated
metadata from one immutable read. An optional `--sha256` compares that
snapshot with an independently recorded digest. A passing check establishes
declarative package compatibility. Publisher admission and executable
runtime capability require their own contracts.

## Reviewed Picker and NetRunner desktop views

The desktop can load the pinned standalone Picker e37f654 and NetRunner
ebd26a0 bench archives through Widget Manager. Each view runs as a child on
its own loopback origin. Picker works with host configuration and projection,
and NetRunner works with the host USB handoff draft. Receiver operations stay
gated. Mapster and general executable SDK admission remain separate. See the
[SDK package notes](sdk/README.md#reviewed-first-party-desktop-views).

## Standalone widget inventory profile

Picker/Netrunner extraction now has an explicit source-inventory profile in the
existing runtime checker. Desktop checks remain the default. The profile refuses
file/hash drift, unsafe paths/links, ambiguous or escaping includes, runtime-to-test
dependencies and undeclared Python imports. Native subsets still report
release_approved:false. See STANDALONE_WIDGET_INVENTORY.md. This changes tooling,
not the shipped runtime, and does not publish any extracted widget source.

The operator-supplied independent review corroborates the r4 native-core privacy
and artifact checks; complete widgets remain NOT READY. Mapster extraction is
currently deferred. Tracking issue: #28. Standalone targeted tests: 46 passed;
combined inventory/shared-source/license/resource checks: 60 passed, 27 subtests.
Full host regression: 892 passed, 24 skipped, 55 subtests in 43.42 seconds. Desktop,
camera and tree checks pass. Actual local native-subset exports pass the explicit
profile, tree and generic/local privacy gates; they still have no release approval.
The complete-tree personal-identifier gate and outgoing history/metadata review
remain mandatory. Extra widget-only exclusions apply to candidate exports and the
new tooling delta; they do not waive ordinary product vocabulary in the old tree.
No extracted native payload, capture or private integration is in this change.

## Read-only local widget catalog preview

The operator selected catalog discovery from a local Widgets folder at startup.
This increment adds a bounded source/CLI scanner over the existing declarative
SDK ZIP inspector. It does not wire startup/UI, register/activate packages or
install receiver software. Links/reparse points/hardlinks, file/folder changes,
ambiguous identities and scan limits cannot become automatically trusted entries.
See sdk/LOCAL_CATALOG.md. Native Picker/Netrunner package composition remains open.

Initial Linux catalog/SDK checks pass. Actual Windows owned-file/junction/sharing
fixtures pass after replacing a cross-API ctime comparison with native identity/
change-time snapshots. Failed setup and ordinary-file runs remain private evidence.
A deterministic malformed-ZIP screen reproduced an uncaught negative seek value;
path/byte regressions now reject it as PackageInvalid while preserving the original
malformed-package error text. All 500 mutations are handled with no descriptor growth.
Tracking issue: #30. Final combined catalog/SDK checks: 74 passed. Full host regression
with the actual Windows catalog fixture: 925 passed, 24 skipped and 55 subtests in 41.93 seconds.
The Windows fixture passes 18 owned-file/junction/sharing cases. Runtime/camera/tree
and whitespace checks pass. Exact source/history/privacy review and source CI are
required on the frozen head. A failed-snapshot reservation regression also prevents stale reads from evading
the total byte limit. Earlier setup, Windows metadata and error-text failures
are retained locally. No startup UI, private source, receiver operation, production
MSI or executor is introduced.

## Historical checkpoint log

The entries below retain their original temporal scope. Earlier statements that
publication is held, a branch is local or PR #24 is draft are superseded by the
current checkpoint above. Earlier packaging and test counts remain historical.

The 0.43.62 maintenance candidate includes shared MAX Ethernet functions and
withholds the defective HD Pro tester build. See RELEASE_0.43.62.md for scope.
Local full host regression: 620 passed and 55 subtests passed. Source/privacy,
runtime inventory and camera-boundary checks passed. Windows package and fresh
GitHub source checks must pass before publication. Tracking issue: #20.

Original public code remains GPL-3.0-only with the recorded firmware permission.
AC+ now ships functional Service Mode publicly under sustained, direct, and explicit
vendor (Caddx) approval (operator-authorized 2026-11-27); dependent private receiver
widgets remain private. Host checks
and package validation do not establish hardware qualification.

Repeater Ethernet identity/role/QoS and guarded bind/role requests remain public.
Desktop publish inputs now include the MAX Ethernet worker and coverage document;
manifest-to-publish regression checks guard against future omissions.

## AC+ and SDK development review

Local review branch starts from published public v0.43.62. The Service Mode host
boundary, empty product-base manifest and non-executing SDK inspector are review
scaffolds only. No private runtime, installer change or hardware operation is
included. See ACPLUS_SERVICE_MODE_REVIEW.md and sdk/README.md. Publication is held
for the requested Claude review checkpoint. GitHub issue/PR creation is deferred
until publication is authorized; this candidate is kept local.

Review verification: 647 host tests and 55 subtests passed; the 27 new scaffold
cases pass. Source privacy, public runtime inventory, camera dependency checks
and whitespace validation passed. A separate local scan checked 35 known identity
tokens from earlier contaminated data and found none in 789 candidate files.
The initial sandbox run could not open synthetic localhost sockets; its failed
record is retained separately from the passing unrestricted host retest. These
checks do not establish hardware qualification or production widget isolation.
Implementation checkpoint: 25899cdfce29a42eacf09d7cdfc91e1aff08ff9c.

## Conditional-GO review follow-up

Corrupt DEFLATE and EOF now produce PackageInvalid. Cooperative ServiceLease.check
observes revocation/selection changes between bounded steps and rejects closed
leases. Synthetic backend tests cover absent enrollment, pinned-key mismatch,
independent binding refusal and liveness; they do not verify actual enrollment or
SSH. Final full host suite: 658 passed and 55 subtests passed. Combined scaffold
checks: 38 passed. Public privacy/runtime/camera checks remain green. The proposed
open publisher-trust contract is documented before any signing implementation.
No publication, installed app change, credential access or receiver action.

## Offline Service Mode record backend

Actual record parsing and host-key pin comparison now connect to ServiceAccess,
using fixture-fed trusted host suppliers. The backend has no SSH, enrollment/key
writes, command dispatch or installed app wiring. Full suite: 682 passed and 55
subtests passed; new backend tests: 24 passed. Public privacy/runtime/camera checks
pass. Fingerprint output agrees with an independent offline OpenSSH utility test.
Legacy abbreviated pins and unsupported key algorithms are explicitly refused;
compatibility migration remains open. See SERVICE_MODE_OFFLINE_BACKEND.md.

## R4 localhost authenticated SSH proof

Loopback-only OpenSSH integration now proves pinned host-key possession and
synthetic client-key authentication, with a fresh connection per guarded step.
The channel opens/closes internal read-only SFTP with no file requests or user
shell. This is a fixture mechanism, not receiver SFTP support or transport release.
Opt-in full suite: 690 passed and 55 subtests passed. Eight new fixture cases pass
(six real integration, two injected error paths); default targeted run skips all
eight as designed. Source privacy/runtime/camera checks pass; 35 known identity
tokens across797files, zero findings. No installed state, receiver or MSI change.
Expected supplier exceptions and session-registry strong-reference ownership are
now documented. See SERVICE_MODE_LOOPBACK_SSH.md for limits and opt-in command.

## Windows localhost client parity

Five Windows worker cases pass with OpenSSH9.5p2 and packaged Python3.12.7: fresh
handshakes, impostor host/client rejection, provider revocation and revision-change
refusal. Windows requires a task-owned ProgramData and a discard pipe for stderr
on this setup. R4 comments and writable-ancestor fixture handling are addressed.
See SERVICE_MODE_WINDOWS_PARITY.md. The transport remains outside the shipped app;
real credentials, receiver binding and installer/bench gates remain open.

Final combined Linux/Windows opt-in suite:698passed/55subtests,36.88seconds.
Source privacy/runtime/camera checks pass;35known identity tokens across801files,
zero findings. Seven new environment/process unit checks plus the Windows parity
integration test are included. Results are host proofs, not hardware qualification.

## Service Mode local preparation integrated — internal0.43.63-dev.1

Settings now owns check/create of a new current-user DPAPI credential. Receiver
setup remains unavailable and service_mode_available remains false. The trusted
desktop proves backend possession of a fresh launch secret before loading its
page; local preparation requests require that secret and explicit creation consent.
No key import, raw fallback, alternate session key or receiver write is included.

Final full host suite:724passed/55subtests,52.86seconds, including real temporary
Windows DPAPI, actual packaged-backend HTTP preparation and Linux/Windows SSH
fixtures. Actual C# BackendHost separately passed authenticated startup, impostor
backend refusal, denied anonymous HTTP, real local preparation, existing-credential
preservation, no secret in logs and clean shutdown. Post-run payload verification
passes with no bytecode caches. The initial old UI digest failure is retained;
previous pin preserved and scoped render/HTTP tests accompany the new pin.

Portable development publish and376explicit payload entries verify. Source privacy,
runtime/camera checks pass. Across807source and921package files,35known identity
tokens have zero matches. Two vendor test-path strings in the unchanged pinned
CPython DLL are the same reviewed literals from the previous public package;
no new/operator identity finding or old private repository URL remains. GUI visual
acceptance, receiver enrollment/transport, legacy migration, extra key types,
installer/provider/data preservation, signing and widget execution remain open.
The MSI script refuses the internal-development channel; publication stays held.

## Receiver readiness controller — host qualification in progress

The next increment captures receiver identity and fresh source/interface binding
from the existing DeviceSession owner, invalidates material identity changes,
and adds strict P-256 host-key parsing alongside Ed25519. Protected receiver
records are immutable and are saved by the host controller only after a live
pinned SSH no-op and final context checks. This controller is not yet connected
to application routes or Settings; no receiver access is enabled by these files.

Owned Linux fixtures: 90 targeted checks pass. The new Windows P-256 key,
transient-key cleanup and actual DPAPI record checks pass alongside existing
Windows SSH/application checks. Full retest: 775 passed, 55 subtests passed.
The preceding full run had one Windows SSH authentication failure; independent
Windows runs and the full retest pass, but its cause remains unestablished. Failed
evidence is retained privately; this intermittent result remains an investigation
item rather than an inferred fix. No hardware test or publication occurred.

Local artifact directories are excluded from Git/source snapshots. Next: native
source-interface socket qualification, guarded application/Settings integration,
packaged-build and privacy validation, then operator bench qualification and
consolidated pre-publication review. Existing preparation build remains dev.1.

### Receiver readiness connected — internal 0.43.63-dev.2 host validated

The previously host-only controller now has authenticated host routes and a
Settings flow for explicit fingerprint observation/confirmation and a fixed SSH
no-op. Credential type selects fixed separate Ed25519/P-256 stores; no path, login,
command or endpoint is accepted from requests. The existing device-operation lock
excludes readiness from firmware/RF work. No first-access installation or receiver
mutation is implemented. Combined new HTTP/SSH/render checks:34passed. Actual
Windows loopback source/interface socket pinning passes; USB receiver behavior
remains NOT TESTED. Full regression passes: 787 tests and 55 subtests, including
Windows SSH and the isolated packaged backend. Fresh internal portable output
passes source/payload verification with 382 explicit files and 19 camera payloads.
No GUI or receiver qualification is inferred. Documentation and delivery inventory
are being reconciled before the frozen internal dev.2 delivery.

## Public AC+ and widget SDK destination

The operator-selected destination is the public AC repository, with AC+ and the
widget SDK developed in the shared application. Every proposed new or changed
publication file, attachment and commit metadata requires sanitization for personal
names, account/computer names, personal paths, BBIDs/device identifiers, credentials
and other personal data. Review source and extracted binaries/archives, including
UTF-16 strings. Keep local denylist values and raw findings outside public history.
Record bounded scan evidence and review unresolved findings before posting.
The SDK remains a non-executing inspector; confinement, updates and release
composition are unfinished. A public destination does not establish release readiness.

## Static/security follow-up — 2026-11-16

Two bounded findings reproduced and repaired: oversized JSON integer conversion
now becomes PackageInvalid in the SDK inspector, and open SSH relay channels
recheck provider/selection liveness while idle and before forwarding each chunk.
These cooperative checks do not make blocking socket calls instantly cancellable.
Failed reproductions remain local; no hardware operation was used.

Targeted scaffold/channel checks:39passed. Full Linux/Windows opted-in host suite:
792passed/55subtests in63.82seconds with the fresh isolated package. Static parsing:
150Python,31JSON,11JavaScript,5XML/project and4PowerShell files pass. Deterministic
SDK malformed-manifest screening:1000rejected, zero unexpected errors. Package
verification382files/19camera payloads and source/runtime/camera checks pass.
The earlier internal dev.2 ZIP is preserved and does not contain these two fixes.
Installer inspection finds no credential/settings removal rule; actual upgrades,
rollback, GUI acceptance and hardware compatibility remain unqualified. SDK
confinement/execution/updates and final publication review remain open.

## Publication privacy gate and installer boundary — 2026-11-16

The public-source CI now runs tools/privacy_review.py with exact-content reviewed
findings. It scans filenames/content, UTF-8/UTF-16 binary strings, bounded nested
ZIP contents and optionally commit metadata/new historical blobs. Reports contain
hashes/categories rather than matched values or names. Incomplete scans cannot
be waived; changed content cannot inherit a prior disposition. Private operator
identifier lists remain local and ignored. See PRIVACY_REVIEW.md.

Current-source review retains seven documented false-positive/synthetic findings.
The outgoing committed range adds three instances of the same validation/prose/
synthetic-fixture patterns. Local scan with36known identifiers found zero known
personal-identifier matches. Source CI has no private denylist; final local review
remains mandatory. Historical screening is separate from current-tree screening.

New installer tests preserve the existing public UpgradeCode, bound authored
removal to the shortcut folder, reject user-data/custom-action cleanup and verify
settings remain available after changing the application location. These are
static/host contracts; actual installed transitions remain unqualified.

## Bounded interpreter probing — internal 0.43.63-dev.3 candidate

Actual owned Windows executable tests reproduced two startup stalls in the
interpreter probe: a child that never exits and a child that fills stderr while
the parent reads stdout to EOF. The host now drains both pipes concurrently,
limits captured version output to64characters and applies the existing5second
probe deadline before waiting indefinitely for either pipe. All6fixture modes
pass after the fix; hung/excessive-output cases return in about5.1seconds.
The test harness compiles the actual BackendHost/BoundedLogWriter sources and
uses no Python, installed application state, credentials or receiver. Original
failed/watchdog evidence is preserved. A new isolated desktop build and final
combined regression are required before the consolidated candidate is frozen.

## Consolidated dev.3 source review candidate — 2026-11-16

Final853host tests/55subtests pass, including the actual owned C# probe. The fresh
Windows desktop publish verifies382payload files/19camera payloads; a separate
actual C# host workflow verifies authenticated backend startup, impostor/anonymous
refusal, real disposable-profile credential preparation/preservation, clean
shutdown and no secret/bytecode persistence. See CONSOLIDATED_REVIEW_0.43.63_DEV3.md.

The operator's current destination is AC+ and SDK development in public AC GitHub,
with an identifying-information scrub for all posted files. This candidate is
prepared for a draft source-review PR. Merge, product release, MSI, production
widget execution and hardware gates remain separate. Earlier local-review hold
notes describe prior checkpoints; they do not establish a production release.

Reviewed implementation commit:6eb6d0273523001e0146c71d7a220ae1338aa41f.
It commits45explicitly selected files; the isolated candidate tree is clean.
Completion notes/source inventory are recorded separately. Final outgoing source,
historical blobs, commit metadata and PR text are rechecked after committing.

Public draft review PR: https://github.com/TelaMechanica/ascent-control/pull/24.
The first push and pull-request source checks both passed at
77efdaabb07c66998a78492eae635a6e0d768c04. The PR stays draft; no merge, release tag,
MSI or public binary artifact was created. Final documentary checkpoint is
rechecked separately; implementation remains6eb6d0273523001e0146c71d7a220ae1338aa41f.

## Consolidated Claude review follow-up

Operator-supplied review of a11ed1b5 found no HIGH defect and gave GO for a source
checkpoint/proposal, with execution/production/MSI NO-GO. See
CLAUDE_REVIEW_RESPONSE_DEV3.md and SDK_CONFINEMENT_PROPOSAL.md. Historical packaging
prose is superseded; the three machine-label dispositions were re-inspected as
actual comments, not workstation names. A real denylist recheck invalidates an old
exact-content disposition when the label becomes a known identifier.

The native hook now delegates to the actual compiled ServiceHostRequestPolicy:
exact trusted-view identity, main document, Fetch/XHR and five method/path pairs.
21native cases pass, plus source wiring/JS absence checks and2actual widget-origin
HTTP negatives. Real initiating-frame/header-visibility behavior is NOT PROVEN.
No executor is introduced. Contextual eight-hex identity fields and additional
private-key markers are screened; anonymous hex/non-GitHub tokens still require
local denylist/manual review. The private pre-post pass remains mandatory.

Final follow-up:865host tests/55subtests in82.07seconds, Windows desktop compile
and explicit package verification pass. Owned fixture evidence is not receiver
qualification, browser confinement, an operator merge decision or production GO.
Prior evidence, accepted UI pins and dev.3 delivery remain intact.

Follow-up implementation commit:cf6b2b0e1c386b2125c2f39f3d1b33c5bf8f314e.
The private pre-post history/metadata check covers978items/36known identifiers,
with zero known matches and the same12reviewed generic findings. The confinement
proposal is awaiting an operator decision; no worker/executor was implemented.


## Trusted catalog coordinator source checkpoint

Tracking issue: #32. A single-worker source-only coordinator now wraps the bounded
folder scanner. It coalesces rescans, rejects obsolete results/failures, invalidates
observations on close, exposes delayed scans honestly and returns detached JSON
snapshots. Folder ownership is supplied by trusted host code, never a request.
No startup, HTTP/native hook, UI, packaged runtime or receiver change is included.

Validation: 45 targeted catalog/coordinator checks; 937 full host tests and
55 subtests pass, with 25 optional checks skipped. This run does not repeat the
prior Windows filesystem parity qualification. Source/runtime inventories and
privacy checks pass. Complete package verification is not available in this
source-only worktree because downloaded dependency payloads are absent; no
packaged-build claim is made. Failed invocation evidence remains private.


## Trusted startup catalog integration

Tracking issue: #34. Native-session startup captures the fixed application-data
Widgets folder once and schedules discovery. Authenticated exact status/rescan
routes reject caller paths, body parameters, foreign origins and wrong methods.
Shutdown invalidates observations. Four read-only SDK/catalog modules are explicit
desktop inputs; the private widget import guard retains a narrow importer/module
allowlist and also rejects qualified private imports. Native token policy now has
seven exact pairs. No package content enters the WebView; browser isolation and
third-party execution remain unproven. No Widget Manager or Open folder UI yet.

Validation: 55 combined catalog/HTTP/package-boundary checks pass. Final full suite
with actual compiled Windows probe opt-in: 968 passed, 23 skipped, 55 subtests
passed. Native policy: 34 cases passed. A fresh Windows development publish and
complete 386-file payload verification pass. An owned packaged Windows backend
proves boot discovery, authentication/path refusal, current-version rescan and
normal shutdown without receiver operations or installed application state.
The initial added discovery test used a non-provisional 1.x fixture; correcting
it to the existing SDK 0.x contract passed without changing inspector behavior.
The privacy gate rejected a stale backend byte pin. Two ordinary comments were
clarified to remove ambiguous identifier-shaped prose; the obsolete disposition
was removed, reducing current-source dispositions from seven to six. No new
disposition or known-identifier waiver is added. Failed runs remain local.


## Local Widget Manager development interface

Tracking issue: #37. WIDGET MANAGER is reachable without a receiver and outside
Advanced. It displays host catalog observations and scan times using text nodes,
with explicit missing/empty/refused/delayed/failed states. Rescan schedules only
discovery. Open Widgets folder is an authenticated fixed-folder host action; it
can create only the final ordinary Widgets directory and reports opening requested.
No package is opened, rendered, installed or run. Native eligibility now has eight
exact pairs; browser/frame isolation remains separate. Existing unrelated Settings
navigation/copy debt is intentionally deferred under approved UI governance.

The next full legacy-key flow must also retain the compatibility repair tracked
in issue #36. The current public preview does not implement legacy conversion,
and this catalog interface does not change key handling.

Validation: 56 combined host/DOM/HTTP/package checks pass, including 22 actual
Windows filesystem/folder-opening cases with fake openers. Final full regression
with actual Windows interpreter/native/catalog opt-ins: 985 passed, 22 skipped,
55 subtests passed. The 40-case compiled request policy, fresh Windows development
publish and 387-file package verification pass. No Explorer launch, actual WebView
visual/accessibility acceptance or hardware qualification is claimed by these tests.
An old fixture sending a GET body was corrected to a supported bodyless GET;
separate tests keep body parameters, duplicate lengths and transfer coding refused.
Rendered tests preserve folder-opening acceptance separately from a later failed
status read, reject prototype-property labels and ignore invalid observation time.
Failed/intermediate evidence and the first build are retained locally.

Final URI negative fixtures also reject semicolon path parameters before catalog
or folder adapters. Three tests reproduced the earlier ignored-parameter behavior;
the fixed root was never selectable, and the strict rejection now passes.


## Receiver client-key compatibility

Tracking issue: #39; full legacy migration remains #36. The pure host policy
recommends a retained compatible key without generating/replacing one. Known
classic Ground identity restricts readiness to ECDSA P-256; unknown compatibility
remains unknown. Readiness refuses incompatible selection before credential load
and independently checks the actual loaded public-key algorithm before SSH or
enrollment lookup. Settings explains the restriction, while server gates remain
authoritative. No private conversion/bootstrap or credential data is imported.

Validation: 15 pure/controller policy cases and Settings render checks pass.
Final full suite with owned Windows interpreter/native/catalog opt-ins: 1000 passed,
22 skipped, 55 subtests passed. Widget Manager remains intact. Fresh isolated
Windows development publish and complete 388-file payload verification pass.
No retained credential was read or changed; fixtures use synthetic material.
Legacy conversion/initial access and actual receiver qualification remain open.

## AC and AC+ Windows installer migration — issue #57

The installer declares one Windows product identity and recognizes the
retired separate Plus upgrade code. The offline paired verifier requires
that shared upgrade code and distinct MSI product codes. This change covers
installer authoring and review. Replacing an installed product and reading
its saved settings still need Windows testing.

### Guided VTX Recovery

AC and AC+ expose VTX Recovery under Advanced, including when disconnected. Place the
matching vendor kit in `%LOCALAPPDATA%\Ascent Control\RecoveryKit`. The page
lists the required layout, sizes, and SHA-256 digests. Obtain the kit through
your approved vendor or support channel. Each tool action prepares a fresh
working copy under `%LOCALAPPDATA%\Ascent Control\RecoveryRuns`. ToolPlatform
requires one present USBBurn device and the libusb-win32 driver. The vendor
tool performs the manual writes. This application reports tool launch and kit
verification. Hardware qualification for this restoration is pending.

### NetRunner receiver bundle in Widget Manager

The reviewed NetRunner receiver ZIP lists its Classic, MAX and Pro variants
during the local package scan. Classic is available in the archive only. The
existing Receiver Manager admits the MAX and eligible Pro variants after its
normal enrollment and target checks. A scan does not contact the receiver.
Import checks for a conflicting library file before writing any variant, then
publishes the complete receiver ZIP after its admitted files. Receiver
deployment and standalone desktop activation are outside this compatibility
increment.

### Declarative widget views

Widget Manager can load a validated provisional SDK text view from the local
Widgets library. Loading checks that the archive still matches the scanned
digest. The desktop session holds one view per widget identity until Unload
or shutdown. The view is displayed as text. The action does not verify the
publisher, execute package code, or change a receiver. Receiver-only releases
are still separate from SDK desktop packages.

### Shared firmware bridge and USB reconnect verification

AC and AC+ refuse a declared version above 16.4.4 or an unknown target
version when the selected VTX reports the reviewed 16.1.33 firmware identity.
The updater repeats the guard on a fresh identity before the clean reboot.
Each Windows reconnect correlates the serial interface using the selected USB
ContainerId and VID/PID, then checks the raw device identity again before
transfer or final verification. Device-reported flash completion remains
visible when final verification is incomplete. The existing timing budget is
retained. The target version is inferred from the filename, and physical bridge
and reconnect qualification is pending.

## Embedded widget functional parity

NetRunner 2.10.7 provides explicit Client and Access Point setup. On MAX, the
host verifies USB management and the installed receiver tools before preparing
the radio. Client setup scans after preparation. AP setup loads verified
channels and supplies editable defaults. The setup flow is limited to 2.4 GHz.

Picker 1.2.4 restores bound SELECT and runtime polling. Fleet parsing skips
malformed slots and handles numbered slots in order. The isolated Picker store
can adopt valid existing preferences when its own file is absent. Widget Manager
can show or hide a verified MAX overlay while leaving the runtime loaded.

Mapster 1.2.6 reopens against a verified receiver and exposes explicit import
from the Industrial map library. It retains verified receiver status, storage,
deployment, and visibility. Embedded CoT forwarding, aircraft feed, RC zoom,
cache clearing, and deployment resume still require receiver adapters.

The three package revisions reuse existing receiver payloads. Verification for
these changes covers source, synthetic requests, and clean-library imports.
Receiver behavior and on-screen device effects require bench confirmation.
