# বাসা লাগবে — সর্বশেষ সোর্স অবস্থা ১.৬.৭

- Android versionCode 32 / versionName 1.6.7।
- App/PWA নাম সর্বত্র `বাসা লাগবে`; Android package `com.bashalagbe.app`।
- Global ISO country/currency ও E.164 phone support foundation; apartment/room/house/roommate listings।
- সব user listing action ফ্রি; user payment gateway/checkout নেই। AdMob এখনো সংযুক্ত নয়।
- Public feed-এ phone number নেই; rented/removed হলে listing contact field খালি, account phone অক্ষত।
- Secure identity upload না থাকায় ID collection ও ad publication বন্ধ।
- Backend tests ৬৭/৬৭ PASS; JavaScript syntax ও structural validation PASS।

## এখনো live/production নয়
Firebase Web App/Phone Auth, Render API/PostgreSQL, secure identity storage/review, AdMob, owner production secrets/recovery, full localization, signed APK/AAB, real-device QA ও Play Store release বাকি।
