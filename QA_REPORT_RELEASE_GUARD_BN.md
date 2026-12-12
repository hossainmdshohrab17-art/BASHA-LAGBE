# বাসা লাগবে — Release Safety QA

## এই সংশোধনে যা করা হয়েছে
- Gradle `bundleRelease`, `assembleRelease` এবং `packageRelease` task শুরু হওয়ার আগে বাস্তব HTTPS API URL যাচাই করে।
- `YOUR-API` placeholder থাকলে release বন্ধ হয়।
- চারটি Android signing environment variable সম্পূর্ণ না থাকলে release বন্ধ হয়।
- Debug APK তৈরিতে এই production-only বাধা নেই।

## এই পরিবেশে চালানো পরীক্ষা
- Backend/source guard tests: 35 passed, 0 failed।
- Python structural validator: 4 XML ও 2 JSON ফাইল যাচাই পাস; package, Firebase package এবং logo পাওয়া গেছে।
- Android Gradle compile: চালানো যায়নি; এই runtime-এ Android SDK/Gradle নেই।
- GitHub Actions: এই পরিবর্তনের জন্য চালানো হয়নি।

## সীমাবদ্ধতা
এই রিপোর্ট APK/AAB build success, device QA, live backend, payment integration, NID upload বা Play Store release-এর প্রমাণ নয়।
