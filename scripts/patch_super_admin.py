from pathlib import Path
import json
import sys
root=Path(sys.argv[1])
new='''function requireSuperAdmin(req, res, next) {
  const ownerUid = String(process.env.SUPER_ADMIN_FIREBASE_UID || "").trim();
  const ownerPhone = String(process.env.ADMIN_PHONE || "").trim();
  if (!ownerUid || !ownerPhone || !process.env.JWT_SECRET) return res.status(503).json({ error: "Super Admin security is not configured on the server" });
  if (!req.user || req.user.firebase_uid !== ownerUid || req.user.phone_e164 !== ownerPhone) return res.status(403).json({ error: "Super Admin access denied" });
  try { verifySuperAdminToken(String(req.headers["x-super-admin-token"] || ""), ownerUid); return next(); }
  catch { return res.status(401).json({ error: "Super Admin password session required" }); }
}
app.get("/api/super-admin/access", userAuth, (q, s) => {
  const ownerUid = String(process.env.SUPER_ADMIN_FIREBASE_UID || "").trim();
  const ownerPhone = String(process.env.ADMIN_PHONE || "").trim();
  s.json({ isSuperAdmin: Boolean(ownerUid && ownerPhone) && q.user.firebase_uid === ownerUid && q.user.phone_e164 === ownerPhone });
});
app.post("/api/super-admin/login", userAuth, rateLimit({ windowMs: 900000, limit: 5, standardHeaders: true, legacyHeaders: false }), wrap(async (q, s) => {
  const input = z.object({ password: z.string().min(1).max(128) }).strict().safeParse(q.body || {});
  if (!input.success || Buffer.byteLength(input.data?.password || "", "utf8") > 72) return s.status(400).json({ error: "Invalid login input" });
  const ownerUid = String(process.env.SUPER_ADMIN_FIREBASE_UID || "").trim();
  const ownerPhone = String(process.env.ADMIN_PHONE || "").trim();
  const passwordMatches = await checkAdminPassword(input.data.password);
  if (!ownerUid || !ownerPhone || !process.env.JWT_SECRET || q.user.firebase_uid !== ownerUid || q.user.phone_e164 !== ownerPhone || !passwordMatches)
    return s.status(401).json({ error: "Invalid Super Admin credentials" });
  await pool.query("INSERT INTO audit_logs(actor_type,actor_id,action,details) VALUES('super_admin',$1,'login_success',$2)", [q.user.id, JSON.stringify({ method: "verified_phone_and_password", sessionMinutes: 15 })]);
  s.json({ token: signSuperAdminToken(ownerUid), expiresIn: "15m" });
}));
'''
for p in root.rglob("server/src/app.js"):
 s=p.read_text()
 if 'app.post("/api/super-admin/login"' not in s:
  a=s.index("function requireSuperAdmin(req, res, next) {")
  b=s.index('app.get("/api/super-admin/overview"',a)
  s=s[:a]+new+s[b:]
  s=s.replace('const { verifyFirebaseToken, checkAdminPassword, verifyTotp, signAdminToken, requireAdmin } = require("./security");','const { verifyFirebaseToken, checkAdminPassword, verifyTotp, signAdminToken, requireAdmin, signSuperAdminToken, verifySuperAdminToken } = require("./security");')
  p.write_text(s)
for p in root.rglob("server/src/security.js"):
 s=p.read_text()
 if "function signSuperAdminToken" not in s:
  s=s.replace("function requireAdmin(req, res, next) {",'''function signSuperAdminToken(uid) { return jwt.sign({sub:uid,role:"super_admin"},process.env.JWT_SECRET,{expiresIn:"15m",issuer:"basha-lagbe"}); }
function verifySuperAdminToken(token, uid) { const p=jwt.verify(token,process.env.JWT_SECRET,{issuer:"basha-lagbe"}); if(p.role!=="super_admin"||p.sub!==uid) throw new Error("Invalid Super Admin session"); return p; }
function requireAdmin(req, res, next) {''')
  s=s.replace("module.exports = { initFirebase, verifyFirebaseToken, checkAdminPassword, verifyTotp, signAdminToken, requireAdmin };","module.exports = { initFirebase, verifyFirebaseToken, checkAdminPassword, verifyTotp, signAdminToken, requireAdmin, signSuperAdminToken, verifySuperAdminToken };")
  p.write_text(s)
