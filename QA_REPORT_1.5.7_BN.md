# বাসা লাগবে ১.৫.৭ — সোর্স যাচাই প্রতিবেদন

## এই সংস্করণে সংশোধন
- GitHub Actions এখন `main`-এ push, `main`-এর Pull Request এবং manual dispatch-এ চলে।
- Android debug APK না তৈরি হলে workflow ব্যর্থ হবে; artifact upload-এ ফাইল না থাকলেও ব্যর্থ হবে।
- Android versionCode ২২ এবং versionName ১.৫.৭ করা হয়েছে।
- Structural validator এখন workflow trigger, APK output guard এবং version metadata-ও পরীক্ষা করে।

## স্থানীয়ভাবে সম্পন্ন যাচাই
- Backend Node.js test suite: ২৯টি পাস, ০টি ব্যর্থ।
- Structural validation: ৪টি XML ও ২টি JSON parse হয়েছে; package, Firebase package ও logo যাচাই পাস।
- CI configuration/version guard validator পাস।

## এখনো যাচাই হয়নি
- এই পরিবেশে Android SDK/Gradle নেই; তাই APK/AAB build চালানো যায়নি।
- GitHub-এ ১.৫.৭ push হয়নি এবং Actions run হয়নি; CI build status অজানা।
- বাস্তব ডিভাইসে OTP, API, payment, NID, admin, notification ও account deletion end-to-end পরীক্ষা হয়নি।
- bKash/Nagad merchant checkout ও webhook, secure NID private storage, production hosting/domain, owner secrets এবং Play Store release এখনো configure হয়নি।

**এই প্রতিবেদন সোর্স-স্তরের যাচাই; এটি APK build, device QA বা Play Store readiness-এর প্রমাণ নয়।**
