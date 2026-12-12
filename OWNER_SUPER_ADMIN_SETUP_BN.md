# মালিকের Super Admin ও ফিঙ্গারপ্রিন্ট — সেটআপ নির্দেশনা

## অ্যাপের আচরণ
- একই Android অ্যাপ সাধারণ গ্রাহক ও মালিক—দুইভাবেই ব্যবহার করা হবে।
- গ্রাহকের লগইন Firebase Phone Authentication (OTP) দিয়ে।
- সার্ভারের `SUPER_ADMIN_FIREBASE_UID`-এর সঙ্গে মেলা একটিমাত্র Firebase UID-কে মালিক হিসেবে চেনা হবে। অ্যাপের কোনো বোতাম বা client-side preference দিয়ে Super Admin হওয়া যায় না।
- মালিকের হোম স্ক্রিনে Super Admin প্রবেশ বোতাম আসবে; প্রবেশের আগে Android `BIOMETRIC_STRONG` যাচাই চাওয়া হবে।
- নতুন ফোনে একই Firebase ফোন অ্যাকাউন্টে OTP দিয়ে প্রবেশ করে নতুন ফোনে বায়োমেট্রিক সেটআপ করতে হবে। সার্ভারের মালিকানা UID আগের মতো থাকবে।

## চালুর আগে বাধ্যতামূলক সার্ভার সেটআপ
1. মালিকের Firebase Authentication account তৈরি/যাচাই করে তার Firebase UID নিরাপদে সংগ্রহ করতে হবে।
2. Hosting provider-এর server environment-এ `SUPER_ADMIN_FIREBASE_UID` হিসেবে সেই UID বসাতে হবে। এই মান Android app, public config বা GitHub source-এ রাখা যাবে না।
3. `FIREBASE_SERVICE_ACCOUNT_JSON`, `JWT_SECRET`, database এবং HTTPS API deployment সঠিকভাবে সেট করতে হবে।
4. নতুন ফোনে অ্যাপ পরীক্ষা করতে হবে: মালিকের OTP login, `/api/super-admin/access`, fingerprint prompt এবং dashboard। অন্য Firebase account দিয়ে access 403 হতে হবে।

## বায়োমেট্রিকের গুরুত্বপূর্ণ সীমা
Android BiometricPrompt অ্যাপকে বলে যাচাই সফল হয়েছে; কোন আঙুলের ছাপ মিলেছে তা জানায় না। ফোনে যে সব শক্তিশালী বায়োমেট্রিক নিবন্ধিত, ডিভাইসভেদে সেগুলোর যেকোনোটি গ্রহণ হতে পারে। তাই ফোনের Settings-এ কেবল মালিকের আঙুল নিবন্ধন করে রাখতে হবে। সব Android ফোনে অ্যাপ বাধ্যতামূলকভাবে শুধু fingerprint বেছে নিতে পারে না; কিছু ফোনে অন্য শক্তিশালী biometric-ও দেখাতে পারে। Android API দিয়ে “শুধু এই নির্দিষ্ট আঙুল” শনাক্ত বা নিশ্চিত করা যায় না।

বর্তমান implementation-এ ফিঙ্গারপ্রিন্ট হলো অ্যাপের স্থানীয় UI gate; সার্ভার মালিককে Firebase UID দিয়ে চেনে। production-grade remote biometric proof-এর জন্য Android Keystore-এ biometric-bound signing key ও server challenge protocol আলাদা করে বাস্তবায়ন/পরীক্ষা করতে হবে।

## এখনো সম্পন্ন নয়
- মালিকের UID জানা/সার্ভারে বসানো হয়নি; এই কারণে কোনো বাস্তব অ্যাকাউন্ট এখনো Super Admin হিসেবে সক্রিয় নয়।
- Backend hosting ও database deployment, Firebase live OTP, Android signed APK/AAB, Play Console release এখনো করা হয়নি।
- Android SDK/Gradle build environment না থাকায় এই পরিবেশে Android compile নিশ্চিত করা যায়নি।