for p in root.rglob("MainActivity.kt"):
 s=p.read_text()
 if "private var superAdminSessionToken" not in s:
  s=s.replace('    private var identityStatus = "not_submitted"','    private var identityStatus = "not_submitted"\n    private var superAdminSessionToken: String? = null')
  s=s.replace('''                    conn.setRequestProperty("Authorization", "Bearer $token")
                }''','''                    conn.setRequestProperty("Authorization", "Bearer $token")
                }
                if (path.startsWith("/api/super-admin/")) superAdminSessionToken?.let { conn.setRequestProperty("X-Super-Admin-Token", it) }''',1)
  s=s.replace('button(bn("Super Admin ড্যাশবোর্ড", "Super Admin Dashboard")) { showSuperAdminDashboard() }','button(bn("Super Admin ড্যাশবোর্ড", "Super Admin Dashboard")) { promptSuperAdminPassword() }')
  fn='''    private fun promptSuperAdminPassword() {
        val field = EditText(this).apply { hint=bn("Super Admin পাসওয়ার্ড","Super Admin password"); inputType=android.text.InputType.TYPE_CLASS_TEXT or android.text.InputType.TYPE_TEXT_VARIATION_PASSWORD; setSingleLine(true) }
        val dialog=android.app.AlertDialog.Builder(this).setTitle(bn("Super Admin যাচাই","Super Admin verification")).setView(field).setNegativeButton(bn("বাতিল","Cancel"),null).setPositiveButton(bn("প্রবেশ","Continue"),null).create()
        dialog.setOnShowListener { dialog.getButton(android.app.AlertDialog.BUTTON_POSITIVE).setOnClickListener {
            val password=field.text.toString()
            if(password.isBlank()||password.length>128){field.error=bn("সঠিক পাসওয়ার্ড দিন","Enter a valid password");return@setOnClickListener}
            dialog.getButton(android.app.AlertDialog.BUTTON_POSITIVE).isEnabled=false
            runApi("/api/super-admin/login","POST",JSONObject().put("password",password)){code,data->
                dialog.dismiss()
                if(code==200&&data.optString("token").isNotBlank()){superAdminSessionToken=data.optString("token");showSuperAdminDashboard()}
                else toast(data.optString("error",bn("প্রবেশ অনুমোদিত হয়নি","Access denied")))
            }
        } }
        dialog.show()
    }

'''
  s=s.replace("    private fun showSuperAdminDashboard() {",fn+"    private fun showSuperAdminDashboard() {")
  dash_start=s.index("    private fun showSuperAdminDashboard() {")
  dash_end=s.index("    private fun showIdentity()",dash_start)
  block=s[dash_start:dash_end]
  block=block.replace('        button(bn("হোম", "Home")) { showHome() }','        button(bn("Super Admin লগআউট", "Super Admin sign out")) { superAdminSessionToken = null; showHome() }\\n        button(bn("হোম", "Home")) { showHome() }',1)
  s=s[:dash_start]+block+s[dash_end:]
  p.write_text(s)
for p in root.rglob("render.yaml"):
 s=p.read_text()
 if "- key: ADMIN_PHONE" not in s:
  s=s.replace("      - key: SUPER_ADMIN_FIREBASE_UID" + chr(10) + "        sync: false", "      - key: SUPER_ADMIN_FIREBASE_UID" + chr(10) + "        sync: false" + chr(10) + "      - key: ADMIN_PHONE" + chr(10) + "        sync: false")
  p.write_text(s)


