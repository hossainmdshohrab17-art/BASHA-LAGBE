# পরিচয় যাচাই — সংস্করণ ১.৫.০

নিয়ম: নিবন্ধিত মোবাইল OTP, NID কার্ডের সামনের ও পেছনের ছবি প্রয়োজন; ভিডিও সেলফি লাগবে না। কোনো পরিচয়-ফাইল জনসমক্ষে দেখানো যাবে না।

গোপনীয়তা ও নিরাপত্তা: এনক্রিপ্টেড private object storage, সীমিত admin review, স্পষ্ট সম্মতি, audit log, retention/deletion controls এবং অনুমোদিত যাচাই প্রক্রিয়া চালু না হওয়া পর্যন্ত অ্যাপ কোনো NID ছবি বা ভিডিও সেলফি সংগ্রহ করবে না।

বর্তমান বাস্তব অবস্থা: DB schema-তে NID front/back এবং selfie-video object key-এর জন্য field রাখা হয়েছে; কিন্তু upload endpoint, object-storage provider credentials, malware/content validation, consent workflow এবং admin review flow এখনো সম্পূর্ণ/লাইভ নয়। তাই পরিচয় যাচাই সম্পন্ন হয়েছে বলা যাবে না এবং এই সংস্করণ production identity verification-ready নয়।
