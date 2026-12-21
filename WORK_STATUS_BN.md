# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## নির্ধারিত পণ্যের নিয়ম
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- আয় পরিকল্পনা Google AdMob; real IDs ও Google approval ছাড়া আয় চালু নয়।
- Super Admin: verified mobile number + password only; biometric নয়।
- Firebase: `basha-lagbe-6c3ab`; Android package: `com.bashalagbe.app`; Minimum SDK: 24।

## সর্বশেষ যাচাইকৃত কাজ
- Source policy workflow run `50862910377`: PASS; archive commit `97ab25c`।
- Android Build run `50862910284`: **72/72 backend tests PASS**, 0 fail; Android Debug APK build/verify/upload PASS।
- APK artifact ID: `17465410893`; size 13,230,796 bytes; SHA-256: `cdcc9ab7b8d543508d3cb25c64c8aaa4d81c165388d492be90eec5abd7b52ec9`।
- Super Admin: server-side Firebase owner UID + verified phone + bcrypt password; ১৫ মিনিটের JWT session; প্রতি ১৫ মিনিটে সর্বোচ্চ ৫ login attempt; successful login audit log; protected dashboard routes।
- Android-এ password prompt, memory-only session header এবং explicit sign-out।
- Root ও bundled Render config-এ `ADMIN_PHONE` private environment setting।
- Legacy Firebase ID `basha-4a10b` archive audit-এ নেই।

## এখনো বাহ্যিক সেবা/মালিকের credential লাগে
1. Firebase Phone Auth/Admin service account live setup এবং real OTP test।
2. Render secrets-এ actual owner UID, E.164 phone, bcrypt password hash, JWT secret ও Firebase service account configure।
3. Render API + PostgreSQL production deployment এবং HTTPS URL।
4. বাস্তব Android/iPhone device-এ install, OTP, listing, privacy, notification, deletion ও Super Admin login QA।
5. Secure identity-document private storage, consent, review, retention/deletion controls।
6. Real AdMob App ID/ad units, consent, Google approval ও live ad test।
7. Release signing key, signed AAB, Play Console review; iPhone Safari/PWA QA।

**সিদ্ধান্ত:** Source archive patch ও 72/72 automated tests সফল; Debug APK তৈরি হয়েছে। এটি production signed AAB, live service বা real-device QA নয়। কোনো পেমেন্ট করা হয়নি।
