# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## পণ্যের চূড়ান্ত নিয়ম
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- আয় পরিকল্পনা Google AdMob; real IDs ও Google approval ছাড়া আয় চালু নয়।
- Super Admin: verified mobile number + password only; biometric নয়। Password check ও short-lived session server-side enforce হয়।
- Firebase: `basha-lagbe-6c3ab`; Android package: `com.bashalagbe.app`; Minimum SDK: 24।

## সর্বশেষ বাস্তব CI প্রমাণ
- Source archive policy workflow run `50862426243`: PASS; backend ও Android ZIP-এ Super Admin password flow patch; archive ZIP integrity PASS; legacy Firebase ID search PASS।
- Android Build run `50862295012`: backend automated checks PASS; Debug APK compile, verify ও upload PASS।
- Run `50862295012` commit `631887fabf564ace39b38d46276a908a096698d6`-এ চলেছে; পরবর্তী archive config sync commit `ef4a9c2`-এর পর পুনরায় build দরকার।
- Debug APK production signed AAB নয়; বাস্তব ফোনে install/OTP/end-to-end QA এখনো প্রমাণিত নয়।

## সোর্সে সম্পন্ন
- Super Admin login route: verified Firebase owner UID + verified E.164 phone + bcrypt password; client-supplied phone/role বিশ্বাস করে না।
- Super Admin access token ১৫ মিনিটে expire হয়; প্রতি ১৫ মিনিটে সর্বোচ্চ ৫ login attempt; overview/notifications route token ছাড়া খোলে না।
- Android Super Admin password dialog এবং server session header যোগ হয়েছে; token শুধু app process memory-তে থাকে।
- Root ও bundled Render Blueprint-এ `ADMIN_PHONE` private env setting যোগ হয়েছে।
- Listing browse/post/close/remove free; public feed-এ contact number প্রকাশ হয় না।
- Firebase config copies source archives-এ canonical project config-এর সঙ্গে sync করা হয়েছে।

## এখনো করা সম্ভব, কিন্তু বাস্তব সেবা/মালিকের credential লাগে
1. Super Admin-এর actual UID, verified E.164 phone ও bcrypt password hash নিরাপদ server secrets-এ সেট করে live login test।
2. Firebase Phone Auth/Admin service account live test।
3. Render API + PostgreSQL deployment ও production HTTPS URL।
4. Real-device Android install, OTP, listings, privacy, notifications, deletion ও Super Admin login QA।
5. Secure identity-document private storage, consent, admin review, retention/deletion controls।
6. Real AdMob app/ad-unit IDs, consent, Google review এবং live ad test।
7. Release signing key, signed AAB, Play Console review; iPhone Safari/PWA QA।

**সিদ্ধান্ত:** Source changes ও Debug APK CI সফল; production/live service, real-device QA, AdMob revenue, signed AAB বা Play Store release সম্পন্ন বলা যাবে না। কোনো পেমেন্ট করা হয়নি।
