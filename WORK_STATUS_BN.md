# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## পণ্যের চূড়ান্ত নিয়ম
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- আয় পরিকল্পনা Google AdMob; real IDs ও Google approval ছাড়া আয় চালু নয়।
- Super Admin: verified mobile number + password only; biometric নয়। Password check, short-lived session ও server-side owner check বাধ্যতামূলক।
- Firebase: `basha-lagbe-6c3ab`; Android package: `com.bashalagbe.app`; Minimum SDK: 24।

## সর্বশেষ যাচাইকৃত সোর্স কাজ
- Source policy workflow run `50862711285`: PASS; commit `93ecf61`-এ source archives update push হয়েছে।
- Server: Firebase owner UID + verified E.164 phone + bcrypt password; ১৫ মিনিটের session; ১৫ মিনিটে সর্বোচ্চ ৫ login attempt; protected dashboard routes; successful login audit log।
- Android: Super Admin password prompt, session header এবং explicit sign-out; token app memory-তে থাকে, disk-এ নয়।
- Root ও bundled Render Blueprint-এ `ADMIN_PHONE` private env setting sync হয়েছে।
- পুরোনো Firebase ID `basha-4a10b` archive audit-এ পাওয়া যায়নি।
- Android Build run `50862590461` আগের archive snapshot-এ PASS; latest source archive commit `93ecf61`-এর পর নতুন CI build এখনো যাচাইাধীন।

## আগে সফল হওয়া CI
- Android Build run `50862295012`: backend automated checks PASS; Debug APK compile, verify ও upload PASS।
- এটি Debug APK; production signed AAB নয় এবং real-device QA নয়।

## বাস্তব সেবা/মালিকের credential ছাড়া অসম্ভব
1. Firebase Phone Auth/Admin service account live setup এবং বাস্তব OTP test।
2. Super Admin-এর actual UID, verified E.164 phone ও bcrypt password hash নিরাপদ server secrets-এ সেট করে live login test।
3. Render API + PostgreSQL production deployment এবং HTTPS URL।
4. Real Android/iPhone device-এ install, OTP, listings, privacy, notification, deletion ও Super Admin login QA।
5. Secure identity-document private storage, consent, review, retention/deletion controls।
6. Real AdMob app/ad-unit IDs, consent, Google approval ও live ad test।
7. Release signing key, signed AAB, Play Console review; iPhone Safari/PWA QA।

**সিদ্ধান্ত:** Source changes committed; prior Debug APK CI successful. Latest archive commit-এর CI verification, live deployment, device QA, AdMob revenue ও signed AAB এখনো বাকি। কোনো পেমেন্ট করা হয়নি।
