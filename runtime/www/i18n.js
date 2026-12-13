/* Russian-only UI for this fork.
 *
 * The English text remains the lookup key so existing render checks keep reading
 * the source string, and so a protocol token that is intentionally untranslated
 * (VRX, OSD, BB ID, SHA-256) still round-trips. There is no language picker and
 * no second locale: setLocale accepts only ru. If the catalog cannot be loaded
 * the shell stops on a Russian error instead of painting English.
 *
 * UK/zh/en catalogs shipped beside this file are unused. They are not a fallback.
 */
(function () {
  'use strict';

  var LOCALES = {
    ru: { name: 'Russian', native: 'Русский' }
  };

  var current = 'ru';
  var catalog = {};
  var missing = Object.create(null);

  function t(s) {
    if (typeof s !== 'string' || !s) return s;
    var hit = catalog[s];
    if (hit) return hit;
    missing[s] = (missing[s] || 0) + 1;
    return s;
  }

  function missingKeys() {
    return Object.keys(missing).sort(function (a, b) { return missing[b] - missing[a]; });
  }

  async function setLocale(code) {
    if (code !== 'ru') {
      return { ok: false, locale: 'ru', error: 'ru-only' };
    }
    missing = Object.create(null);
    try {
      var r = await fetch('i18n/ru.json', { cache: 'no-store' });
      if (!r.ok) throw new Error(String(r.status));
      var doc = await r.json();
      catalog = (doc && doc.strings) || {};
      current = 'ru';
      return { ok: true, locale: 'ru', entries: Object.keys(catalog).length,
               provenance: doc && doc.provenance };
    } catch (e) {
      catalog = {};
      current = 'ru';
      return { ok: false, locale: 'ru', error: String(e && e.message || e) };
    }
  }

  function locale() { return current; }
  function locales() { return LOCALES; }

  window.i18n = { t: t, setLocale: setLocale, locale: locale, locales: locales,
                  missingKeys: missingKeys };
  window.t = t;
})();
