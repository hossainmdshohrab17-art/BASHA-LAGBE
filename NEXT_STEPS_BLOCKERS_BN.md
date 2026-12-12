# লাইভ করার আগে বাকি আবশ্যিক কাজ — ১.৫.০

1. **Payment:** ব্যবহারকারীর কাছ থেকে কোনো ফি নেওয়া হবে না। পুরোনো payment checkout/webhook আর listing publication বা rented close-এর জন্য প্রয়োজন নেই। AdMob-ই মালিকের সম্ভাব্য আয়ের পথ; সেটি আলাদা করে সংযুক্ত ও যাচাই করতে হবে।
2. **NID verification:** NID front/back-এর private encrypted storage, consent, সীমিত admin review, retention/deletion ও audit log। নিরাপদ ব্যবস্থা চালু না হওয়া পর্যন্ত NID upload disabled থাকবে। শুধু NID front/back প্রয়োজন; ভিডিও সেলফি লাগবে না; secure upload চালু না হওয়া পর্যন্ত কোনোটিই সংগ্রহ হবে না।
3. **Backend:** PostgreSQL ও HTTPS API deploy; production secrets configure।
4. **Firebase:** Web app নিবন্ধন, Phone Authentication, authorized domains, Admin service account এবং বাস্তব OTP পরীক্ষা।
5. **Notifications/Ads:** FCM token ও push delivery; AdMob app/ad-unit IDs এবং consent।
6. **Super Admin:** মালিকের Firebase UID, admin credentials ও TOTP secret নিরাপদ server secrets-এ configure।
7. **Android/iPhone QA:** Android SDK/Gradle দিয়ে debug APK ও signed release AAB; iPhone-এ HTTPS PWA/Safari পরীক্ষা। OTP, NID, payment, listing, rented close, phone privacy, notifications ও account deletion পরীক্ষা।
8. **Play Store:** privacy/legal review, Data Safety, assets, signing ও Play Console review।

এসব ছাড়া অ্যাপকে production-live বা Play Store-ready বলা যাবে না।
