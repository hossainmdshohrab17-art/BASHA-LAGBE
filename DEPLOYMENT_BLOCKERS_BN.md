# BASHA LAGBE — পেমেন্ট ছাড়া/বাহ্যিক নির্ভরতার কাজ (২১ ডিসেম্বর ২০২৬)

## যাচাইকৃতভাবে সম্পন্ন
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি।
- Firebase project `basha-lagbe-6c3ab`, project number `144436215125`, package `com.bashalagbe.app`, Minimum SDK 24।
- Legacy Firebase ID `basha-4a10b` source archive audit-এ নেই।
- Super Admin verified owner UID + verified phone + bcrypt password server-side যাচাই; ১৫ মিনিটের session, rate limit, login audit log, protected routes।
- Android Super Admin password prompt, memory-only session token ও sign-out।
- Source policy workflow `50862910377` PASS।
- Android Build `50862910284`: 72/72 backend tests PASS; Debug APK build, verify ও upload PASS।

## পেমেন্ট ছাড়াই এখনো করা সম্ভব
1. Android ও web-এর static security/privacy/error/offline/listing ownership review।
2. Play Store listing text, privacy policy, Data Safety ও account deletion declaration final review।
3. পূর্ণ localization inventory এবং untranslated strings audit।

## মালিকের credential/বাহ্যিক সেবা ছাড়া live করা যাবে না
- Firebase Phone Auth/Admin service account, owner UID, E.164 ADMIN_PHONE, bcrypt ADMIN_PASSWORD_HASH, JWT_SECRET।
- Render production API/PostgreSQL, HTTPS domain ও production secrets; কোনো paid resource তৈরি হয়নি।
- Identity document private storage, consent, restricted review, retention/deletion controls।
- Real AdMob App ID/ad units, consent, Google approval ও live ad test।
- Release signing keystore/secrets, signed AAB, Play Console review/payment।
- Real Android/iPhone device end-to-end QA।

## নিরাপত্তা ও খরচ
- User browse/post/remove-এর জন্য কোনো fee নয়; payment gateway প্রয়োজন নেই।
- Secret, password, service-account JSON বা signing key GitHub/chat-এ রাখা যাবে না।
- কোনো paid hosting/domain/Play Console payment user-এর স্পষ্ট অনুমতি ছাড়া নয়।
- CI সবুজ করার জন্য test disable/skip করা যাবে না।

**সিদ্ধান্ত:** Automated tests ও Debug APK CI সফল। Production/live, monetization ও Play Store release এখনো সম্পন্ন নয়।
