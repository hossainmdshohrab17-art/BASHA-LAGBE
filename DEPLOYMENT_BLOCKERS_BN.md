# BASHA LAGBE — পেমেন্ট ছাড়া/বাহ্যিক নির্ভরতার কাজ (২১ ডিসেম্বর ২০২৬)

## যাচাইকৃতভাবে সম্পন্ন
- Browse, post, rented close ও নিজের listing remove—সব ফ্রি।
- Firebase project `basha-lagbe-6c3ab`, project number `144436215125`, package `com.bashalagbe.app`, Minimum SDK 24।
- Legacy Firebase ID `basha-4a10b` source archive audit-এ নেই।
- Super Admin verified owner UID + verified phone + bcrypt password server-side যাচাই; ১৫ মিনিটের session, rate limit, login audit, protected routes।
- Android Super Admin password prompt, memory-only session token ও sign-out।
- Web authenticated contact reveal, own listing removal, account deletion control।
- Source policy run `50864471528` PASS; archive commit `38761c9`।
- Android Build `50864471538`: 73/73 backend tests PASS; web syntax check PASS; Debug APK build, verify ও upload PASS।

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

**সিদ্ধান্ত:** 73/73 automated tests, web syntax check ও Debug APK CI সফল। Production/live, monetization ও Play Store release এখনো সম্পন্ন নয়।
