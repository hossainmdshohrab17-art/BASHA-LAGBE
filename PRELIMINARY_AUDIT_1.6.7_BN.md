# বাসা লাগবে — প্রাথমিক কাজের অডিট ১.৬.৭ (১২ ডিসেম্বর ২০২৬)

> **ঐতিহাসিক অডিট — বর্তমান নীতির জন্য ব্যবহার করবেন না।** এই নথির Super Admin biometric/Keystore, TOTP, posting/rented fee এবং পুরোনো deployment বক্তব্য পরবর্তী সিদ্ধান্তে superseded। বর্তমান নিয়ম: Super Admin শুধু নির্ধারিত মোবাইল নম্বর + পাসওয়ার্ড; browse/post/rented close/self-removal সম্পূর্ণ ফ্রি; আয়ের পরিকল্পিত উৎস AdMob। বাস্তব source archive এখনো password-only নীতিতে সংশোধিত ও CI-তে যাচাইকৃত নয়। বিস্তারিত: CURRENT_RULES_BN.md, OWNER_SUPER_ADMIN_SETUP_BN.md এবং DEPLOYMENT_BLOCKERS_BN.md।

## এই সংস্করণে রাখা হয়েছে
- অ্যাপের সঠিক নাম `বাসা লাগবে`; Android package/applicationId `com.bashalagbe.app`।
- Android launcher logo এবং blue/green brand palette।
- Android + installable web/PWA source; বাংলা ও English UI।
- Global country/currency ভিত্তি: ISO 3166-1 alpha-2 country code, ISO 4217 currency code, E.164 phone validation।
- Listing type: apartment, room, house, roommate; roommate count ১–১০ এবং preference any/male/female।
- Landlord property listing; tenant/seeker roommate listing।
- ব্যবহারকারীর জন্য posting, search, rented close এবং self-removal সব ফ্রি; কোনো user fee, subscription বা payment gateway flow চালু নেই। মালিকের পরিকল্পিত monetization AdMob, যা এখনো সংযুক্ত নয়।
- Public listing feed-এ ফোন নম্বর নেই; contact details কেবল authenticated user route-এ active listing-এর জন্য।
- Listing rented/removed হলে listing contact number খালি করা হয়; account phone number অপরিবর্তিত থাকে।
- Rented close-এ user/admin notification record, audit trail। Self-removal, report, admin moderation, account deletion endpoint।
- Server-side Firebase token verification foundation, rate limits, validation, no-store API responses, PostgreSQL-backed records।
- Owner-only Super Admin UID check; Android strong biometric + Android Keystore ভিত্তিক owner gate।
- NID/দেশভিত্তিক সরকারি ID নীতির UI/guard আছে; selfie video নেই। Secure encrypted upload, consent, restricted review, retention/deletion pipeline না থাকায় ID collection এবং ad publication fail-closed।
- PWA branding, Service Worker cache refresh; Firebase runtime config cache হয় না।
- Admin dashboard, expense/report/listing moderation এবং recorded ledger summary; ledger data AdMob আয় নয়।

## ১.৬.৭-এ নতুন সংশোধন
- Rented, self-removed, admin-removed ও account-deleted listing-এর contact phone field খালি করা হয়।
- Account-এর verified phone number update/delete করা হয় না।
- Admin payment display-কে historic/recorded ledger হিসেবে স্পষ্ট করা হয়েছে; নতুন customer fee বা AdMob revenue হিসেবে নয়।

## যাচাইয়ের ফল
- `cd server && npm run check`: ৬৭/৬৭ PASS, ০ failure।
- সব web/server JavaScript syntax check: PASS।
- XML/JSON structural validation, Android package/Firebase package/logo check: PASS।
- HTML parse এবং final ZIP integrity: PASS (প্যাকেজ তৈরির পর)।

## এখনো অসম্পূর্ণ — বাস্তব সেবা/মালিকের configuration দরকার
1. Firebase Console-এ Web App নিবন্ধন, প্রকৃত Web App ID, Phone Auth এবং authorized domain।
2. Render-এ API ও PostgreSQL deploy; production HTTPS URL, Firebase Admin service account এবং server secrets।
3. বৈধ দেশভিত্তিক identity provider, encrypted private storage, consent, restricted admin review, audit, retention/deletion। এটি ছাড়া ID সংগ্রহ বা বিজ্ঞাপন প্রকাশ চালু করা যাবে না।
4. AdMob account, App ID/ad unit IDs, SDK integration এবং test/live ad validation।
5. মালিকের Super Admin Firebase UID, admin password hash/TOTP secrets, নতুন ফোনে recovery পরীক্ষা।
6. পূর্ণ বহু-ভাষা অনুবাদ; বর্তমানে বাংলা ও English UI।
7. Android CI থেকে APK/AAB build, বাস্তব Redmi/অন্যান্য ডিভাইসে QA, release keystore দিয়ে signed AAB এবং Play Console policy review।
8. Push/SMS delivery এখনো live নয়; notification database record তৈরি হয়।

## সততার সীমা
এই runtime-এ Android SDK/Gradle নেই; তাই APK/AAB compile হয়নি। Firebase/Render/AdMob live service deploy বা real OTP, identity verification, ad serving, revenue, owner recovery এবং Play Store approval পরীক্ষা হয়নি। কোনো secret বা owner credential অনুমান করে বসানো হয়নি।
