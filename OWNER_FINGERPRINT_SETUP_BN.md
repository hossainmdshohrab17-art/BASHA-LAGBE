# Super Admin — মালিকের ফিঙ্গারপ্রিন্ট

1. সাধারণ ব্যবহারকারী ফোন OTP দিয়ে লগইন করবেন; তাঁদের ফিঙ্গারপ্রিন্ট লাগবে না।
2. সার্ভারের private `SUPER_ADMIN_UID` দিয়ে অনুমোদিত মালিক লগইন করলে তবেই Super Admin entry দেখা যাবে।
3. প্রথমবার `আমার ফিঙ্গারপ্রিন্ট নিবন্ধন করুন` চাপলে Android-এর শক্তিশালী biometric prompt খুলবে। নিজের আঙুলের ছাপ সফলভাবে যাচাই হলে Android Keystore-এ app-bound signing key তৈরি/ব্যবহার করে নিবন্ধন নিশ্চিত হবে।
4. পরেরবার Super Admin খুলতে একই biometric key দিয়ে authentication লাগবে।
5. অ্যাপ ফিঙ্গারপ্রিন্টের ছবি/টেমপ্লেট নেয় বা সার্ভারে পাঠায় না। Android OS-এর biometric subsystem শুধু সফল/ব্যর্থ ফল জানায়।
6. অন্য ব্যবহারকারীদের জন্য biometric enrollment বাধ্যতামূলক নয়।
7. নতুন ফোনে মালিকের Firebase account ও server-side Super Admin UID দিয়ে পুনরায় অনুমোদন পাওয়ার পর ওই ফোনে fingerprint register করতে হবে। ফোনের biometric enrollment বদলালে Android Keystore key invalid হতে পারে; সে ক্ষেত্রে পুনরায় নিবন্ধন করতে হবে।

**গুরুত্বপূর্ণ:** এটি source-code implementation। APK build, বাস্তব ফোনে biometric পরীক্ষা, production owner UID সেট করা এবং production backend deployment এখনো আলাদা release কাজ।