for p in root.rglob("app.js"):
 if p.parent.name == "web":
  s=p.read_text()
  if "View contact number" in s and "Delete my account" in s: continue
  s=s.replace("Firebase Web App এখনো নিবন্ধন করা হয়নি। OTP চালু করতে Firebase Console-এ Web App যোগ করে web/config.js-এর appId বসাতে হবে।","Firebase Phone Auth বা অনুমোদিত ডোমেইন প্রস্তুত নয়। Firebase Console-এর Phone provider ও authorized domain যাচাই করুন।")
  s=s.replace("Firebase Web App is not registered yet. Add a Web App in Firebase Console and set its appId in web/config.js to enable OTP.","Firebase Phone Auth or this domain is not configured yet. Check the Phone provider and authorized domains in Firebase Console.")
  a=s.index("function renderListing(item){")
  b=s.index("async function loadAccount()",a)
  s=s[:a]+'''function renderListing(item) {
  const card=document.createElement("article"); card.className="listing-card";
  const title=document.createElement("h3"); title.textContent=item.title;
  const loc=document.createElement("p"); loc.textContent=[item.city,item.area].filter(Boolean).join(" • ");
  const price=document.createElement("p"); price.className="price"; price.textContent=`${formatRent(item.rentAmount,item.currency)} / ${t("মাস","month")}`;
  const kind=document.createElement("p"); const names={apartment:t("ফ্ল্যাট","Apartment"),room:t("রুম","Room"),house:t("বাড়ি","House"),roommate:t("রুমমেট","Roommate")}; kind.textContent=names[item.listingType]||item.listingType;
  const desc=document.createElement("p"); desc.textContent=item.description||"";
  const actions=document.createElement("div"); actions.className="card-actions";
  const contact=document.createElement("button"); contact.className="outline"; contact.type="button"; contact.textContent=t("যোগাযোগের নম্বর দেখুন","View contact number");
  contact.onclick=async()=>{if(!currentUser){openAuth();return;}try{const data=await apiCall(`/api/listings/${item.id}/contact`);const link=document.createElement("a");link.href=`tel:${data.contactPhoneE164}`;link.textContent=data.contactPhoneE164;actions.replaceChildren(link);}catch(e){alert(e.message);}};
  actions.append(contact); card.append(title,loc,price,kind,desc,actions); $("listingGrid").append(card);
}
''' + s[b:]
  a=s.index("async function loadAccount(){")
  b=s.index("\nasync function setupFirebase()",a)
  s=s[:a]+'''async function loadAccount() {
  const panel=$("accountPanel");
  if(!currentUser){panel.textContent=t("নিজের বিজ্ঞাপন দেখতে মোবাইল নম্বর দিয়ে লগইন করুন।","Sign in with your phone number to see your listings.");return;}
  try {
    const [me,mine]=await Promise.all([apiCall("/api/me"),apiCall("/api/me/listings")]);
    panel.replaceChildren();
    const intro=document.createElement("p");intro.textContent=`${currentUser.phoneNumber||""} • ${t("পরিচয় যাচাই","Identity status")}: ${me.user.identityStatus}`;panel.append(intro);
    for(const item of mine.listings||[]){
      const row=document.createElement("div");row.className="account-item";
      const label=document.createElement("span");label.textContent=`${item.title} — ${item.city} — ${formatRent(item.rentAmount,item.currency)} (${item.status})`;row.append(label);
      if(item.status==="active"){
        const done=document.createElement("button");done.className="outline";done.type="button";done.textContent=t("ভাড়া হয়েছে — বিনামূল্যে বন্ধ করুন","Rented — close for free");
        done.onclick=async()=>{if(!confirm(t("বিজ্ঞাপনটি ভাড়া হয়েছে নিশ্চিত করুন। কোনো টাকা লাগবে না।","Confirm the listing is rented. No fee will be charged.")))return;try{await apiCall(`/api/listings/${item.id}/mark-rented`,{method:"POST",body:{}});await loadAccount();await loadListings();}catch(e){alert(e.message);}};
        row.append(done);
      }
      if(item.status==="active"||item.status==="suspended"){
        const remove=document.createElement("button");remove.className="outline";remove.type="button";remove.textContent=t("বিজ্ঞাপন সরান","Remove listing");
        remove.onclick=async()=>{if(!confirm(t("এই বিজ্ঞাপনটি স্থায়ীভাবে সরাবেন? কোনো টাকা লাগবে না।","Remove this listing permanently? No fee will be charged.")))return;try{await apiCall(`/api/me/listings/${item.id}`,{method:"DELETE"});await loadAccount();await loadListings();}catch(e){alert(e.message);}};
        row.append(remove);
      }
      panel.append(row);
    }
    if(!mine.listings?.length)panel.append(document.createTextNode(t("আপনার কোনো বিজ্ঞাপন নেই।","You have no listings yet.")));
    const deleteAccount=document.createElement("button");deleteAccount.className="outline";deleteAccount.type="button";deleteAccount.textContent=t("আমার অ্যাকাউন্ট স্থায়ীভাবে মুছুন","Delete my account");
    deleteAccount.onclick=async()=>{if(!confirm(t("অ্যাকাউন্ট মুছলে আপনার বিজ্ঞাপন সরানো হবে এবং প্রবেশ বন্ধ হবে। কিছু আর্থিক রেকর্ড আইনগত কারণে রাখা হতে পারে। চালিয়ে যাবেন?","Deleting your account disables access and removes your listings. Some financial records may be retained where legally required. Continue?")))return;try{await apiCall("/api/me",{method:"DELETE"});if(auth)await import("https://www.gstatic.com/firebasejs/11.0.2/firebase-auth.js").then(m=>m.signOut(auth));currentUser=null;idToken=null;await loadAccount();await loadListings();alert(t("অ্যাকাউন্ট মুছে ফেলার অনুরোধ সম্পন্ন হয়েছে।","Account deletion completed."));}catch(e){alert(e.message);}};
    panel.append(deleteAccount);
  } catch(e) { panel.textContent=e.message; }
}
''' + s[b:]
  p.write_text(s)
