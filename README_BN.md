# বাসা লাগবে — BASHA LAGBE

**প্রকল্প:** Android + web/API house-rental, mess-seat ও roommate listing service  
**Android package:** `com.bashalagbe.app`  
**Firebase:** `basha-lagbe-6c3ab`  
**Minimum Android SDK:** 24  
**বর্তমান UI ভাষা:** বাংলা ও English

## ব্যবহারকারীর জন্য নির্ধারিত নিয়ম
- বাসা/রুম/রুমমেট খোঁজা, বিজ্ঞাপন দেওয়া, ভাড়া হলে বিজ্ঞাপন বন্ধ করা এবং নিজের বিজ্ঞাপন মুছে ফেলা—সবই ফ্রি। কোনো posting fee, rented fee, service charge বা subscription নেই।
- পরিকল্পিত আয়ের উৎস Google AdMob। Debug build-এ Google-এর test/demo ad configuration ব্যবহৃত হয়; বাস্তব AdMob IDs, consent, Google approval এবং live testing ছাড়া বিজ্ঞাপন-আয় চালু বলা যাবে না।
- Public listing feed-এ ফোন নম্বর প্রকাশ করা যাবে না; contact access authenticated user ও active listing-এর নিয়মে সীমাবদ্ধ।
- পরিচয়পত্র private storage, consent, সীমিত admin review, audit, retention ও deletion ব্যবস্থা ছাড়া সংগ্রহ করা যাবে না। Production identity-verification provider ও country-by-country legal QA এখনো সম্পন্ন নয়।
- Super Admin access server-side owner identity/UID দিয়ে সীমাবদ্ধ। Android app-এ biometric permission রাখা হয়নি; release security review ও real-device test বাকি।

## ২১ ডিসেম্বর ২০২৬ — যাচাইকৃত CI ফল
GitHub Actions run `50853414811`, commit `7de137da13df9cc78d6d9c8def903b8156c397ea`:
- Source archive integrity checks: PASS.
- Backend automated tests: **71/71 PASS**, 0 failed.
- Firebase project ID, project number ও Android package validation: PASS.
- Android Minimum SDK 24 enforcement: PASS.
- Android Gradle debug build (`:app:assembleDebug`): PASS.
- APK file verification এবং GitHub Actions artifact upload: PASS.
- Artifact: `BASHA-LAGBE-Android-APK` (প্রায় 11.9 MB); এটি debug APK, signed Play Store release নয়।

## এখনো পেমেন্ট/বাহ্যিক অনুমোদন ছাড়া নিশ্চিত করা যায়নি
- Render-এ production API ও PostgreSQL live deployment এবং production HTTPS API URL।
- Firebase Phone Auth/OTP এবং production service-account configuration live test।
- বাস্তব AdMob App ID ও ad-unit IDs, consent flow verification, AdMob approval এবং revenue activation।
- Release signing keystore এবং signed Android App Bundle (AAB)।
- Play Console account fee/payment, Play Store review ও publication।

## আরও বাস্তব পরীক্ষার প্রয়োজন
- APK বাস্তব Android ফোনে install/run, login/OTP, listing create/edit/delete, image upload, privacy এবং network-failure QA।
- Production API/database security, backups, monitoring, rate limits এবং admin access review।
- দেশভিত্তিক আইন, পরিচয় যাচাই, ভাষা, currency ও time-zone QA।

**সঠিক অবস্থা:** Debug APK তৈরি ও CI artifact upload সফল; backend automated tests 71/71 পাস। কিন্তু production service, real AdMob monetization, signed AAB, real-device QA ও Play Store release এখনো সম্পন্ন নয়। তাই অ্যাপকে production-ready বা Play Store-ready বলা যাবে না।
