# বাসা লাগবে — সংস্করণ ১.৬.৭

## এই ধাপে করা সংশোধন
- ভাড়া হয়েছে বলে বিজ্ঞাপন বন্ধ করলে বিজ্ঞাপনের contact phone field-ও খালি করা হয়; ব্যবহারকারীর account phone অপরিবর্তিত থাকে।
- ব্যবহারকারী নিজে বিজ্ঞাপন সরালে listing contact phone খালি হয়।
- অ্যাকাউন্ট বন্ধ হলে সংশ্লিষ্ট listing contact phone খালি হয়; account-এর phone_e164 মুছে বা বদলে দেওয়া হয় না।
- Admin কোনো বিজ্ঞাপন স্থায়ীভাবে সরালে listing contact phone খালি হয়।
- Admin dashboard-এ পুরোনো/রেকর্ডকৃত payment ledger-কে আয় বা AdMob revenue বলে ভুল বোঝার ঝুঁকি কমাতে label ও ব্যাখ্যা পরিষ্কার করা হয়েছে।
- এই নিয়মগুলোর জন্য regression test যোগ করা হয়েছে।
- Android versionCode 32, versionName 1.6.7।

## যাচাই
- Backend syntax + automated tests: ৬৭/৬৭ PASS।
- Web/server JavaScript syntax, project structure, XML/JSON, HTML parse এবং ZIP integrity পুনরায় যাচাই করা হবে final package-এ।

## এখনো অসম্পূর্ণ
Firebase Phone Auth, production Render API ও PostgreSQL, secure country-specific identity upload/review, AdMob integration, production Super Admin secrets/recovery, পূর্ণ localization, signed APK/AAB এবং real-device/Play Store QA এখনো করা হয়নি। এই source update live service বা APK/AAB build-এর প্রমাণ নয়।
