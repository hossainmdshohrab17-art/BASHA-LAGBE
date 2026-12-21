# বাসা লাগবে — BASHA LAGBE

**পরিধি:** Global foundation | **বর্তমান UI ভাষা:** বাংলা ও English | **Android package:** `com.bashalagbe.app` | **Minimum SDK:** 24

## বর্তমান পণ্যের নিয়ম
- বিজ্ঞাপন দেওয়া, বাসা/রুম/রুমমেট খোঁজা, ভাড়া হলে বিজ্ঞাপন বন্ধ করা এবং নিজের বিজ্ঞাপন মুছে ফেলা—সবই সম্পূর্ণ ফ্রি। কোনো posting fee, rented fee, service charge বা subscription নেই।
- পরিকল্পিত আয়ের উৎস Google AdMob; বাস্তব AdMob IDs, consent configuration, approval এবং live testing ছাড়া আয় চালু বলা যাবে না।
- আন্তর্জাতিক E.164 ফোন নম্বর, ISO country code ও ISO currency code-এর ভিত্তি রয়েছে; বাস্তব বহু-দেশ QA বাকি।
- Public listing feed-এ phone number প্রকাশ করা যাবে না; contact কেবল authenticated user-কে active listing-এর জন্য।
- নিরাপদ private identity storage, consent, restricted review, audit, retention ও deletion ব্যবস্থা না থাকলে NID সংগ্রহ এবং সংশ্লিষ্ট publication fail-closed থাকবে।
- Super Admin: শুধু নির্ধারিত mobile number + password; fingerprint/Face Unlock/biometric gate নয়। Admin permission server-side owner identity/UID দিয়ে enforce করতে হবে।

## Source ও CI সম্পর্কে
- Android ও backend source বর্তমানে repository-র ZIP archive-এ রয়েছে।
- সর্বশেষ যাচাইকৃত CI-তে Android Build source-guard ধাপে fingerprint requirement-এর কারণে ব্যর্থ; Android APK build ধাপে পৌঁছায়নি।
- Release Bundle workflow-তে production API URL, real AdMob IDs এবং signing keystore secrets অনুপস্থিত; signed AAB তৈরি হয়নি।
- ZIP-এর ভেতরের source ও tests পরিবর্তন/পুনরায় প্যাক না করা পর্যন্ত password-only Super Admin policy source-এ সম্পূর্ণ বাস্তবায়িত হয়েছে বলা যাবে না।

## পেমেন্টের আগে করা সম্ভব
- Source/test archive সংশোধন, backend automated tests, source validation এবং Android debug APK build/QA।
- Play Store listing/privacy documentation প্রস্তুত করা।
- Firebase/Render-এর free-tier configuration যতদূর সম্ভব প্রস্তুত করা।

## এখনও প্রয়োজন
- Backend/API ও PostgreSQL deployment, Firebase Phone Auth/Admin configuration, private owner secrets, production HTTPS URL।
- নিরাপদ identity verification ব্যবস্থা, পূর্ণ localization, notifications এবং real-device QA।
- Release signing key/secrets, real AdMob IDs/approval, Play Console submission এবং store review।

**Status:** Source package; installable APK/AAB বা live production service নয়। Tests/build-এর সফল evidence ছাড়া production-ready বা Play Store-ready বলা যাবে না।
