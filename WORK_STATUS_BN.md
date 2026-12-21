# BASHA LAGBE — কাজের অবস্থা (২১ ডিসেম্বর ২০২৬)

## নির্ধারিত পণ্যের নিয়ম
- Browse, post, rented close এবং নিজের listing remove—সব ফ্রি; user fee/subscription নেই।
- Monetization পরিকল্পনা Google AdMob; বাস্তব IDs ও Google approval ছাড়া revenue চালু নয়।
- Super Admin-এর নির্ধারিত পদ্ধতি mobile number + password; fingerprint/Face Unlock/biometric নয়। Server-side owner identity/UID authorization আবশ্যক।
- Firebase project: `basha-lagbe-6c3ab`; Android package: `com.bashalagbe.app`; Minimum SDK: 24।

## সর্বশেষ যাচাইকৃত CI
- Workflow run: `50853414811`; commit: `7de137da13df9cc78d6d9c8def903b8156c397ea`।
- Backend automated tests: **71/71 PASS**, 0 failed, 0 skipped।
- Firebase project ID/number/package checks: PASS; পুরোনো `basha-4a10b` active source/config search-এ পাওয়া যায়নি।
- Source archive ZIP integrity checks: PASS।
- Android Gradle `:app:assembleDebug`: **BUILD SUCCESSFUL**।
- APK verification ও GitHub Actions artifact upload: PASS; artifact `BASHA-LAGBE-Android-APK`, 11,877,126 bytes।
- এটি Debug APK; signed release AAB নয় এবং real-device QA নয়।

## পেমেন্ট ছাড়া এখনো বাকি
1. বাস্তব Android ফোনে APK install/run ও end-to-end পরীক্ষা; পুরোনো app-এর signing certificate না মিললে update সম্ভব নয়।
2. Super Admin-এর নির্ধারিত mobile number + password flow, password hashing, rate limit, secure session, recovery ও audit—source/test-এ পূর্ণ বাস্তবায়ন যাচাই।
3. Android ও web-এর privacy, data deletion, error handling, network/offline, image upload এবং listing ownership QA।
4. Identity document-এর নিরাপদ private storage, consent, review, retention/deletion provider ছাড়া ID collection/publication বন্ধ থাকবে।
5. পূর্ণ বহু-ভাষা অনুবাদ ও country-by-country legal/QA বাকি।

## পেমেন্ট/বাহ্যিক account-নির্ভর
- Render production API ও PostgreSQL live deployment; Render workspace-এ বর্তমানে কোনো service তালিকাভুক্ত পাওয়া যায়নি।
- Production HTTPS API URL, Firebase Phone Auth/Admin credentials ও owner secrets।
- Real AdMob App ID/ad unit IDs, consent configuration ও Google approval।
- Android release keystore/signing secrets এবং signed AAB।
- Play Console registration/payment, review ও publication।

**সঠিক সিদ্ধান্ত:** Backend automated tests ও Android Debug APK CI সফল। Production-ready, monetization-ready বা Play Store-ready নয়। CI test disable/skip করে সবুজ দেখানো হয়নি।
