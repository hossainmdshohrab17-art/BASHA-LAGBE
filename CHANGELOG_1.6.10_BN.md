# বাসা লাগবে — সংস্করণ ১.৬.১০

- ১.৬.৯-এর সোর্সের ওপরই কাজ করা হয়েছে; নতুন করে আলাদা প্রজেক্ট তৈরি করা হয়নি।
- Android-এ Google UMP SDK 4.0.0 যোগ; প্রতিবার অ্যাপ চালুর সময় consent status refresh, প্রয়োজনীয় privacy form, এবং consent অনুমতি না থাকলে বিজ্ঞাপন request বন্ধ।
- UMP প্রয়োজন জানালে Account screen-এ privacy options entry point দেখানো হয়।
- Listing feed-এ ৫টি listing-এর পর সর্বোচ্চ ১টি native test ad; বিজ্ঞাপনটি স্পষ্টভাবে “বিজ্ঞাপন / Ad” হিসেবে চিহ্নিত।
- Native media slot-এ Google creative-এ video থাকলে MediaView সেটি দেখাতে পারে; creative-এ video না থাকলে image দেখায়। Feed refresh বা screen change-এ loaded NativeAd destroy করা হয়; ad load ব্যর্থ হলেও listing feed সচল থাকে।
- Native ad-এর জন্য Google official test unit ID; release build-এ প্রকৃত App ID, banner ID ও native ID ছাড়া release বন্ধ।
- CI-তে প্রকৃত AdMob ID secrets না থাকলে release AAB ধাপ skip; debug APK build চলবে।
- Android versionCode 35, versionName 1.6.10।
