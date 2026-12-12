# কাজের অবস্থা — ১.৬.৭

## সোর্সে প্রস্তুত
- Global free model: পোস্ট, খোঁজা, ভাড়া হলে বন্ধ ও নিজের বিজ্ঞাপন সরানো—সব ফ্রি।
- Country/currency ISO code ও E.164 phone validation।
- Apartment, room, house, roommate listing; roommate count ১–১০ ও gender preference।
- Public feed-এ phone number নেই; authenticated contact route শুধু active listing-এর জন্য।
- Rented/removed হলে listing contact phone খালি হয়; account phone অক্ষত থাকে।
- Rented close-এ user/admin notification record ও audit trail।
- Secure identity verification না থাকায় NID/ID collection এবং ad publication fail-closed। Selfie video নেই।
- Owner-only Super Admin UID check এবং Android Keystore/strong biometric gate source-এ আছে।
- PWA branding/cache handling এবং admin/report/moderation source আছে।

## সর্বশেষ যাচাই
- Backend tests: ৬৭/৬৭ PASS।
- JavaScript syntax, XML/JSON structure, package/Firebase package/logo checks: PASS।
- APK/AAB build এবং real-device QA: NOT RUN।

## বাস্তবভাবে এখনো বাকি
Firebase Web App/Phone Auth, Render API/PostgreSQL, identity provider/storage/review, AdMob, production owner secrets/recovery, full localization, CI APK/AAB build, release signing, real device QA ও Play Store review।

**অবস্থা:** ১.৬.৭ হলো যাচাইকৃত source package; এটি live service বা signed installable APK/AAB নয়।


## ১.৬.১০ (১২ ডিসেম্বর ২০২৬) বিজ্ঞাপন সোর্স আপডেট
- Android UMP 4.0.0 consent refresh ও ad request gate।
- Privacy options entry point; feed-এ ৫টি listing-এর পর সর্বোচ্চ ১টি native ad।
- Debug-এ Google test IDs; release-এ প্রকৃত AdMob App ID/banner/native unit IDs বাধ্যতামূলক।
- ৭১/৭১ backend tests ও structural validation PASS; Android APK/AAB compile এখনও হয়নি।
