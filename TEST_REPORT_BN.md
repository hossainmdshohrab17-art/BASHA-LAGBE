# BASHA-LAGBE 1.5.9 — সর্বশেষ সোর্স পরীক্ষা

তারিখ: ১২ ডিসেম্বর ২০২৬

## পরীক্ষার ফল
`server/` ডিরেক্টরিতে `npm run check` চালানো হয়েছে।
- Backend automated tests: ৫৮/৫৮ সফল, ০ ব্যর্থ।
- Backend ও web JavaScript syntax: PASS।
- Web HTML parse: PASS।
- Android XML/Firebase package/logo validation: PASS।
- Source ZIP integrity: PASS।

## এই সংস্করণে যাচাই
- নতুন বিজ্ঞাপন দেওয়া, খোঁজা, ভাড়া হলে বন্ধ করা ও নিজের বিজ্ঞাপন মুছে ফেলা ফ্রি; কোনো user fee নেই।
- Global ISO country/currency code ও E.164 phone validation-এর source guard আছে।
- ভাড়া হলে বিজ্ঞাপন active public list থেকে বাদ যায়; public contact আর প্রকাশ হয় না।
- account phone অক্ষত থাকে এবং listing record private history-তে থাকে।
- NID নিরাপদ workflow না থাকায় কোনো NID file collect/upload করা হয় না; identity verification ছাড়া listing publication আটকে থাকে।

## সীমাবদ্ধতা
- Live Firebase OTP, production API/PostgreSQL, global country-by-country operation পরীক্ষা হয়নি।
- AdMob SDK/App ID/ad units যুক্ত নয়; বিজ্ঞাপন-আয় চালু হয়নি।
- UI বর্তমানে বাংলা ও English; পূর্ণ স্থানীয় ভাষা অনুবাদ বাকি।
- NID secure upload/review/retention/deletion workflow নেই।
- Super Admin production setup ও fingerprint recovery live-tested নয়।
- Android APK/AAB compile এবং real-device QA করা হয়নি; এই পরিবেশে Android SDK/Gradle নেই।
- এটি source QA; Play Store readiness-এর প্রমাণ নয়।

## সংস্করণ ১.৬.৩ — Super Admin ফিঙ্গারপ্রিন্ট নিবন্ধন
- Super Admin প্রবেশের আগে অ্যাপের ভেতরে মালিকের ফিঙ্গারপ্রিন্ট নিবন্ধন প্রয়োজন।
- Android BiometricPrompt + Android Keystore-এর per-use cryptographic key দিয়ে নিবন্ধন/প্রবেশ যাচাই হয়; ফিঙ্গারপ্রিন্টের ছবি বা টেমপ্লেট অ্যাপ সংরক্ষণ করে না।
- সার্ভারের Super Admin UID অনুমোদন ছাড়া নিবন্ধন বাটন দেখায় না; সাধারণ ব্যবহারকারীর জন্য ফিঙ্গারপ্রিন্ট বাধ্যতামূলক নয়।
- ফোনে নিবন্ধিত biometric পরিবর্তিত হলে Keystore key invalid হতে পারে; তখন মালিককে পুনরায় নিবন্ধন করতে হবে। নতুন ফোনে সার্ভার-মালিকানা যাচাইয়ের পর নতুন ডিভাইসে নিবন্ধন প্রয়োজন।
- যাচাই: `npm run check` — ৬১টি পরীক্ষা পাস। Android APK build/device test এই পরিবেশে করা হয়নি।
