# বাসা লাগবে — Release Readiness Audit (১২ ডিসেম্বর ২০২৬)

## এই পরিবেশে বাস্তবে চালানো যাচাই
- `node --test server/test/*.test.js` — PASS (৬৩/৬৩)।
- `python3 scripts/validate_project.py` — PASS (৬ XML, ২ JSON; package/Firebase package/logo checks)।
- `node --check` — PASS: web/app.js, server/src/app.js, server/src/server.js, server/src/db.js, server/src/security.js, server/src/totp.js, server/src/listing-policy.js, server/admin/admin.js।
- `unzip -t` — source archive integrity PASS।
- npm dependency installation attempted but timed out; tests themselves run on Node built-ins and completed without installing dependencies.

## এই ধাপে সংশোধন
- GitHub Actions Release job আগে `API_BASE_URL` environment variable validate করলেও Gradle-এ `-PAPI_BASE_URL` পাঠাচ্ছিল না। ফলে Gradle default placeholder URL পেয়ে Release guard-এ fail করত। Workflow এখন validated URL-টি project property হিসেবে পাঠায়। Regression test যোগ করা হয়েছে। Android listing search-এ optional ISO country filter-ও যুক্ত হয়েছে, যাতে দেশ + শহর + listing type দিয়ে global feed সীমিত করা যায়।

## Release আটকে আছে — প্রমাণিত কনফিগারেশন
- `app/build.gradle.kts`-এ default API এখনো `https://YOUR-API.onrender.com`; production URL না বসানো পর্যন্ত release guard ইচ্ছাকৃতভাবে বন্ধ রাখে।
- Firebase Android/Web client configuration এখন একই Project ID `basha-lagbe-6c3ab`-এ aligned; Phone Authentication provider enablement ও authorized domain setup এখনো বাকি।
- `server/.env.example`-এ production `DATABASE_URL`, Firebase Admin service account, `SUPER_ADMIN_FIREBASE_UID`, admin credentials/TOTP secret পূরণ ও deploy করতে হবে।
- `IDENTITY_STORAGE_PROVIDER=disabled`; নিরাপদ private document storage, consent, admin-only review, audit/retention/deletion বাস্তবায়ন ও deployment ছাড়া ID document নেওয়া যাবে না। Listing endpoint `identity_status !== verified` হলে publication reject করে — fail-closed আচরণ বজায় রাখতে হবে।
- AdMob SDK/app ID/ad unit IDs/consent configuration নেই; বিজ্ঞাপন-আয় চালু নয়।
- Release signing keystore/secrets নেই; signed AAB তৈরি ও Play Console upload সম্ভব নয়।

## Super Admin fingerprint
- Android code-এ Android Keystore app-bound EC signing key ও AndroidX BiometricPrompt আছে।
- Fingerprint template/image অ্যাপে নেওয়া বা সার্ভারে পাঠানোর কোড নেই।
- Android OS শুধু ডিভাইসে নিবন্ধিত biometric-এর সফলতা জানায়; নির্দিষ্ট কোন আঙুল তা অ্যাপ জানতে পারে না। ফোনে কেবল মালিকের fingerprint নিবন্ধিত থাকলে সেই নিয়ম বাস্তবে বজায় থাকে।
- Server-side `SUPER_ADMIN_UID` ছাড়া admin API প্রবেশ অনুমোদন করে না।
- APK build ও বাস্তব ফোনে enroll/authentication পরীক্ষা হয়নি।

## সিদ্ধান্ত
এটি source-code/static validation এবং Node automated test audit; production deployment, Android APK/AAB, real-device QA বা Play Store approval-এর প্রমাণ নয়। উপরোক্ত release blockers সমাধান ও end-to-end test না হওয়া পর্যন্ত অ্যাপকে live/complete বলা যাবে না।
