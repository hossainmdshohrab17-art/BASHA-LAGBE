# BASHA LAGBE — Global Free Model (১.৫.৯)

## ব্যবহারকারীর জন্য শূন্য ফি
- বিজ্ঞাপন পোস্ট: ফ্রি।
- বাসা/রুম/রুমমেট খোঁজা: ফ্রি।
- ভাড়া হয়ে গেলে বিজ্ঞাপন বন্ধ: ফ্রি।
- বিজ্ঞাপনদাতা নিজে বিজ্ঞাপন সরাতে পারবেন: ফ্রি।
- কোনো সাবস্ক্রিপশন, পোস্টিং ফি বা সার্ভিস চার্জ নেই।

## আন্তর্জাতিক ভিত্তি
- API এখন ISO 3166-1 alpha-2 country code এবং ISO 4217 currency code গ্রহণ করে।
- পাবলিক ফিডে দেশ দিয়ে ফিল্টার করা যায়; ফোন নম্বর পাবলিক ফিডে প্রকাশ হয় না।
- লগইনে E.164 আন্তর্জাতিক ফোন নম্বর গ্রহণ করা হয়।
- Android/Web listing form-এ দেশ ও মুদ্রা কোড দেওয়া যায়।
- ওয়েব UI browser locale অনুযায়ী প্রথম ভাষা বেছে নেয়; বর্তমানে সম্পূর্ণ UI অনুবাদ বাংলা ও ইংরেজিতে সীমিত। অন্য ভাষার পূর্ণ অনুবাদ এখনো যোগ করা হয়নি।

## বিজ্ঞাপন থেকে মালিকের আয়
- AdMob SDK, AdMob App ID এবং প্রতিটি ad placement-এর Ad Unit ID এখনো সংযুক্ত নয়।
- তাই এই সোর্সে এখনো AdMob বিজ্ঞাপন পরিবেশন বা আয় তৈরি হচ্ছে না। Google AdMob অ্যাকাউন্টে App ID/Ad Unit ID তৈরি ও নীতিমালা যাচাইয়ের পর SDK integration এবং বাস্তব বিজ্ঞাপন পরীক্ষা করতে হবে।

## নিরাপত্তা/প্রকাশের বাধা
- NID front/back secure private upload, consent, review এবং retention pipeline অনুপস্থিত; তাই NID সংগ্রহ ও বিজ্ঞাপন প্রকাশ এখনো নিরাপদভাবে চালু করা হয়নি।
- Firebase Android config আছে; কিন্তু Firebase Admin credentials, production database, HTTPS API domain এবং owner secrets deploy করতে হবে।
- Play Store-এর signed AAB, real-device QA ও policy review বাকি।
- Android SDK/Gradle build এই runtime-এ অনুপস্থিত থাকলে APK তৈরি হয়েছে বলে দাবি করা যাবে না।
