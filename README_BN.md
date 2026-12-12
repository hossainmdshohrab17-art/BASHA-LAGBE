# বাসা লাগবে — সংস্করণ 1.5.9

**পরিধি:** Global | **বর্তমান UI ভাষা:** বাংলা ও English (সম্পূর্ণ স্থানীয় ভাষা অনুবাদ এখনো বাকি) | **Android package:** `com.bashalagbe.app`

## বর্তমান নিয়ম
- বিজ্ঞাপন দেওয়া, বাসা/রুম/রুমমেট খোঁজা, ভাড়া হলে বিজ্ঞাপন বন্ধ করা এবং নিজের বিজ্ঞাপন মুছে ফেলা—সবই সম্পূর্ণ ফ্রি।
- ব্যবহারকারীর কাছ থেকে কোনো পোস্টিং ফি, ভাড়া-সম্পন্ন ফি, সার্ভিস ফি বা সাবস্ক্রিপশন নেওয়া হবে না।
- মালিকের সম্ভাব্য আয় শুধু অ্যাপের ভেতরের বিজ্ঞাপন; AdMob এখনো সংযুক্ত নয়, তাই বর্তমানে কোনো বিজ্ঞাপন-আয় হচ্ছে না।
- আন্তর্জাতিক E.164 ফোন নম্বর, ISO country code এবং ISO currency code গ্রহণের ভিত্তি যোগ করা হয়েছে। বাস্তব বিশ্বব্যাপী পরীক্ষা এখনো বাকি।
- পরিচয় যাচাইয়ের পরিকল্পনা: নিবন্ধিত ফোন নম্বর এবং NID কার্ডের সামনে ও পেছনের ছবি; সেলফি ভিডিও লাগবে না। NID কখনো পাবলিক নয়। নিরাপদ যাচাই ব্যবস্থা না হওয়া পর্যন্ত NID সংগ্রহ ও বিজ্ঞাপন প্রকাশ বন্ধ।

## 1.5.9-এ পরিবর্তন
- Global free model: ব্যবহারকারীর সব listing action-এ ফি শূন্য।
- Country/currency এবং E.164 phone validation-এর ভিত্তি যোগ।
- Browser locale অনুযায়ী বাংলা/English প্রাথমিক ভাষা নির্বাচন।
- Rented close ও self-removal free করা হয়েছে; account phone মুছে ফেলা হয় না।
- Backend automated tests: ৫৮/৫৮ পাস।

## এখনো অসম্পূর্ণ / বাধা
1. Production HTTPS API ও PostgreSQL deploy, Firebase Admin secrets এবং web Firebase app config/authorized domain।
2. নিরাপদ NID front/back upload, consent, restricted admin review, audit, retention ও deletion।
3. AdMob SDK, app ID, ad unit IDs ও earnings verification।
4. পূর্ণ স্থানীয় ভাষা অনুবাদ; বর্তমানে UI বাংলা/English-এ সীমিত।
5. Production Super Admin owner UID/secret, Android biometric verification এবং recovery পরীক্ষা।
6. Push/SMS notification delivery।
7. Android SDK/Gradle দিয়ে APK/AAB build ও real-device QA।
8. Release signing, privacy/legal review এবং Play Console submission।

এই ZIP হলো source package, installable APK নয়; production-ready বা Play Store-ready বলা যাচ্ছে না।


## 1.6.9 — AdMob integration (প্রাথমিক)
- Google Mobile Ads SDK `25.5.0` যোগ করা হয়েছে।
- Debug build-এ Google-এর অফিসিয়াল demo banner ad দেখানোর কোড যোগ হয়েছে।
- Release build-এ demo ID দিয়ে monetized release করা যাবে না; বাস্তব AdMob App ID ও Banner Ad Unit ID বাধ্যতামূলক।
- Release build-এর জন্য `-PADMOB_APP_ID=...` এবং `-PADMOB_BANNER_AD_UNIT_ID=...` দিতে হবে; আগের API URL ও signing শর্তও বহাল।
- এই পরিবর্তন SDK wiring-এর source-level integration; APK compile, বাস্তব ডিভাইসে ad rendering, AdMob approval বা আয় এখনো যাচাই করা হয়নি।
