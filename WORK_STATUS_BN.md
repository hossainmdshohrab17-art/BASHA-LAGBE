# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## নির্ধারিত নিয়ম
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- আয় পরিকল্পনা Google AdMob; real IDs ও Google approval ছাড়া আয় চালু নয়।
- Super Admin: verified mobile number + password only; biometric নয়।
- Firebase: `basha-lagbe-6c3ab`; Android package: `com.bashalagbe.app`; Minimum SDK: 24।

## সর্বশেষ যাচাইকৃত সোর্স ও CI
- Source policy run `50864471528`: PASS; archive commit `38761c9`।
- Android Build run `50864471538`: **73/73 backend tests PASS**, 0 fail; web JavaScript syntax check PASS; Android Debug APK build/verify/upload PASS।
- APK artifact ID `17466140388`; size 13,230,796 bytes; SHA-256 `6b61e068a02362bd736262596422c102d810e5e4509d498d1c19bdea7d800620`।
- Super Admin: verified Firebase owner UID + E.164 phone + bcrypt password; ১৫ মিনিটের JWT session, rate limit, successful login audit, protected routes।
- Android: password prompt, memory-only session token, explicit sign-out।
- Web: authenticated contact reveal, own listing removal, account deletion control।
- Root ও bundled Render config-এ private `ADMIN_PHONE`; legacy Firebase ID `basha-4a10b` archive audit-এ নেই।

## বাহ্যিক সেবা/মালিকের credential ছাড়া live করা যাবে না
1. Firebase Phone Auth/Admin service account এবং real OTP test।
2. Render secrets-এ actual owner UID, E.164 phone, bcrypt password hash, JWT secret ও Firebase service account configure।
3. Render API + PostgreSQL production deployment এবং HTTPS URL।
4. Real Android/iPhone device-এ install, OTP, listings, privacy, notifications, deletion ও Super Admin login QA।
5. Secure identity-document private storage, consent, review, retention/deletion controls।
6. Real AdMob IDs, consent, Google approval ও live ad test।
7. Release signing key, signed AAB, Play Console review; iPhone Safari/PWA QA।

**সিদ্ধান্ত:** Source archive patch, 73/73 automated tests, web syntax check এবং Debug APK CI সফল। এটি production signed AAB, live service বা real-device QA নয়। কোনো পেমেন্ট করা হয়নি।
