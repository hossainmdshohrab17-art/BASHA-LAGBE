# বাসা লাগবে — সংস্করণ ১.৬.৬

## এই ধাপে সম্পন্ন
- ওয়েব/PWA নাম, শর্ট নাম, ব্রাউজার টাইটেল ও iPhone হোম-স্ক্রিন নাম সর্বত্র `বাসা লাগবে` করা হয়েছে।
- Service Worker cache version বাড়ানো হয়েছে, পুরোনো cache পরিষ্কার হবে।
- Firebase `config.js` আর cache-এ রাখা হবে না; প্রতিবার নেটওয়ার্ক থেকে আসবে, যাতে পুরোনো Firebase Web App ID/API URL আটকে না থাকে।
- Navigation অনলাইনে নতুন করে fetch হবে এবং নেটওয়ার্ক না থাকলে cached shell fallback দেবে।
- Android versionCode 31 এবং versionName 1.6.6।
- নতুন regression test যোগ: PWA branding এবং Firebase runtime-config cache safety।

## এখনো বাহ্যিক কনফিগারেশন প্রয়োজন
- Firebase Web App ID, production API URL, Render/PostgreSQL secrets, secure identity provider/storage, AdMob App ID/ad units, owner UID/TOTP, release signing এবং বাস্তব ডিভাইস QA।
- এই পরিবর্তনগুলো লাইভ deployment বা APK build-এর প্রমাণ নয়।
