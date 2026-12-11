# BASHA LAGBE 1.6.9 — AdMob integration ও যাচাই প্রতিবেদন

## এই সংস্করণে সোর্সে যা আছে
- Android app module-এ Google Mobile Ads SDK dependency যোগ করা হয়েছে।
- Android manifest-এ Google Mobile Ads Application ID metadata এবং Internet permission আছে।
- Android app চালুর সময় Mobile Ads SDK initialize হয়।
- Home screen-এ anchored adaptive banner ad request করা হয়।
- Debug build-এ Google-এর official demo banner unit ব্যবহৃত হয়; এটি AdMob account-এর আয় তৈরি করে না।
- Release build-এ demo App ID/ad unit রেখে release packaging করতে Gradle guard বাধা দেয়; প্রকৃত publisher ID না থাকলে release build আটকে থাকবে।
- API URL এবং release signing key না থাকলেও release build আটকে থাকবে।

## এই পরিবেশে চালানো যাচাই
- `python3 scripts/validate_project.py` — PASS; 6 XML ও 2 JSON structural validation, package/Firebase package/logo checks।
- `node --test server/test/*.test.js` — PASS; 68টি test, 0 failure।
- ZIP archive integrity — PASS (`unzip -t`)।
- Android APK/AAB build — চালানো যায়নি; এই runtime-এ Gradle executable/Android SDK নেই।
- বাস্তব Android ফোনে বিজ্ঞাপন render, Firebase OTP, live API, AdMob approval বা আয় — যাচাই করা হয়নি।

## এখনও বাকি
1. Google Play Services/Google Mobile Ads SDK-সহ Android debug APK CI-তে build করে বাস্তব ফোনে পরীক্ষা।
2. AdMob account ও বাস্তব App ID/ad unit ID পাওয়ার পর production configuration।
3. Consent/privacy flow এবং অঞ্চলভিত্তিক বিজ্ঞাপন-ব্যবস্থা যাচাই।
4. Native feed/video/app-open ad format এবং বিজ্ঞাপন frequency/capping নীতি আলাদা করে বাস্তবায়ন ও পরীক্ষা।
5. Web/PWA-র জন্য আলাদা উপযুক্ত বিজ্ঞাপন প্ল্যাটফর্ম/অনুমোদন; Android AdMob SDK ওয়েবে আয় চালু করে না।
6. Production API URL, server deployment/secrets, release signing, Play Console review।

## গুরুত্বপূর্ণ সতর্কতা
টেস্ট বিজ্ঞাপন ক্লিক করা নিরাপদ হলেও তা publisher-এর আয় নয়। নিজের production বিজ্ঞাপনে ক্লিক করা যাবে না। Google-এর নির্দেশনা অনুযায়ী development-এ demo ad unit/test device ব্যবহার করতে হবে।
