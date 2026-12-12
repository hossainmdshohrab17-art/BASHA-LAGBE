# QA রিপোর্ট ১.৬.১

## এই সংস্করণে যাচাই
- Backend/source automated tests: 60/60 passed।
- `node --check web/app.js`: passed।
- `node --check server/src/app.js`: passed।
- `python3 scripts/validate_project.py`: passed (Android XML/JSON, package, Firebase Android config, logo)।
- Web account listings: each listing's own ISO currency; hard-coded BDT display removed.
- Web listing submission defaults: device-region country and suggested currency, with manual override.
- NID upload and listing publication remain blocked until secure identity storage/review controls are actually configured.

## এখনো বাস্তবে যাচাই হয়নি
- Android APK/AAB compile: এই রানটাইমে Gradle executable/Android SDK নেই; GitHub Actions workflow-তে Android build job আছে, কিন্তু এই পরিবর্তনের workflow চালানো হয়নি।
- Firebase Web OTP: Web App ID ও authorized domain owner Firebase Console-এ configure করা বাকি।
- Production API/Database: deploy ও live smoke test বাকি।
- NID private storage/provider, AdMob, push notification, owner Super Admin production secrets, signed AAB, Play Store review এবং বাস্তব ডিভাইস QA বাকি।
