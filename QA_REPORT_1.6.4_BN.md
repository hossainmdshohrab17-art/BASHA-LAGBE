# QA রিপোর্ট ১.৬.৪

## এই পরিবেশে চালানো পরীক্ষা (১২ ডিসেম্বর ২০২৬)
- `node --test server/test/*.test.js`: ৬৩/৬৩ PASS।
- `python3 scripts/validate_project.py`: PASS (৬টি XML, ২টি JSON; package/Firebase package/logo structural validation)।
- ৮টি JavaScript source file-এ `node --check`: PASS।
- `unzip -t` source archive: PASS।
- নতুন regression test নিশ্চিত করে GitHub Actions release job যাচাইকৃত API URL Gradle-এ `-PAPI_BASE_URL` হিসেবে পাঠায়; Android country filter-ও পরীক্ষা করা হয়েছে।

## এখনো সম্পন্ন নয়
- Android SDK/Gradle এই runtime-এ নেই; APK/AAB compile করা হয়নি।
- GitHub Actions-এ পরিবর্তন push করে remote CI চালানো হয়নি; linked GitHub access-এ ব্যবহারকারীর `BASHA-LAGBE` repository পাওয়া যায়নি।
- Production API/PostgreSQL/Firebase Admin credentials এবং owner UID deploy হয়নি।
- Country-specific secure identity document upload, consent, restricted review, retention/deletion controls নেই; তাই identity collection বন্ধ এবং listing publication `verified` না হওয়া পর্যন্ত blocked।
- AdMob configuration ও release signing keystore নেই।
- বাস্তব Android ফোনে fingerprint, OTP, listing ও network end-to-end QA হয়নি।