for p in root.rglob("index.html"):
 if p.parent.name=="web":
  s=p.read_text()
  s=s.replace("Firebase Web App registration and an authorized domain are required to enable phone OTP.","Enable Firebase Phone Authentication and authorize this website's domain to use phone OTP.")
  s=s.replace("OTP সেবা চালু করতে Firebase Web App নিবন্ধন ও অনুমোদিত ডোমেইন সেট করতে হবে।","OTP চালু করতে Firebase Phone Authentication ও এই ওয়েবসাইটের অনুমোদিত ডোমেইন সেট করতে হবে।")
  p.write_text(s)

for p in root.rglob("OWNER_SUPER_ADMIN_STATUS_BN.txt"):
 p.write_text("""BASHA LAGBE — Super Admin নিরাপত্তা অবস্থা (২১ ডিসেম্বর ২০২৬)

- Super Admin account নির্ধারিত হয় server-side SUPER_ADMIN_FIREBASE_UID এবং ADMIN_PHONE দিয়ে।
- Android-এ Firebase verified phone login-এর পর Super Admin password dialog দেখায়।
- Backend bcrypt hash দিয়ে password যাচাই করে; password বা phone client body থেকে বিশ্বাস করে না।
- সফল login-এ ১৫ মিনিটের signed JWT session দেয়; dashboard/notifications route-এ session header বাধ্যতামূলক।
- প্রতি ১৫ মিনিটে সর্বোচ্চ ৫ login attempt; সফল login audit_logs-এ সংরক্ষিত হয়।
- Android session token শুধু app process memory-তে থাকে; explicit sign-out-এ মুছে যায়।
- Fingerprint, Face Unlock বা অন্য biometric gate নেই।

লাইভ করার আগে:
- Render secrets-এ প্রকৃত Firebase owner UID, E.164 ADMIN_PHONE, bcrypt ADMIN_PASSWORD_HASH, JWT_SECRET ও Firebase Admin service account নিরাপদে configure করতে হবে।
- Production API/DB deploy করে real Firebase OTP এবং Super Admin login বাস্তব ফোনে পরীক্ষা করতে হবে।
- CI Debug APK build production signed AAB বা real-device QA নয়।
""")


for p in root.rglob("server/test/source-guards.test.js"):
 s=p.read_text()
 if "const webSource =" not in s:
  pos=s.index("test(")
  s=s[:pos] + 'const webSource = fs.readFileSync(path.join(__dirname, "../../web/app.js"), "utf8");' + chr(10) + s[pos:]
 test_needle='test("Web UI exposes authenticated contact and account removal", () => {'
 if test_needle in s and 'const webSource = fs.readFileSync(path.join(__dirname, "../../web/app.js"), "utf8");' not in s[s.index(test_needle):s.index(test_needle)+250]:
  s=s.replace(test_needle, test_needle + chr(10) + '  const webSource = fs.readFileSync(path.join(__dirname, "../../web/app.js"), "utf8");')
 if "Web UI exposes authenticated contact and account removal" not in s:
  s+=chr(10)+'''test("Web UI exposes authenticated contact and account removal", () => {
  assert.match(webSource, /api\\/listings\\/\\$\\{item\\.id\\}\\/contact/);
  assert.match(webSource, /api\\/me\\/listings\\/\\$\\{item\\.id\\}/);
  assert.match(webSource, /apiCall\\("\\/api\\/me",\\{method:"DELETE"\\}\\)/);
  assert.match(webSource, /View contact number/);
  assert.match(webSource, /Delete my account/);
});
'''
 p.write_text(s)

# Apply only the CI-verified backend security versions to packaged server sources.
# The isolated compatibility test must pass before this archive is committed.
patched_packages = 0
for package_file in root.rglob("package.json"):
    server_dir = package_file.parent
    if server_dir.name != "server" or not (server_dir / "src" / "security.js").is_file():
        continue
    package = json.loads(package_file.read_text(encoding="utf-8"))
    dependencies = package.setdefault("dependencies", {})
    dependencies["zod"] = "^4.6.7"
    dependencies["firebase-admin"] = "^14.7.0"
    package_file.write_text(json.dumps(package, indent=2) + "\n", encoding="utf-8")
    patched_packages += 1
