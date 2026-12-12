# বাসা লাগবে — প্রাথমিক কাজের অডিট ১.৬.৬ (১২ ডিসেম্বর ২০২৬)

## এই ধাপে বাস্তবে করা পরিবর্তন
- Android versionCode `31`, versionName `1.6.6` করা হয়েছে।
- ওয়েব/PWA manifest-এর `name` ও `short_name`, browser title, iPhone home-screen title — সবখানে সঠিক নাম `বাসা লাগবে` রাখা হয়েছে; ইংরেজি UI বেছে নিলেও পণ্যের নাম বদলাবে না।
- Service Worker cache version `v2` করা হয়েছে এবং পুরোনো cache মুছে ফেলার ব্যবস্থা রাখা হয়েছে।
- Firebase runtime `config.js` আর Service Worker cache করবে না; প্রতিবার সার্ভার থেকে নতুন কনফিগ আনবে। ফলে ভবিষ্যতে Web App ID/API URL পরিবর্তন করলে পুরোনো cache-এ আটকে থাকার ঝুঁকি কমবে।
- নেটওয়ার্ক থাকলে navigation নতুন করে fetch হবে; offline হলে cached shell fallback থাকবে।
- PWA নাম ও Service Worker config-cache নিরাপত্তার জন্য ২টি regression test যোগ করা হয়েছে।

## পুনরায় চালানো যাচাই
- `cd server && npm run check`: **৬৬/৬৬ PASS**, ০ failure।
- Web/server JavaScript `node --check`: PASS।
- `python scripts/validate_project.py`: ৬ XML, ২ JSON, Android package/Firebase package/logo যাচাই PASS।
- Web HTML parse: PASS।
- Final ZIP integrity (`unzip -t`): PASS।

## চূড়ান্ত Global নিয়ম — সোর্সে প্রয়োগ করা
- বিজ্ঞাপন পোস্ট, খোঁজা, ভাড়া হলে বন্ধ, নিজে সরানো — ব্যবহারকারীর জন্য বিনামূল্যে।
- মালিকের পরিকল্পিত আয়ের উৎস AdMob; AdMob এখনো সংযুক্ত নয়।
- ISO country/currency code ও E.164 phone number foundation আছে। UI translation বর্তমানে বাংলা ও English-এ সীমিত।
- Public listing feed-এ ফোন নম্বর থাকে না; contact details authenticated route-এ।
- পরিচয় যাচাইয়ের জন্য দেশের স্বীকৃত সরকারি পরিচয়পত্রের প্রয়োজনীয় পাশ/পৃষ্ঠা; selfie video নয়। নিরাপদ identity pipeline না থাকায় NID/ID collection ও ad publishing fail-closed অবস্থায় বন্ধ।
- Super Admin owner UID server-side; Android biometric registration Android Keystore-এ bound। Production owner secrets ও recovery test এখনো বাকি।

## এখনো অসম্পূর্ণ — এই runtime থেকে গোপনে/অনুমান করে পূরণ করা নিরাপদ নয়
1. Firebase Console-এ Web App নিবন্ধন করে আসল Web App ID বসানো এবং Phone Auth/authorized domain চালু।
2. Render-এ PostgreSQL ও API deploy করে production HTTPS URL পাওয়া; Render secrets-এ Firebase Admin service account এবং owner secrets যোগ।
3. দেশভিত্তিক identity document গ্রহণের জন্য বৈধ provider, encrypted private object storage, consent, restricted review, audit, retention/deletion policy বাস্তবায়ন। এর আগে পরিচয়পত্র সংগ্রহ বা listing publish চালু করা যাবে না।
4. AdMob account-এ app ও ad units তৈরি, policy review, App ID/Ad Unit ID নিয়ে SDK integration ও test ads যাচাই।
5. মালিকের Super Admin Firebase UID, admin password/TOTP secrets নিরাপদে server-এ সেট; নতুন ফোনে recovery পরীক্ষা।
6. সম্পূর্ণ বহুভাষিক অনুবাদ; বর্তমানে বাংলা/English UI।
7. Android CI-তে debug APK/AAB build, বাস্তব Redmi/অন্যান্য ডিভাইসে QA, release keystore দিয়ে signed AAB ও Play Console policy review।

## এই অডিটের সীমা
এই পরিবেশে Gradle/Android SDK নেই; তাই APK/AAB compile করা হয়নি। Firebase/Render/AdMob live credentials বা identity provider account-এ প্রবেশাধিকার নেই; তাই live deployment, OTP, NID verification, ad serving বা revenue হয়েছে বলা হচ্ছে না। কোনো password, service-account key, owner UID বা signing key অনুমান করে তৈরি করা হয়নি।
