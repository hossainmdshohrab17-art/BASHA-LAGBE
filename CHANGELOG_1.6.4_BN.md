# বাসা লাগবে ১.৬.৪ — CI Release Configuration Fix

- GitHub Actions release build-এ যাচাইকৃত `API_BASE_URL` Gradle-এ `-PAPI_BASE_URL` হিসেবে পাঠানো হয়েছে। আগে environment variable যাচাই হলেও Gradle project property সেট না হওয়ায় Release build placeholder URL-এ আটকে যেতে পারত।
- নতুন source guard যোগ হয়েছে, যাতে ভবিষ্যতে এই CI regression ধরা পড়ে।
- Android listing search-এ ঐচ্ছিক ISO country filter যোগ হয়েছে; এখন দেশ + শহর + বিজ্ঞাপনের ধরন দিয়ে global feed filter করা যায়।
- Android versionCode 29 এবং versionName 1.6.4।

এই পরিবর্তন CI কনফিগারেশন সংশোধন করে; APK/AAB তৈরি বা production deployment সম্পন্ন হয়েছে—এমন দাবি নয়।