if patched_packages == 0:
    raise SystemExit("ERROR: could not locate canonical backend package.json to patch security dependencies")
print(f"Updated {patched_packages} packaged backend manifest(s): zod ^4.6.7, firebase-admin ^14.7.0.")
firebase_admin_v14_patched = 0
for security_file in root.rglob("server/src/security.js"):
    source = security_file.read_text(encoding="utf-8")
    original = source
    source = source.replace('const admin = require("firebase-admin");', 'const { initializeApp, getApps, cert } = require("firebase-admin/app");\\nconst { getAuth } = require("firebase-admin/auth");')
    source = source.replace('if (!admin.apps.length) admin.initializeApp({ credential: admin.credential.cert(serviceAccount) });', 'if (!getApps().length) initializeApp({ credential: cert(serviceAccount) });')
    source = source.replace('return admin.auth().verifyIdToken(token, true);', 'return getAuth().verifyIdToken(token, true);')
    if 'const { initializeApp, getApps, cert } = require("firebase-admin/app");' not in source:
        raise SystemExit("ERROR: Firebase Admin modular app import missing after patch: " + str(security_file))
    if 'const { getAuth } = require("firebase-admin/auth");' not in source:
        raise SystemExit("ERROR: Firebase Admin modular auth import missing after patch: " + str(security_file))
    if 'admin.apps' in source or 'admin.auth()' in source or 'admin.credential' in source:
        raise SystemExit("ERROR: legacy Firebase Admin namespace API remains: " + str(security_file))
    if source != original:
        security_file.write_text(source, encoding="utf-8")
        firebase_admin_v14_patched += 1
    elif 'initializeApp({ credential: cert(serviceAccount) })' in source:
        firebase_admin_v14_patched += 1
if firebase_admin_v14_patched == 0:
    raise SystemExit("ERROR: no backend security.js file was found for Firebase Admin v14 migration")
print("Applied Firebase Admin v14 modular API to " + str(firebase_admin_v14_patched) + " backend source file(s).")
print("Patched server and Android Super Admin sources in archive.")


# Synchronize the newer public-listing privacy sanitizer from the Android archive
# into the canonical server archive used by Render. Keep unrelated server files untouched.
android_server_candidates = list(root.glob("app*/BashaLagbeBuild/server"))
if not android_server_candidates:
    android_server_candidates = list(root.rglob("BashaLagbeBuild/server"))
canonical_server = root / "server" / "server"
if android_server_candidates and (canonical_server / "src" / "app.js").is_file():
    android_server = android_server_candidates[0]
    source_app = android_server / "src" / "app.js"
    source_policy = android_server / "src" / "listing-policy.js"
    source_policy_test = android_server / "test" / "listing-policy.test.js"
    if source_app.is_file() and source_policy.is_file() and source_policy_test.is_file():
        if "sanitizePublicListing" not in source_app.read_text(encoding="utf-8"):
            raise SystemExit("Android archive sanitizer source is missing; refusing partial sync.")
        import shutil
        for rel in ("src/app.js", "src/listing-policy.js", "test/listing-policy.test.js", "package.json"):
            candidate = android_server / rel
            if candidate.is_file():
                target = canonical_server / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(candidate, target)
        guard = canonical_server / "test" / "source-guards.test.js"
        if guard.is_file():
            guard_source = guard.read_text(encoding="utf-8")
            marker = 'test("public listing feed sanitizes every user-written public text field"'
            if marker not in guard_source:
                guard_source += '''

test("public listing feed sanitizes every user-written public text field", () => {
  assert.match(appSource, /r\\.rows\\.map\\(sanitizePublicListing\\)/);
  const policy = fs.readFileSync(path.join(__dirname, "../src/listing-policy.js"), "utf8");
  assert.match(policy, /title:\\s*redactContactNumbers\\(row\\.title\\)/);
  assert.match(policy, /description:\\s*redactContactNumbers\\(row\\.description\\)/);
  assert.match(policy, /city:\\s*redactContactNumbers\\(row\\.city\\)/);
  assert.match(policy, /area:\\s*redactContactNumbers\\(row\\.area\\)/);
});
'''
                guard.write_text(guard_source, encoding="utf-8")
        print("Synchronized public listing phone-number redaction into the canonical Render server archive.")
    else:
        raise SystemExit("Android archive sanitizer files are incomplete; refusing to alter the Render server archive.")
