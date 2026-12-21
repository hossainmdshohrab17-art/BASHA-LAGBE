# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## নির্ধারিত নিয়ম
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- আয় পরিকল্পনা Google AdMob; real IDs ও Google approval ছাড়া আয় চালু নয়।
- Super Admin: verified mobile number + password only; biometric নয়।
- Firebase: `basha-lagbe-6c3ab`; Android package: `com.bashalagbe.app`; Minimum SDK: 24।

## সর্বশেষ সোর্স পরিবর্তন
- Source policy workflow run `50863645898`: PASS; archive commit `430a815`।
- Super Admin: owner UID + verified E.164 phone + bcrypt password; ১৫ মিনিট session, rate limit, successful login audit, protected routes।
- Android Super Admin password prompt, memory-only session header ও sign-out।
- Web: authenticated contact-number reveal; নিজের active/suspended listing remove; account deletion action।
- Firebase Phone Auth error message corrected; web UI আর appId registration ভুলভাবে pending বলে না।
- Root ও bundled Render config-এ private `ADMIN_PHONE`; legacy Firebase ID archive audit-এ নেই।

## সর্বশেষ পূর্ণ CI
- Android Build run `50862910284`: 72/72 backend tests PASS; Debug APK build, verify ও upload PASS।
- এই build web contact/account deletion source patch-এর আগের archive snapshot-এ; archive commit `430a815`-এর পর নতুন CI build যাচাই করতে হবে।

## বাহ্যিক সেবা/মালিকের credential ছাড়া live করা যাবে না
1. Firebase Phone Auth/Admin service account ও real OTP test।
2. Render secrets-এ actual owner UID, E.164 phone, bcrypt password hash, JWT secret ও Firebase service account configure।
3. Render API + PostgreSQL production deployment এবং HTTPS URL।
4. Real Android/iPhone device-এ install, OTP, listings, privacy, notifications, deletion ও Super Admin login QA।
5. Secure identity-document private storage, consent, review, retention/deletion controls।
6. Real AdMob IDs, consent, Google approval ও live ad test।
7. Release signing key, signed AAB, Play Console review; iPhone Safari/PWA QA।

**সিদ্ধান্ত:** Source features committed; prior 72/72 tests ও Debug APK CI successful। Latest web source archive commit-এর CI verification pending। Production signed AAB/live service/real-device QA এখনো হয়নি। কোনো পেমেন্ট করা হয়নি।
