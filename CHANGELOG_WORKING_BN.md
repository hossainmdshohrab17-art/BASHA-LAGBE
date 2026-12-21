# কাজের নোট — ১.৫.৭


> **ঐতিহাসিক কাজের নোট — বর্তমান নীতির প্রমাণ নয়।** এই নথিতে পুরোনো TOTP/biometric, posting/rented fee, payment gateway এবং আগের test-count থাকতে পারে। বর্তমান নিয়মে browse/post/rented close/self-removal সম্পূর্ণ ফ্রি; Super Admin শুধু নিবন্ধিত মোবাইল নম্বর + পাসওয়ার্ড; আয়ের পরিকল্পিত উৎস AdMob। বর্তমান source archive-এ এসব পরিবর্তন প্রয়োগ ও CI-তে যাচাই বাকি। সর্বশেষ অবস্থা দেখুন: CURRENT_RULES_BN.md, OWNER_SUPER_ADMIN_SETUP_BN.md, DEPLOYMENT_BLOCKERS_BN.md এবং WORK_STATUS_BN.md।

- GitHub Actions workflow-এ `pull_request` trigger যোগ করা হয়েছে।
- Debug APK output না থাকলে CI এখন স্পষ্টভাবে fail করবে; artifact upload-এ missing output-ও fail করবে।
- Android versionCode ২২ এবং versionName ১.৫.৭ করা হয়েছে।
- Structural validator-এ CI trigger, APK output guard এবং version metadata checks যোগ হয়েছে।
- Backend test suite: ২৯টি পাস, ০টি ব্যর্থ।
- Structural validation: ৪ XML, ২ JSON; Firebase package, applicationId, namespace এবং logo checks পাস।
- APK/AAB এখনো তৈরি/পরীক্ষা হয়নি; স্থানীয় পরিবেশে Android SDK/Gradle নেই এবং GitHub Actions run হয়নি।
- NID secure workflow, production payment gateway, production backend configuration ও Play Store release এখনো অসম্পন্ন।
- Render deployment configuration থেকে পুরোনো `AD_PUBLICATION_FEE_BDT=50` সরানো হয়েছে; নতুন বিজ্ঞাপন বিনামূল্যে এবং ভাড়া-সম্পন্ন বিজ্ঞাপন বন্ধের ফি ৳১০০—এই নিয়মের সঙ্গে সেটআপ এখন সামঞ্জস্যপূর্ণ।
- Server-এর `.env.example` থেকেও অব্যবহৃত বিজ্ঞাপন-ফি environment switch সরানো হয়েছে; regression test যোগ করা হয়েছে যাতে পুরোনো paid-posting switch আর ফিরে না আসে।

## সার্ভার নিরাপত্তা সংশোধন — Firebase fail-closed
- Firebase Admin service-account JSON অনুপস্থিত বা ভুল JSON হলে সার্ভার এখন শুরু হবে না।
- `project_id` অবশ্যই `FIREBASE_PROJECT_ID`-এর সঙ্গে মিলতে হবে; BASHA LAGBE Render কনফিগে এটি `basha-lagbe-6c3ab`।
- উদ্দেশ্য: Firebase token verification বন্ধ থাকা অবস্থায় API-কে ভুল করে production-ready মনে করে চালু হতে না দেওয়া।
- যাচাই: backend test suite 36/36 পাস; Android structural validator পাস।

## প্রশাসনিক বিজ্ঞাপন Moderation Transaction Fix
- Admin যখন কোনো বিজ্ঞাপন সক্রিয়/স্থগিত/সরানো হিসেবে পরিবর্তন করেন, সেই পরিবর্তন ও Audit Log এখন একই PostgreSQL transaction-এ commit হয়।
- Audit Log লেখা ব্যর্থ হলে বিজ্ঞাপনের status পরিবর্তনও rollback হবে; ভুল 500 দেখিয়ে পরিবর্তন নীরবে থেকে যাওয়ার ঝুঁকি কমে।
- পরিবর্তনের সঙ্গে database connection release এবং not-found rollback-ও যুক্ত।
- যাচাই: backend suite ৪৫/৪৫ পাস; Android project validator পাস। বাস্তব PostgreSQL integration test ও Android build এখনো হয়নি।


## 1.5.8 — অ্যাডমিন হিসাব ও রিপোর্টের লেনদেন সুরক্ষা
- অ্যাডমিনের খরচ যোগ করা এবং তার Audit Log এখন একই PostgreSQL transaction-এ সংরক্ষিত হয়। Audit Log ব্যর্থ হলে খরচের রেকর্ডও rollback হয়।
- রিপোর্টের অবস্থা পরিবর্তন এবং Audit Log এখন একই transaction-এ হয়; রিপোর্ট না পাওয়া গেলে পরিবর্তন commit হয় না।
- এই দুই আচরণের জন্য regression test যোগ করা হয়েছে।

## রিপোর্ট জমা ও Audit Log একসঙ্গে সংরক্ষণ
- ব্যবহারকারীর রিপোর্ট তৈরি এবং Audit Log লেখাকে একই PostgreSQL Transaction-এ আনা হয়েছে।
- Audit Log ব্যর্থ হলে রিপোর্টও Rollback হবে; সংযোগ সব অবস্থায় release হবে।
- Regression test যোগ করা হয়েছে।
- যাচাই: সার্ভার টেস্ট ৪৮/৪৮ পাস; Android project structural validation পাস।

