# বাসা লাগবে ১.৫.৬ — সোর্স যাচাই প্রতিবেদন

## এই সংস্করণে নতুন কাজ
- GitHub Actions Android build job-এ Android resource ও Firebase package validation যোগ হয়েছে।
- `scripts/validate_project.py` XML, JSON, Android applicationId/namespace, Firebase package name এবং অ্যাপ লোগো যাচাই করে।
- Android versionCode ২১ এবং versionName ১.৫.৬ করা হয়েছে।

## স্থানীয়ভাবে সম্পন্ন যাচাই
- Backend Node.js test suite: ২৯টি পাস, ০টি ব্যর্থ।
- Android/XML resource: ৪টি XML ফাইল parse হয়েছে।
- JSON: ২টি JSON ফাইল parse হয়েছে।
- JavaScript: ১৪টি ফাইল `node --check`-এ পাস।
- Firebase config-এ `com.bashalagbe.app` package পাওয়া গেছে।
- App logo ফাইল উপস্থিত ও আকার যাচাই হয়েছে।

## এখনো যাচাই হয়নি
- Gradle/Android SDK এই স্থানীয় পরিবেশে নেই; তাই APK/AAB build এখানে চালানো যায়নি।
- GitHub Actions-এ এই commit push/run হয়নি; CI build status অজানা।
- বাস্তব ডিভাইসে OTP, server API, payment, NID, admin, notifications এবং account deletion end-to-end পরীক্ষা হয়নি।
- bKash/Nagad merchant checkout ও webhook, secure NID private storage, production hosting/domain, owner secrets এবং Play Store release এখনো configure হয়নি।

**এই প্রতিবেদন সোর্স-স্তরের যাচাই; এটি APK build বা Play Store readiness-এর প্রমাণ নয়।**
