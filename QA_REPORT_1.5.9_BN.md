# QA রিপোর্ট — BASHA LAGBE 1.5.9 Global Free Model

## এই ধাপে পরিবর্তন
- ব্যবহারকারীর সব কাজ ফ্রি: বিজ্ঞাপন পোস্ট, বাসা খোঁজা, ভাড়া হলে বন্ধ করা এবং নিজে বিজ্ঞাপন সরানো।
- Backend global ISO country/currency code গ্রহণ করে এবং country filter সমর্থন করে।
- Android/Web-এ international E.164 phone validation এবং দেশ/মুদ্রা ইনপুট যোগ হয়েছে।
- Web price display listing currency অনুযায়ী format হয়।
- Firebase Android config, package ID এবং logo structural validator-এ যাচাই হয়েছে।

## পরীক্ষার ফল
- Backend automated tests: 58 passed, 0 failed.
- Node syntax checks: backend ও web JavaScript পাস।
- HTML parser: পাস।
- Python structural validator: 4 XML ও 2 JSON যাচাই পাস; package/Firebase package/logo পাওয়া গেছে।

## যা এখনো পরীক্ষা/বাস্তবায়ন হয়নি
- Android Gradle compile: এই runtime-এ Gradle/Android SDK নেই; APK/AAB build করা যায়নি।
- Real-device QA: করা হয়নি।
- AdMob SDK/App ID/Ad Unit ID: সংযুক্ত নয়; বিজ্ঞাপন থেকে আয় এখনো চালু নয়।
- সম্পূর্ণ বহু-ভাষা UI: বর্তমানে বাংলা ও ইংরেজি; অন্যান্য ভাষার অনুবাদ বাকি।
- Secure NID upload/review/retention নেই; তাই listing publication gate এখনো বন্ধ।
- Production API/database/Firebase Admin secrets/HTTPS domain/Play signing এখনো deploy করা হয়নি।

এই রিপোর্ট সোর্স-পরীক্ষার ফল; এটি APK build success, live monetization বা Play Store approval-এর প্রমাণ নয়।