## রিপোর্ট টার্গেট যাচাই — ২০২৬-১২-১১
- রিপোর্ট জমা দেওয়ার আগে বিজ্ঞাপন/সক্রিয় অ্যাকাউন্ট বাস্তবে আছে কি না যাচাই করা হয়।
- টার্গেট যাচাই একই ডেটাবেস Transaction-এ `FOR SHARE` লকসহ হয়, যাতে যাচাই ও রিপোর্ট সংরক্ষণের মাঝখানে টার্গেট মুছে/পরিবর্তিত হয়ে রিপোর্ট orphan না হয়।
- টার্গেট না থাকলে Transaction বাতিল করে 404 ফেরত দেওয়া হয়।
- Regression test যোগ করা হয়েছে।

## 1.5.8 — বিজ্ঞাপনের ভাড়ার পরিমাণ যাচাই
- PostgreSQL `NUMERIC(14,2)`-এর সর্বোচ্চ সীমার বাইরে ভাড়ার পরিমাণ API-তে আগেই প্রত্যাখ্যান করা হয়; ফলে ভুল ইনপুটে ডেটাবেসের 500 ত্রুটি এড়ানো যায়।
- এই সীমা নিশ্চিত করতে Regression Test যোগ করা হয়েছে।

## 1.5.8 — রিপোর্ট স্প্যাম সীমিতকরণ
- লগইন করা প্রতিটি অ্যাকাউন্ট থেকে এক ঘণ্টায় সর্বোচ্চ ১০টি রিপোর্ট জমা দেওয়া যাবে।
- সীমা IP নয়, সার্ভারে যাচাইকৃত account ID অনুযায়ী গণনা হয়; ফলে একই অ্যাকাউন্ট একাধিক নেটওয়ার্ক ব্যবহার করেও সীমা এড়াতে পারবে না।
- সীমা অতিক্রম করলে Express rate limiter 429 দেবে; রিপোর্ট তৈরি বা Audit Log Transaction শুরু হবে না।
- Regression test যোগ করা হয়েছে। যাচাই: সার্ভার টেস্ট ৫২/৫২ পাস।

### রিপোর্ট সীমা: PostgreSQL-ভিত্তিক একক হিসাব
- প্রতি অ্যাকাউন্টে এক ঘণ্টায় সর্বোচ্চ ১০টি রিপোর্টের সীমা এখন PostgreSQL transaction ও advisory lock দিয়ে প্রয়োগ হয়।
- ফলে API process restart বা একাধিক server instance থাকলেও একই অ্যাকাউন্টের concurrent রিপোর্ট অনুরোধ একসঙ্গে সীমা অতিক্রম করতে পারে না।
- সার্ভার টেস্টে SQL guard যাচাই করা হয়েছে; বাস্তব PostgreSQL concurrency test এখনো চালানো হয়নি।


## ১.৫.৮ — অ্যাডমিন লগইন ইনপুট সুরক্ষা
- Admin login-এ ইমেইল, পাসওয়ার্ড ও ৬-সংখ্যার TOTP ইনপুটের দৈর্ঘ্য/ফরম্যাট যাচাই যোগ করা হয়েছে।
- bcrypt-এর ৭২ UTF-8 byte সীমা অতিক্রম করা পাসওয়ার্ড bcrypt যাচাইয়ের আগেই প্রত্যাখ্যান করা হয়; এতে অপ্রয়োজনীয় CPU কাজ ও bcrypt truncation-জনিত বিভ্রান্তি কমে।
- পাসওয়ার্ড hash তৈরির helper-এও একই ৭২-byte সীমা প্রয়োগ করা হয়েছে।

## 1.5.8 — অ্যাকাউন্ট মুছে ফেলার সময় ব্যক্তিগত ফোন নম্বর সংরক্ষণ
- অ্যাকাউন্ট ডিলিটের সময় আগে `users.phone_e164`-এ একটি placeholder নম্বর বসানো হচ্ছিল। এটি ব্যবহারকারীর মূল অ্যাকাউন্ট ফোন নম্বর সংরক্ষণের শর্তের সঙ্গে সাংঘর্ষিক ছিল।
- এখন অ্যাকাউন্ট ডিলিটে `account_status` ও `identity_status` বদলায়, কিন্তু `users.phone_e164` অপরিবর্তিত থাকে।
- বিজ্ঞাপনের public contact number আলাদাভাবে placeholder দিয়ে অকার্যকর করা হয় এবং বিজ্ঞাপন `removed` হয়; ডিলিট হওয়া অ্যাকাউন্ট লগইন করতে পারে না।
- Regression test যোগ/কঠোর করা হয়েছে: অ্যাকাউন্ট ডিলিটে user phone update নিষিদ্ধ এবং public listing contact clear হওয়া আবশ্যক।


## ১২ ডিসেম্বর ২০২৬ — সর্বশেষ নিয়মের সংশোধন
এই ফাইলে থাকা আগের ৳৫০/৳১০০ fee-সংক্রান্ত নোটগুলো ঐতিহাসিক। সর্বশেষ ১.৫.৯ নিয়ম অনুযায়ী ব্যবহারকারীর কাছ থেকে কোনো পোস্টিং, rented-close, service বা subscription fee নেওয়া হবে না। বিজ্ঞাপন দেওয়া, খোঁজা, ভাড়া হলে বন্ধ করা ও নিজের বিজ্ঞাপন মুছে ফেলা সম্পূর্ণ ফ্রি। মালিকের সম্ভাব্য আয় কেবল AdMob বিজ্ঞাপন; সেটি এখনো সংযুক্ত নয়।