else:
    print("No Android server copy found for sanitizer sync; canonical server archive left unchanged.")


# Permanently remove legacy biometric permissions from Android source archives.
for manifest in root.rglob("AndroidManifest.xml"):
    source = manifest.read_text(encoding="utf-8")
    cleaned = "\n".join(
        line for line in source.splitlines()
        if "android.permission.USE_BIOMETRIC" not in line
        and "android.permission.USE_FINGERPRINT" not in line
    ) + "\n"
    if cleaned != source:
        manifest.write_text(cleaned, encoding="utf-8")
        print("Removed legacy biometric permissions from " + str(manifest.relative_to(root)))

# Set the Android module to the agreed API floor and align Java/Kotlin bytecode.
import re
for gradle_file in root.rglob("app/build.gradle.kts"):
    source = gradle_file.read_text(encoding="utf-8")
    updated, count = re.subn(r"(?m)(\bminSdk\s*=\s*)\d+\b", lambda m: m.group(1) + str(max(24, int(re.search(r"\d+", m.group(0)).group(0)))), source, count=1)
    if count == 0 and not re.search(r"\bminSdk\s*=\s*24\b", source):
        raise SystemExit("Could not safely set Android minSdk to 24 in " + str(gradle_file))
    if "sourceCompatibility = JavaVersion.VERSION_17" not in updated:
        marker = "    defaultConfig {"
        if marker not in updated:
            raise SystemExit("Could not locate Android defaultConfig block in " + str(gradle_file))
        block = '''    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }

'''
        updated = updated.replace(marker, block + marker, 1)
    elif 'jvmTarget = "17"' not in updated:
        marker = "    defaultConfig {"
        block = '''    kotlinOptions {
        jvmTarget = "17"
    }

'''
        updated = updated.replace(marker, block + marker, 1)
    if updated != source:
        gradle_file.write_text(updated, encoding="utf-8")
        print("Enforced minSdk 24 and Java/Kotlin JVM 17 in " + str(gradle_file.relative_to(root)))


# Use the already-deployed public API URL for normal/debug app builds as well.
for gradle_file in root.rglob("app/build.gradle.kts"):
    source = gradle_file.read_text(encoding="utf-8")
    placeholder = 'providers.gradleProperty("API_BASE_URL").orElse("https://YOUR-API.onrender.com")'
    configured = 'providers.gradleProperty("API_BASE_URL").orElse("https://bashalagbe-api-6az9.onrender.com")'
    if placeholder in source:
        gradle_file.write_text(source.replace(placeholder, configured, 1), encoding="utf-8")
        print("Configured the verified Render API URL as the Android default in " + str(gradle_file.relative_to(root)))


# Clear the in-memory Super Admin session whenever the Firebase account signs out.
for activity in root.rglob("MainActivity.kt"):
    source = activity.read_text(encoding="utf-8")
    old_sign_out = 'button(bn("লগআউট", "Sign out")) { auth.signOut(); showHome() }'
    new_sign_out = 'button(bn("লগআউট", "Sign out")) { superAdminSessionToken = null; auth.signOut(); showHome() }'
    if old_sign_out in source:
        activity.write_text(source.replace(old_sign_out, new_sign_out, 1), encoding="utf-8")
        print("Cleared the in-memory Super Admin session on sign-out.")


# Kotlin Gradle Plugin 2.3 requires the typed compilerOptions DSL; remove the
# deprecated kotlinOptions block and set the JVM target with JvmTarget.JVM_17.
for gradle_file in root.rglob("app/build.gradle.kts"):
    source = gradle_file.read_text(encoding="utf-8")
    source = re.sub(
        r'(?m)^[ \t]*kotlinOptions\s*\{\s*jvmTarget\s*=\s*"17"\s*\}\s*\n?',
        "",
        source
    )
    marker = "// Never allow a release artifact"
    if "jvmTarget = org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17" not in source:
        block = '''kotlin {
    compilerOptions {
        jvmTarget = org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17
    }
}

'''
        if marker not in source:
            raise SystemExit("Could not find the top-level release-guard marker for Kotlin compilerOptions.")
        source = source.replace(marker, block + marker, 1)
    gradle_file.write_text(source, encoding="utf-8")
    print("Configured Kotlin compilerOptions with JVM_17 in " + str(gradle_file.relative_to(root)))
