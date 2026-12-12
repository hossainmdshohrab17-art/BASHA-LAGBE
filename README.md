# BASHA LAGBE 1.3.2
Bangladesh-first bilingual Android rental-listing app and Node/PostgreSQL API. See README_BN.md for setup, implemented scope, external prerequisites, and release blockers. This is a development build, not production-ready.


Version 1.3.2 fixes the listing route variable-order bug and tightens the default CORS origin policy. See TEST_REPORT_BN.md for verified checks and blocked external integrations. This is not a production release.


## 1.6.9 — Initial AdMob integration
- Added Google Mobile Ads SDK `25.5.0`.
- Debug builds use Google's official demo banner ad unit.
- Release builds are blocked unless real AdMob App ID and Banner Ad Unit ID are supplied.
- Set `-PADMOB_APP_ID=...` and `-PADMOB_BANNER_AD_UNIT_ID=...`; existing API URL and signing requirements still apply.
- Source integration only: APK compilation, real-device ad rendering, AdMob approval, and revenue are not yet verified.
