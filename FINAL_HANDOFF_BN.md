# বাসা লাগবে — ১.৬.৭ হ্যান্ডঅফ

## চূড়ান্ত ব্যবহারকারী নিয়ম
- বিজ্ঞাপন পোস্ট, খোঁজা, ভাড়া হলে বন্ধ ও নিজে সরানো সম্পূর্ণ ফ্রি; কোনো posting/removal/service/subscription fee নেই।
- মালিকের পরিকল্পিত আয়ের উৎস AdMob; SDK/App ID/ad units এখনো সংযুক্ত নয়।
- Public feed-এ ফোন নম্বর থাকে না; authenticated contact route শুধু active listing-এর জন্য। Listing rented/removed হলে listing contact number খালি হয়; account phone অক্ষত থাকে।
- Listing type apartment/room/house/roommate; roommate count ১–১০।
- পরিচয় যাচাই দেশের স্বীকৃত ID দিয়ে হবে; selfie video নয়। Secure encrypted upload, consent, review ও retention/deletion না থাকায় ID collection এবং ad publishing এখনো বন্ধ।

## সোর্সে রাখা ফিচার
Global country/currency/phone validation foundation, বাংলা/English UI, Android + web/PWA, launcher logo, blue/green palette, Firebase phone-auth foundation, PostgreSQL API, reports/moderation, notification records, account deletion, owner-only Super Admin UID + Android Keystore/biometric gate।

## যাচাই
Backend tests ৬৭/৬৭ PASS; JS syntax, XML/JSON structure, package/Firebase package/logo validation PASS।

## এখনো প্রয়োজন
Firebase Web App/authorized domain ও OTP test; Render API/PostgreSQL + production secrets; secure identity provider/storage/review; AdMob; owner UID/password/TOTP/recovery; full localization; APK/AAB CI build, signing, real-device QA এবং Play Store review।

**সৎ অবস্থা:** ১.৬.৭ যাচাইকৃত source package; এটি live service বা signed APK/AAB নয়।
