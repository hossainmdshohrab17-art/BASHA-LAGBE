# BASHA LAGBE — Super Admin সেটআপ (Password-only)

## নির্ধারিত অ্যাপ আচরণ
- একই Android অ্যাপ সাধারণ গ্রাহক ও মালিক ব্যবহার করবেন।
- সাধারণ গ্রাহকের লগইন Firebase Phone Authentication (OTP) দিয়ে হবে।
- Super Admin প্রবেশে fingerprint, Face Unlock, BiometricPrompt বা Android Keystore biometric gate ব্যবহার করা হবে না।
- Super Admin-এর প্রবেশ হবে নির্ধারিত মোবাইল নম্বর ও পাসওয়ার্ড দিয়ে।
- শুধু সার্ভার-নির্ধারিত owner identity/Firebase UID-ই Super Admin API ব্যবহার করতে পারবে। অ্যাপের কোনো client-side flag, local preference বা UI state দিয়ে admin access দেওয়া যাবে না।
- Password কখনো GitHub source, Android APK, public config বা chat-এ রাখা যাবে না। Password hash/verification server-side নিরাপদভাবে পরিচালনা করতে হবে; brute-force rate limit, session expiry, audit log ও recovery policy প্রয়োজন।

## চালুর আগে বাধ্যতামূলক সার্ভার সেটআপ
1. মালিকের নির্দিষ্ট mobile number এবং owner identity নিরাপদে নির্ধারণ করতে হবে।
2. Hosting provider-এর private environment-এ owner UID/identity secret রাখতে হবে; Android app বা public repository-তে নয়।
3. Firebase Admin service account, JWT/session secret, database এবং HTTPS API নিরাপদভাবে configure করতে হবে।
4. Server-side password verification, password hashing, rate limiting, lockout policy, secure session handling এবং recovery flow পরীক্ষা করতে হবে।
5. অন্য কোনো সাধারণ account দিয়ে Super Admin API access করলে 403/unauthorized হতে হবে।
6. Admin password পরিবর্তন ও recovery-র audit record রাখতে হবে।

## বর্তমান অসম্পূর্ণতা
- Repository-এর server.zip ও Android source archive-এর ভেতরে পুরোনো biometric-সম্পর্কিত implementation/source-guard test থাকতে পারে।
- এগুলো সরিয়ে password-only authentication বাস্তবায়ন এবং test expectation পরিবর্তন না করা পর্যন্ত এই নীতি source-এ সম্পূর্ণ কার্যকর হয়েছে বলা যাবে না।
- Owner mobile number/UID, password secret, Firebase Admin credentials ও production hosting configuration এখনো নিরাপদ server environment-এ স্থাপন/যাচাই করা বাকি।
- Android compile, debug APK, signed AAB এবং real-device QA-এর প্রমাণ আলাদাভাবে প্রয়োজন।
