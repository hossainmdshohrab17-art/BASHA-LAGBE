# BASHA LAGBE — পেমেন্ট ছাড়া/বাহ্যিক নির্ভরতার কাজ (২১ ডিসেম্বর ২০২৬)

## যাচাইকৃত সোর্স ও CI
- Free model: browse, post, rented close, নিজের listing remove—সব ফ্রি।
- Firebase project `basha-lagbe-6c3ab`, project number `144436215125`, Android package `com.bashalagbe.app`; Minimum SDK 24।
- পুরোনো Firebase ID `basha-4a10b` source archive audit-এ পাওয়া যায়নি।
- Super Admin-এর verified Firebase owner UID + verified phone + bcrypt password server-side যাচাই; ১৫ মিনিটের session token এবং rate limit যোগ।
- Android Super Admin password prompt ও token header যোগ।
- Source archive patch workflow run `50862426243` PASS; Android build run `50862295012` PASS (backend checks + Debug APK build/verify/upload)। নতুন archive config sync-এর পর আরেকটি build প্রয়োজন।

## পেমেন্ট ছাড়াই এখনো করা সম্ভব
1. Source-level tests/CI-তে latest archive sync-এর পর পুনরায় build নিশ্চিত করা।
2. Android ও web static security/privacy/error/offline/listing ownership review।
3. Release documentation, Play Store listing text, privacy policy ও Data Safety draft review।
4. Multi-language text inventory এবং untranslated strings audit।

## মালিকের credentials/বাহ্যিক সেবা ছাড়া live করা যাবে না
- Firebase Phone Auth enabled + authorized domains; Firebase Admin service account; Super Admin UID, E.164 phone, bcrypt password hash।
- Render production API/PostgreSQL, HTTPS domain এবং production environment secrets। Render workspace-এ এখনো service নেই; কোনো paid resource তৈরি হয়নি।
- Identity document private storage, consent, limited admin review, retention/deletion provider; না থাকলে ID collection ও listing publication fail-closed।
- Real AdMob App ID/ad units, consent configuration, Google app approval ও live ad test।
- Release signing keystore/secrets এবং signed AAB; Play Console registration/payment/review।
- Real Android/iPhone device access দিয়ে end-to-end QA।

## নিরাপত্তা ও খরচ
- User browsing/post/removal-এর জন্য fee নয়; payment gateway প্রয়োজন নেই।
- কোনো secret, password, service-account JSON বা signing key GitHub/chat-এ রাখা যাবে না।
- কোনো paid hosting/domain/Play Console payment user-এর স্পষ্ট অনুমতি ছাড়া নয়।
- CI সবুজ করার জন্য test disable/skip করা যাবে না।

**সিদ্ধান্ত:** Source implementation এগিয়েছে এবং CI Debug APK তৈরি করেছে; live production, verified device QA, monetization ও Play Store release এখনো বাকি।
