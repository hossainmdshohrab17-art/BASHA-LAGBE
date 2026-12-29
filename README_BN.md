# বাসা লাগবে — BASHA LAGBE

**প্রকল্প:** Android + web/API house-rental, mess-seat ও roommate listing service  
**Android package:** `com.bashalagbe.app`  
**Firebase project:** `basha-lagbe-6c3ab`  
**Minimum Android SDK:** 24  
**UI ভাষা:** বাংলা ও English

## ব্যবহারকারীর জন্য নির্ধারিত নিয়ম
- বাসা/রুম/রুমমেট খোঁজা, বিজ্ঞাপন দেওয়া, ভাড়া হলে বিজ্ঞাপন বন্ধ করা এবং নিজের বিজ্ঞাপন মুছে ফেলা—সবই ফ্রি। কোনো posting fee, rented fee, service charge বা subscription নেই।
- পরিকল্পিত আয়ের উৎস Google AdMob। CI-তে AdMob configuration values masked অবস্থায় ব্যবহৃত হয়েছে; বাস্তব ফোনে বিজ্ঞাপন দেখানো, consent flow, AdMob review ও revenue এখনো আলাদাভাবে যাচাই করা হয়নি।
- Public listing feed-এ ফোন নম্বর প্রকাশ করা যাবে না; contact access authenticated user ও active listing-এর নিয়মে সীমাবদ্ধ।
- পরিচয়পত্র private storage, consent, সীমিত admin review, audit, retention ও deletion ব্যবস্থা ছাড়া সংগ্রহ করা যাবে না। Production identity-verification provider ও country-by-country legal QA এখনো সম্পন্ন নয়।
- Super Admin access server-side owner identity/UID দিয়ে সীমাবদ্ধ। Android app-এ biometric permission রাখা হয়নি।

## সর্বশেষ যাচাইকৃত CI — ২৮ ডিসেম্বর ২০২৬
GitHub Actions Android Build run **52253106419**, commit `862f73e15ff2df366cfe61786b7c82754c198c48`:
- Source ZIP integrity checks: PASS.
- Backend automated tests: **76/76 PASS**, 0 failed.
- Firebase project/package consistency checks: PASS.
- Welcome-screen, six-digit OTP-entry, searchable-country and demo-UI regression checks: PASS.
- Web JavaScript syntax check: PASS.
- Isolated Firebase Admin/zod upgrade smoke test: PASS.
- Production dependency audit: **0 reported vulnerabilities** in the audited dependency set.
- Android Gradle debug build, APK verification and artifact upload: PASS.
- APK artifact: `BASHA-LAGBE-Android-APK`, artifact ID `18032816311` (about 12.1 MB). This is a debug APK, not a signed Play Store release.
- CI also uploaded a patched Android source review archive; this is not proof of successful live OTP or real-device end-to-end QA.

## এখনো অসম্পূর্ণ / বাহ্যিকভাবে যাচাই প্রয়োজন
- Render production service is on branch `render-free-tier`, while the latest Android/CI source is on `main`. The branches have diverged; do not switch or merge blindly because it may change the live API. Backend archive contents and compatibility must be reconciled and tested first.
- Firebase Phone Auth/SMS OTP has not passed a real-device test. The previously reported Firebase billing-related error remains an external Firebase project/account prerequisite; CI cannot verify or enable billing.
- Render live API/database end-to-end checks, database backup/restore and production security review remain outstanding.
- Signed release APK/AAB must be built with validated release signing and production HTTPS API configuration. The latest Android Build run produced a debug APK only.
- Real AdMob ad serving, consent flow, AdMob review and revenue are not verified.
- Play Console account setup, required fee, app review and publication are not completed.
- Real Android device QA for sign-in, OTP, listing create/edit/delete, image upload, privacy and network failures remains required.

**সঠিক অবস্থা:** ২৮ ডিসেম্বরের CI-তে 76/76 backend tests, source/regression checks এবং debug APK build সফল। কিন্তু live SMS OTP, Render branch alignment, signed release AAB, real-device QA ও Play Console release এখনো সম্পন্ন নয়। তাই অ্যাপকে এখনই 100% Play Store-ready বলা যাবে না।
