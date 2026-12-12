# বাসা লাগবে — Firebase কনফিগারেশন সংশোধন অডিট (১২ ডিসেম্বর ২০২৬)

## মালিকের Firebase Console থেকে নিশ্চিত তথ্য
- Firebase Project ID: `basha-lagbe-6c3ab`
- Project number: `144436215125`
- Android package: `com.bashalagbe.app`
- Android App ID: `1:144436215125:android:fa0fdef3ebf0a5a690c3dc`
- Web App ID: `1:144436215125:web:2ec2c6b2c3b47bcf90c3dc`

## এই সংশোধনে করা হয়েছে
- `app/google-services.json`-এ মালিকের বর্তমান Android Firebase configuration বসানো।
- `web/config.js`-এ মালিকের পাঠানো সম্পূর্ণ Web Firebase configuration বসানো।
- `render.yaml` ও `server/.env.example`-এর Firebase project ID একই প্রজেক্টে আনা।
- পূর্বের ভুল Firebase project reference source/config থেকে সরানো।
- Android versionCode 33 / versionName 1.6.8।

## যাচাইয়ের সীমা
- Backend syntax ও automated tests: ৬৭/৬৭ PASS।
- Firebase configuration consistency এবং JSON/XML/HTML/JS structural checks এই সংস্করণে পুনরায় যাচাই করা হবে।
- Firebase Phone provider enablement, authorized domain, Render deployment/API URL, Firebase Admin service-account secret, signed APK/AAB এবং বাস্তব ফোন QA এখনো আলাদা কাজ।
- এই কনফিগারেশন বসানো মানেই OTP বা production login সফল হয়েছে—এমন দাবি নয়।
