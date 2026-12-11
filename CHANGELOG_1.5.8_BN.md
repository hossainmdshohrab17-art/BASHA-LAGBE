# পরিবর্তন তালিকা — ১.৫.৮

- NID যাচাইয়ের নিয়ম NID কার্ডের সামনে ও পেছনের ছবি; ভিডিও সেলফি নয়।
- ডাটাবেস schema থেকে পুরোনো selfie-video object-key field সরানো হয়েছে। পুরোনো ডাটাবেসে migration চললে অব্যবহৃত কলামটিও বাদ যাবে।
- Regression test যোগ/পরিবর্তন করে নিশ্চিত করা হয়েছে যে selfie-video field আর schema-তে নেই।
- Android versionName 1.5.8 এবং versionCode 23।

## গুরুত্বপূর্ণ সীমাবদ্ধতা
এই পরিবর্তন NID upload বা verification চালু করে না। নিরাপদ private storage, consent, restricted admin review, retention/deletion workflow না হওয়া পর্যন্ত NID জমা বন্ধ এবং ad publishing identity gate-এ বন্ধ থাকবে।


### Release safety guard (পরবর্তী সংশোধন)
- Gradle থেকে সরাসরি release APK/AAB বানাতে গেলে বাস্তব HTTPS API URL এবং Android signing keystore বাধ্যতামূলক।
- Placeholder API URL বা unsigned release artifact তৈরি ঠেকাতে `bundleRelease` ও `assembleRelease` task-এ preflight check যোগ হয়েছে।
- Debug APK QA-র জন্য আগের মতোই তৈরি করা যাবে।

### নিরাপত্তা সংশোধন — API response caching
- API-এর সব response-এ `Cache-Control: no-store, no-cache, must-revalidate, private`, `Pragma: no-cache` এবং `Expires: 0` যোগ করা হয়েছে।
- ফোন নম্বর, অ্যাকাউন্ট অবস্থা, পেমেন্ট ও প্রশাসনিক তথ্য থাকা API response browser বা intermediary cache-এ জমা থাকা প্রতিরোধে এই নীতি প্রয়োগ করা হয়েছে।
- Regression test যোগ করা হয়েছে।
