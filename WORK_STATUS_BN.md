# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## পণ্যের নিয়ম
- Browse, post, rented close এবং নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- Monetization পরিকল্পনা Google AdMob; বাস্তব IDs ও approval ছাড়া revenue চালু নয়।
- Super Admin-এর নতুন সিদ্ধান্ত: শুধু নির্ধারিত mobile number + password। Fingerprint/Face Unlock/biometric নয়।
- Super Admin authorization server-side owner identity/UID দ্বারা enforce করতে হবে।

## পূর্বে যাচাইকৃত source capabilities
- Global country/currency/phone validation foundation।
- Apartment, room, house ও roommate listing model।
- Public feed-এ phone number গোপন; contact শুধু authenticated route-এ active listing-এর জন্য।
- Secure identity storage না থাকলে ID collection/publication fail-closed।
- Android Minimum SDK 24 configuration।

## বর্তমান CI প্রমাণ
- সর্বশেষ দেখা Android Build run: source-guard test ব্যর্থ; Android build ধাপে পৌঁছায়নি।
- ব্যর্থ test এখনো BIOMETRIC_STRONG/fingerprint registration প্রত্যাশা করছে; এটি password-only policy-র সঙ্গে মেলে না।
- Release Bundle Check-এ release configuration/signing validation ব্যর্থ; production API URL, real AdMob IDs ও signing keystore secrets অনুপস্থিত।
- এই run-গুলোতে Debug APK বা signed AAB তৈরি হয়েছে—এমন artifact evidence নেই।

## পেমেন্টের আগে করণীয়
1. server.zip ও Android archive-এর source/test থেকে biometric implementation ও biometric-only test expectation সরিয়ে password-only Super Admin flow বাস্তবায়ন।
2. Server-side owner authorization, password hashing, rate limit, secure sessions, recovery ও audit tests যোগ/চালানো।
3. Backend suite ও source validation চালানো।
4. Android debug APK build করে artifact install/manifest/package/Firebase config যাচাই।
5. Privacy/security documentation এবং Play Store listing draft চূড়ান্ত করা।
6. Render/Firebase-এর free configuration যতদূর সম্ভব প্রস্তুত করা; paid plan/কার্ড ছাড়া live hosting নিশ্চিত বলা যাবে না।

## পেমেন্ট/অ্যাকাউন্ট নির্ভর কাজ
- Production hosting/database plan বা paid usage, domain (যদি কেনা হয়)।
- AdMob account/app approval ও real ad unit IDs।
- Android release signing secrets নিরাপদে তৈরি/সংরক্ষণ।
- Play Console account registration fee এবং store submission।
- এসবের কোনোটির secret/password GitHub বা chat-এ commit করা যাবে না।

**সততা নোট:** এই নথির আপডেট কেবল পরিকল্পনা ও অবস্থা পরিষ্কার করে। ZIP archive-এর source code এখনো সংশোধন/commit হয়েছে বা Android build সম্পন্ন হয়েছে—এমন দাবি নয়।


## ২১ ডিসেম্বর ২০২৬ — Super Admin নীতি সংশোধন
- Android Super Admin-এর পুরোনো biometric বাধ্যবাধকতা source archive-এর backend access response থেকে সরানো হয়েছে।
- পুরোনো biometric-ভিত্তিক source-guard test-কে password-only/non-biometric নীতির সঙ্গে সামঞ্জস্য করা হয়েছে।
- সংশোধিত server.zip commit: 9c89e2731db73217c0ad1cd4229dad187fcb6d8c
- সতর্কতা: Super Admin-এর অতিরিক্ত মোবাইল নম্বর + পাসওয়ার্ড যাচাই এখনো Android/API-তে সম্পূর্ণ বাস্তবায়িত ও যাচাইকৃত নয়; বর্তমান access guard Firebase owner UID-নির্ভর। তাই এই সংশোধনকে সম্পূর্ণ Super Admin login হিসেবে গণ্য করা যাবে না।
- নতুন source-সহ Android CI পুনরায় চালানো প্রয়োজন; পুরোনো run আগের commit checkout করেছিল এবং তার biometric assertion failure এখনো বর্তমান source-পরীক্ষার ফল নয়।
