# বাসা লাগবে 1.6.8 — পরিবর্তন

- Firebase Android ও Web configuration একই নিশ্চিত প্রজেক্ট `basha-lagbe-6c3ab`-এ একীভূত।
- Android package `com.bashalagbe.app` এবং Android App ID যাচাই করে `app/google-services.json` আপডেট।
- মালিকের পাঠানো Web App ID, API key, Auth domain, Storage bucket, Messaging Sender ID ও Measurement ID `web/config.js`-এ বসানো।
- Render Blueprint ও server environment example-এর Firebase project ID একই প্রজেক্টে সংশোধন।
- VersionCode 33 / VersionName 1.6.8।

## এখনও অসম্পূর্ণ
- Render production deploy/API URL, Firebase Admin service-account secret, Phone Authentication provider enablement ও authorized domain setup বাকি।
- Android release signing, APK/AAB build এবং বাস্তব ফোনে QA এই পরিবর্তনে সম্পন্ন হয়েছে বলে দাবি করা হচ্ছে না।
