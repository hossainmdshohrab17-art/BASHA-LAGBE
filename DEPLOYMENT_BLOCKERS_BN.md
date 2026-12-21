# BASHA LAGBE — পেমেন্টের আগে/পরে কাজের বাধা

## বিনা-পেমেন্টে প্রস্তুত বা করা সম্ভব
- Source-level free model: browse, post, rented close এবং নিজের listing remove—সব ফ্রি।
- ISO country/currency code ও E.164 phone validation; public listing feed-এ phone number প্রকাশ না করা।
- Android Minimum SDK 24 configuration।
- Play Store listing text ও privacy/security preparation-এর draft।
- Backend automated tests ও source audit চালানো (source archive থেকে extract করা সম্ভব হলে)।
- Super Admin-এর password-only policy: নির্ধারিত mobile number + password; biometric নয়; server-side owner authorization।
- Android debug build/QA চালানো, যদি CI source ও build configuration সঠিকভাবে প্রস্তুত হয়।

## এখনকার যাচাইকৃত blocker
1. Source code ও tests server.zip এবং app(2).zip-এর ভেতরে। বর্তমান CI-তে source-guard test fingerprint/BIOMETRIC_STRONG বাধ্যতামূলক করছে; নতুন password-only সিদ্ধান্তের সঙ্গে এটি সাংঘর্ষিক। ZIP-এর ভেতরের source ও test সংশোধন এবং পুনরায় pack/commit করা বাকি।
2. Android Build workflow source-guard failure-এর কারণে Android preparation/build ধাপে পৌঁছায়নি; Debug APK তৈরি হয়েছে—এমন প্রমাণ নেই।
3. Release workflow-তে Production API URL, আসল AdMob App ID/Ad Unit IDs এবং Android signing keystore secrets অনুপস্থিত।
4. Render backend/database, Firebase Phone Auth/Admin configuration, production HTTPS domain ও owner secrets live deployment/verification বাকি।
5. Identity document storage/review নিরাপদভাবে configure না হওয়া পর্যন্ত NID/ID সংগ্রহ বা সংশ্লিষ্ট ad publication চালু করা যাবে না।
6. পূর্ণ বহু-ভাষা অনুবাদ, real-device QA, Play Store review এবং iOS release path বাকি।

## নিরাপত্তা ও খরচ
- ব্যবহারকারীর কাছ থেকে browse/post/remove-এর জন্য কোনো ফি নেওয়া হবে না।
- Payment gateway প্রয়োজন নেই, যদি ভবিষ্যতে নতুন কোনো paid feature যোগ না করা হয়।
- Secret, password, service-account JSON, signing key বা GitHub token source control বা chat-এ দেওয়া যাবে না।
- Hosting, Play Console registration/payment, domain বা অন্যান্য paid provider খরচের আগে ব্যবহারকারীর অনুমতি নিতে হবে।

## সমাপ্তির মানদণ্ড
কোনো কাজকে complete বলা যাবে কেবল source commit, সফল automated checks, বাস্তব build artifact এবং প্রয়োজনীয় QA evidence পাওয়া গেলে। CI test disable/skip করে green দেখানো গ্রহণযোগ্য নয়।
