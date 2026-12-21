from pathlib import Path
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
 if "Super Admin password login is bound" not in s:
  s+='''\ntest("Super Admin password login is bound to the verified owner phone and UID", () => {
  assert.match(appSource, /api\\/super-admin\\/login/);
  assert.match(appSource, /q\\.user\\.phone_e164 !== ownerPhone/);
  assert.match(appSource, /verifySuperAdminToken/);
  assert.match(androidSource, /promptSuperAdminPassword/);
  assert.match(androidSource, /X-Super-Admin-Token/);
  assert.match(appSource, /login_success/);
  assert.match(androidSource, /Super Admin sign out/);
});
'''
  p.write_text(s)
print("Patched server and Android Super Admin sources in archive.")
