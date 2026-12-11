# BASHA LAGBE 1.6.10 — বিজ্ঞাপন ও গোপনীয়তা সোর্স অডিট

## ১.৬.৯ থেকে ১.৬.১০-এ যা পরিবর্তন হয়েছে
- ১.৬.৯ ZIP-এর বিদ্যমান Android, Web/PWA ও server source অপরিবর্তিত ভিত্তি হিসেবে নেওয়া হয়েছে; project নতুন করে বানানো হয়নি।
- Android Google Mobile Ads SDK-এর সঙ্গে Google UMP 4.0.0 যুক্ত হয়েছে। প্রতিবার launch-এ consent information update, প্রয়োজন হলে consent form, এবং `canRequestAds()` false হলে ad request বন্ধ।
- Privacy options requirement `REQUIRED` হলে Account screen-এ privacy options entry point আসে।
- Listing feed-এ ৫টি listing render হওয়ার পর সর্বোচ্চ একটি native ad request হয়; native card-এ “বিজ্ঞাপন / Ad” disclosure আছে। MediaView থাকায় Google native creative-এ video asset থাকলে সেটি দেখাতে পারে; image creative হলে image দেখায়।
- Feed reload ও screen exit-এ NativeAd resources destroy করা হয়। Ad load fail করলে listings ব্যবহার করা যায়।
- Debug native ad unit Google-এর official test unit। Release build-এ real App ID, banner unit ও native unit ID বাধ্যতামূলক।
- CI-তে AdMob secrets অনুপস্থিত/অবৈধ হলে signed release bundle skip হয়; debug build workflow আলাদা থাকে।

## স্বয়ংক্রিয়ভাবে পুনরায় চালানোর যাচাই
- Structural XML/JSON, package, Firebase package ও logo validation: PASS (৬ XML, ২ JSON)।
- Backend automated tests: PASS (৭১/৭১, ০ failure)।
- ZIP integrity: PASS (final archive তৈরির পর পুনরায় চালানো হবে)।
- Android APK/AAB compilation: এই কাজের runtime-এ Gradle/Android SDK নেই; তাই compile হয়েছে বলা যাবে না। GitHub Actions-এ Android build চালাতে হবে।

## এখনো করা হয়নি / বাহ্যিকভাবে প্রয়োজন
1. AdMob account approval ও প্রকৃত App ID/ad unit IDs; debug test ads কোনো আয় তৈরি করে না।
2. Dedicated rewarded/interstitial video ad এখনো চালু নয়। Rewarded ad-এর ক্ষেত্রে ব্যবহারকারীকে কী বাস্তব সুবিধা/পুরস্কার দেওয়া হবে তা নির্ধারণ না করে কৃত্রিম reward flow যোগ করা হয়নি। Native MediaView creative-এ video asset আসতে পারে, কিন্তু সেটি আলাদা rewarded video integration নয়।
3. Web/PWA-তে Android AdMob SDK চলে না। ওয়েব বিজ্ঞাপনের জন্য পৃথক publisher account, domain review, consent/CMP ও web ad integration দরকার; কোনো placeholder publisher code দিয়ে আয় চালু হয়েছে বলা যাবে না।
4. AdMob Privacy & Messaging-এ অঞ্চলভিত্তিক message configure ও বাস্তব device/region-এ consent UI পরীক্ষা।
5. Live ad serving, revenue, Firebase OTP, production API, server deployment, signed AAB এবং Play Console review এই runtime-এ যাচাই করা হয়নি।

## নীতিগত display rule
- Home: একটি adaptive banner slot।
- Listings: পাঁচটি listing-এর পরে সর্বোচ্চ একটি native slot; refresh-এ পুরোনো ad destroy।
- বিজ্ঞাপনকে listing বা organic content হিসেবে ছদ্মবেশ দেওয়া যাবে না; “Ad/বিজ্ঞাপন” label থাকবে।
- Ad load failure হলে মূল app/listing flow বন্ধ হবে না।
- অপ্রত্যাশিত launch interstitial বা প্রতি screen transition-এ বাধ্যতামূলক video ad দেখানো হয়নি।
