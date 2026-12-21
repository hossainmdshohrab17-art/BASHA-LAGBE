# BASHA LAGBE — পেমেন্টের আগে/পরে কাজের বাধা (২১ ডিসেম্বর ২০২৬)

## যাচাইকৃতভাবে সম্পন্ন
- Source-এ free user model: browse, post, rented close ও নিজের listing remove—সব ফ্রি।
- Firebase active configuration: `basha-lagbe-6c3ab`; Android package `com.bashalagbe.app`; project number `144436215125`।
- পুরোনো Firebase ID `basha-4a10b` active config/source search-এ পাওয়া যায়নি।
- Android Minimum SDK 24 validation PASS।
- Backend automated tests: 71/71 PASS।
- Android Debug APK compile, file verification ও artifact upload PASS।

## পেমেন্ট ছাড়া এখনো করণীয়
1. বাস্তব Android device install/run ও end-to-end QA।
2. Super Admin-এর নির্ধারিত mobile number + password authentication, password hash, rate limit, secure session, recovery ও audit flow সম্পূর্ণ implement এবং test।
3. Web/API-এর privacy, listing ownership, image upload, account deletion, offline/error handling ও security QA।
4. Identity verification-এর private storage/consent/review/retention/deletion ব্যবস্থা না হওয়া পর্যন্ত ID collection ও সংশ্লিষ্ট ad publication fail-closed থাকবে।
5. পূর্ণ multilingual translation ও country-specific legal/QA।
6. Play Store listing, privacy policy, support contact, Data Safety ও account deletion declaration-এর final review।

## Paid/external setup ছাড়া live করা সম্ভব নয় বা মালিকের credential প্রয়োজন
- Render production web/API ও PostgreSQL deployment: বর্তমান Render workspace-এ service তালিকা খালি।
- Production HTTPS API URL, Firebase Phone Auth/Admin configuration ও server-side owner secrets।
- Real AdMob App ID/ad-unit IDs, consent configuration, app approval ও live ad validation।
- Release keystore/signing configuration এবং signed AAB।
- Play Console registration/payment, app review ও publication।

## নিরাপত্তা ও খরচ
- ব্যবহারকারীর browse/post/remove-এর জন্য কোনো fee নয়; payment gateway প্রয়োজন নেই।
- Password, service-account JSON, signing key বা secret source control/chat-এ রাখা যাবে না।
- কোনো paid hosting, domain বা Play Console payment ব্যবহারকারীর স্পষ্ট অনুমতি ছাড়া করা যাবে না।
- CI green দেখানোর জন্য test disable/skip করা যাবে না।

**সিদ্ধান্ত:** Debug APK build ও 71টি backend automated test সফল। Production service, Super Admin password flow-এর পূর্ণ security QA, real-device QA, real AdMob এবং signed AAB এখনো সম্পন্ন নয়।
