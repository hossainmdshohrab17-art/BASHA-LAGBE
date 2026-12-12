# বাসা লাগবে — বর্তমান চূড়ান্ত নিয়ম (১.৬.৭)

- আন্তর্জাতিকভাবে ব্যবহারযোগ্য প্ল্যাটফর্ম; country code ISO 3166-1 alpha-2, currency ISO 4217 এবং phone E.164 format।
- বাসা, ফ্ল্যাট, রুম ও রুমমেটের বিজ্ঞাপন দেওয়া, খোঁজা, ভাড়া হলে বন্ধ করা এবং নিজে বিজ্ঞাপন সরানো—সব সম্পূর্ণ ফ্রি। কোনো posting fee, rented fee, service charge বা subscription নেই।
- মালিকের পরিকল্পিত আয়ের উৎস Google AdMob; এখনো সংযুক্ত হয়নি।
- Listing type: apartment, room, house, roommate। Roommate count ১–১০; gender preference any/male/female।
- Public listing feed-এ phone number প্রকাশ হয় না। Contact details authenticated user route-এ শুধু active listing-এর জন্য।
- বিজ্ঞাপন rented/removed হলে listing contact phone field খালি হবে; account-এর verified phone number অক্ষত থাকবে।
- পরিচয় যাচাইয়ে প্রতিটি দেশের স্বীকৃত সরকারি পরিচয়পত্র; selfie video লাগবে না। বাংলাদেশের ক্ষেত্রে NID-এর প্রয়োজনীয় front/back image হতে পারে। NID/ID public হবে না।
- Encrypted private upload, consent, restricted review, audit এবং retention/deletion controls না থাকায় ID সংগ্রহ ও ad publication fail-closed/বন্ধ।
- UI বর্তমানে বাংলা ও English; পূর্ণ বহু-ভাষা অনুবাদ বাকি।
- Super Admin কেবল server-side owner Firebase UID দ্বারা নির্ধারিত; Android strong biometric/Keystore gate source-এ আছে, production owner secrets ও recovery test বাকি।
