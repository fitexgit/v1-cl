# OXNET Gateway - صفحات پنل
# نسخه 1.0.0 — تم روشن یکدست

THEME_CSS = r"""
:root{
  /* رنگ پایه */
  --bg:#f6f7f9;
  --surface:#ffffff;
  --surface-2:#f2f4f7;
  --surface-3:#e9edf3;
  --line:#e2e6ec;
  --line-strong:#d3d9e2;
  /* متن */
  --ink:#141922;
  --ink-2:#5b6472;
  --ink-3:#8b95a4;
  /* رنگ اصلی */
  --brand:#2f62f2;
  --brand-ink:#ffffff;
  --brand-hover:#2450d6;
  --brand-soft:#eaf0ff;
  --brand-line:#c9d8ff;
  /* وضعیت */
  --ok:#0f8a5f; --ok-soft:#e8f6f0; --ok-line:#bde5d4;
  --warn:#b56a12; --warn-soft:#fdf3e6; --warn-line:#f0dbba;
  --err:#c93f37; --err-soft:#fdeeed; --err-line:#f4cfcc;
  /* فرم */
  --r-sm:8px; --r:10px; --r-lg:14px; --r-xl:18px;
  --shadow:0 1px 2px rgba(16,24,40,.04), 0 1px 3px rgba(16,24,40,.04);
  --shadow-lg:0 10px 30px rgba(16,24,40,.10);
  --mono:"SFMono-Regular","Menlo","Consolas",monospace;
  --font:"Segoe UI",Tahoma,system-ui,-apple-system,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{min-height:100%}
body{background:var(--bg);color:var(--ink);font-family:var(--font);font-size:14px;line-height:1.7;
  -webkit-font-smoothing:antialiased}
a{color:var(--brand);text-decoration:none}
a:hover{text-decoration:underline}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-thumb{background:#d7dce4;border-radius:8px;border:2px solid transparent;background-clip:content-box}
::-webkit-scrollbar-track{background:transparent}
::selection{background:var(--brand-soft)}
"""


# اجزای مشترک میان ورود، داشبورد و صفحهٔ عمومی
BASE_CSS = r"""
/* ---------- تیترها ---------- */
h1,h2,h3,h4{font-weight:650;letter-spacing:-.2px;line-height:1.5}
.mono{font-family:var(--mono);font-size:12.5px;direction:ltr;unicode-bidi:embed}
.ltr{direction:ltr;text-align:left}
.muted{color:var(--ink-2)}
.hint{font-size:11.5px;color:var(--ink-3);line-height:1.8}

/* ---------- نشان برند ---------- */
.mark{width:38px;height:38px;border-radius:11px;background:var(--brand);color:var(--brand-ink);
  display:grid;place-items:center;font-weight:700;font-size:13px;letter-spacing:.6px;flex:0 0 38px}

/* ---------- کارت ---------- */
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-lg);
  padding:20px;box-shadow:var(--shadow)}
.card-title{font-size:14.5px;font-weight:650}
.card-sub{font-size:12.5px;color:var(--ink-2);margin-top:4px;margin-bottom:18px}

/* ---------- دکمه ---------- */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:38px;padding:0 15px;
  border:1px solid var(--line-strong);border-radius:var(--r);background:var(--surface);color:var(--ink);
  font:550 13px/1 var(--font);cursor:pointer;white-space:nowrap;
  transition:background .15s,border-color .15s,color .15s,box-shadow .15s}
.btn:hover{background:var(--surface-2);text-decoration:none}
.btn:active{transform:translateY(.5px)}
.btn:disabled{opacity:.55;cursor:default}
.btn-sm{height:32px;padding:0 11px;font-size:12.5px;border-radius:var(--r-sm)}
.btn-primary,.btn-accent{background:var(--brand);border-color:var(--brand);color:var(--brand-ink)}
.btn-primary:hover,.btn-accent:hover{background:var(--brand-hover);border-color:var(--brand-hover)}
.btn-danger{background:var(--surface);border-color:var(--err-line);color:var(--err)}
.btn-danger:hover{background:var(--err-soft)}
.btn-ghost{background:transparent;border-color:transparent;color:var(--ink-2)}
.btn-ghost:hover{background:var(--surface-2);color:var(--ink)}
.btn-block{width:100%}

/* ---------- فرم ---------- */
.field{display:flex;flex-direction:column;gap:7px;margin-bottom:16px;flex:1;min-width:0}
.field>label{font-size:12.5px;color:var(--ink-2);font-weight:550}
.row{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-start}
.row>.field{min-width:150px}
input,select,textarea{height:40px;width:100%;border:1px solid var(--line-strong);border-radius:var(--r);
  background:var(--surface);padding:0 12px;color:var(--ink);font:400 13.5px/1.6 var(--font);outline:none;
  transition:border-color .15s,box-shadow .15s}
select{cursor:pointer;appearance:none;padding-left:30px;
  background-image:linear-gradient(45deg,transparent 50%,var(--ink-3) 50%),linear-gradient(135deg,var(--ink-3) 50%,transparent 50%);
  background-position:12px 18px,17px 18px;background-size:5px 5px,5px 5px;background-repeat:no-repeat}
input::placeholder{color:var(--ink-3)}
input:hover,select:hover{border-color:#c4ccd8}
input:focus,select:focus{border-color:var(--brand);box-shadow:0 0 0 3px var(--brand-soft)}
input.ltr{font-family:var(--mono);font-size:12.5px}

/* تیک و گزینه‌ها */
.opts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:18px}
.opt{border:1px solid var(--line-strong);border-radius:var(--r);background:var(--surface);
  padding:11px 13px;cursor:pointer;transition:border-color .15s,background .15s,box-shadow .15s}
.opt:hover{border-color:#c4ccd8;background:var(--surface-2)}
.opt.sel{border-color:var(--brand);background:var(--brand-soft);box-shadow:0 0 0 3px var(--brand-soft)}
.opt-t{font-size:13px;font-weight:600}
.opt-d{font-size:11.5px;color:var(--ink-2);margin-top:2px;line-height:1.7}
.checks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-bottom:6px}
.check{display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--ink);cursor:pointer;
  border:1px solid var(--line);border-radius:var(--r-sm);background:var(--surface-2);padding:8px 10px}
.check:hover{background:var(--surface-3)}
.check input{width:15px;height:15px;flex:0 0 15px;accent-color:var(--brand);cursor:pointer;padding:0;height:15px}

/* ---------- برچسب ---------- */
.tag{display:inline-flex;align-items:center;gap:6px;font-size:11.5px;font-weight:550;padding:3px 9px;
  border-radius:20px;border:1px solid var(--line-strong);background:var(--surface-2);color:var(--ink-2);white-space:nowrap}
.tag .dot{width:6px;height:6px;border-radius:50%;background:currentColor;display:block;flex:0 0 6px}
.tag-ok{color:var(--ok);background:var(--ok-soft);border-color:var(--ok-line)}
.tag-warn{color:var(--warn);background:var(--warn-soft);border-color:var(--warn-line)}
.tag-err{color:var(--err);background:var(--err-soft);border-color:var(--err-line)}
.tag-off{color:var(--ink-2);background:var(--surface-2)}
.tag-neutral{color:var(--brand);background:var(--brand-soft);border-color:var(--brand-line)}
.pill-row{display:flex;flex-wrap:wrap;gap:6px}

/* ---------- جدول ---------- */
.table-wrap{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-lg);
  overflow:auto;box-shadow:var(--shadow);min-width:0}
table{width:100%;border-collapse:collapse}
th,td{text-align:right;padding:12px 14px;font-size:13px;vertical-align:middle;
  border-bottom:1px solid var(--line);white-space:nowrap}
th{background:var(--surface-2);color:var(--ink-2);font-size:12px;font-weight:600;position:sticky;top:0}
tbody tr:last-child td{border-bottom:none}
tbody tr:hover{background:var(--surface-2)}
td .name{font-size:13.5px;font-weight:600}
td .meta,.meta{font-size:11.5px;color:var(--ink-3);margin-top:2px}
.actions{display:flex;gap:6px;flex-wrap:wrap}

/* نوار مصرف */
.usage{min-width:150px}
.usage-b{height:5px;border-radius:4px;background:var(--surface-3);overflow:hidden;margin-top:7px}
.usage-b i{display:block;height:100%;background:var(--ok);border-radius:4px}
.usage-b i.hi{background:var(--warn)}
.usage-b i.full{background:var(--err)}

/* ---------- خالی ---------- */
.empty{border:1px dashed var(--line-strong);border-radius:var(--r-lg);background:var(--surface);
  padding:34px 22px;text-align:center;color:var(--ink-2);font-size:13px}
.empty h4{font-size:14px;color:var(--ink);margin-bottom:6px}

/* ---------- لینک خروجی ---------- */
.link-title{font-size:12.5px;color:var(--ink-2);font-weight:550;margin:14px 0 6px}
.link-title:first-child{margin-top:0}
.link-out{background:var(--surface-2);border:1px solid var(--line);border-radius:var(--r);
  padding:10px 12px;font-family:var(--mono);font-size:11.5px;color:var(--ink-2);
  direction:ltr;text-align:left;word-break:break-all;max-height:96px;overflow:auto;flex:1;min-width:0}
.link-row{display:flex;gap:8px;align-items:stretch}
.link-row .btn{align-self:stretch;height:auto}

/* ---------- مدال ---------- */
.modal{position:fixed;inset:0;background:rgba(20,25,34,.42);backdrop-filter:blur(2px);
  display:none;align-items:center;justify-content:center;padding:24px;z-index:60}
.modal.open{display:flex}
.modal-box{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-xl);
  width:100%;max-width:480px;max-height:88vh;overflow:auto;padding:22px;box-shadow:var(--shadow-lg)}
.modal-box.wide{max-width:660px}
.modal-head{margin-bottom:18px}
.modal-title{font-size:16px;font-weight:650}
.modal-desc{font-size:12.5px;color:var(--ink-2);margin-top:4px}
.modal-foot{display:flex;gap:8px;justify-content:flex-start;margin-top:18px;
  padding-top:16px;border-top:1px solid var(--line)}

/* ---------- اعلان ---------- */
.toast{position:fixed;bottom:22px;left:22px;background:var(--ink);color:#fff;font-size:13px;
  padding:11px 16px;border-radius:var(--r);box-shadow:var(--shadow-lg);opacity:0;
  transform:translateY(8px);pointer-events:none;transition:opacity .18s,transform .18s;z-index:80}
.toast.show{opacity:1;transform:translateY(0)}
.toast.err{background:var(--err)}

@media (max-width:620px){
  .opts{grid-template-columns:1fr}
  .checks{grid-template-columns:1fr}
}
"""


LOGIN_HTML = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ورود به پنل · OXNET Gateway</title>
<style>
__THEME__
__BASE__
body{min-height:100vh;display:grid;place-items:center;padding:28px 20px;
  background:
    radial-gradient(900px 420px at 50% -12%, var(--brand-soft) 0%, rgba(255,255,255,0) 70%),
    var(--bg)}
.login{width:100%;max-width:392px}
.login-head{display:flex;align-items:center;gap:11px;justify-content:center;margin-bottom:22px}
.login-head .t{font-size:15.5px;font-weight:650}
.login-head .s{font-size:12px;color:var(--ink-3);margin-top:1px}
.login .card{padding:26px 24px}
.login h1{font-size:18.5px}
.login .card-sub{margin-bottom:22px}
.msg{min-height:20px;font-size:12.5px;color:var(--err);margin-bottom:6px}
.login-foot{margin-top:16px;text-align:center;font-size:12px;color:var(--ink-3)}
.login-foot a{color:var(--ink-2)}
</style>
</head>
<body>
  <main class="login">
    <div class="login-head">
      <div class="mark">OX</div>
      <div>
        <div class="t">OXNET Gateway</div>
        <div class="s">نسخه ۱.۰.۰</div>
      </div>
    </div>
    <div class="card">
      <h1>ورود به پنل مدیریت</h1>
      <div class="card-sub">رمز عبور مدیر را وارد کنید.</div>
      <div class="msg" id="msg"></div>
      <div class="field">
        <label for="password">رمز عبور</label>
        <input id="password" type="password" placeholder="رمز عبور" autocomplete="current-password" autofocus>
      </div>
      <button class="btn btn-primary btn-block" id="btn" onclick="login()">ورود</button>
    </div>
    <div class="login-foot">دسترسی ویژهٔ مدیر سرویس</div>
  </main>
<script>
const $ = (i)=>document.getElementById(i);
async function login(){
  const btn=$('btn'), pw=$('password').value;
  if(!pw){ $('msg').textContent='رمز عبور را وارد کنید'; return; }
  btn.disabled=true; btn.textContent='در حال ورود...'; $('msg').textContent='';
  try{
    const r = await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},
      body: JSON.stringify({password: pw})});
    const d = await r.json().catch(()=>({}));
    if(r.ok){ location.href='/dashboard'; return; }
    $('msg').textContent = d.detail || 'رمز عبور نادرست است';
  }catch(e){ $('msg').textContent='خطا در ارتباط با سرور'; }
  btn.disabled=false; btn.textContent='ورود';
}
$('password').addEventListener('keydown', e=>{ if(e.key==='Enter') login(); });
</script>
</body>
</html>""".replace(
    "__THEME__", THEME_CSS
).replace(
    "__BASE__", BASE_CSS
)


DASH_STYLE = r"""
/* ---------- چیدمان کلی ---------- */
.app{display:grid;grid-template-columns:250px minmax(0,1fr);min-height:100vh}
.side{background:var(--surface);border-left:1px solid var(--line);padding:20px 14px;
  display:flex;flex-direction:column;gap:20px;position:sticky;top:0;height:100vh;overflow:auto}
.brand{display:flex;align-items:center;gap:11px;padding:2px 6px}
.brand-box{width:38px;height:38px;flex:0 0 38px;border-radius:11px;background:var(--brand);color:var(--brand-ink);
  display:grid;place-items:center;font-weight:700;font-size:13px;letter-spacing:.6px}
.brand-name{font-size:14.5px;font-weight:650}
.brand-sub{font-size:11.5px;color:var(--ink-3);margin-top:1px}
.nav{display:flex;flex-direction:column;gap:3px}
.nav-label{font-size:11px;color:var(--ink-3);font-weight:600;padding:12px 8px 4px}
.nav-item{display:flex;align-items:center;justify-content:space-between;gap:8px;
  padding:9px 11px;border-radius:var(--r);font-size:13.5px;color:var(--ink-2);cursor:pointer;
  border:1px solid transparent;transition:background .15s,color .15s,border-color .15s}
.nav-item:hover{background:var(--surface-2);color:var(--ink)}
.nav-item.active{background:var(--brand-soft);border-color:var(--brand-line);color:var(--brand);font-weight:600}
.nav-item .count{font-size:11.5px;color:var(--ink-3);background:var(--surface-2);
  border:1px solid var(--line);border-radius:20px;padding:1px 8px;min-width:26px;text-align:center}
.nav-item.active .count{color:var(--brand);background:var(--surface);border-color:var(--brand-line)}
.side-foot{margin-top:auto;padding:12px 8px 4px;border-top:1px solid var(--line);
  font-size:11.5px;color:var(--ink-3);line-height:1.9}
.side-foot .mono{font-size:11.5px}

.main{min-width:0;padding:24px 28px 64px;width:100%;max-width:1280px}
.topbar{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;
  margin-bottom:22px;flex-wrap:wrap}
.page-title{font-size:21px;font-weight:700;letter-spacing:-.3px}
.page-desc{font-size:12.5px;color:var(--ink-3);margin-top:3px}
.topbar-actions{display:flex;gap:8px;flex-wrap:wrap}
.view{display:none}
.view.active{display:block}

/* ---------- متریک ---------- */
.metrics{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-bottom:20px}
.metric{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-lg);
  padding:15px 16px;box-shadow:var(--shadow);min-width:0}
.metric-k{font-size:11.5px;color:var(--ink-3);font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.metric-v{font-size:23px;font-weight:700;margin-top:6px;letter-spacing:-.6px;line-height:1.2}
.metric-u{font-size:11.5px;color:var(--ink-3);font-weight:600;margin-right:4px}
@media (max-width:1180px){.metrics{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:720px){.metrics{grid-template-columns:repeat(2,minmax(0,1fr))}}

/* ---------- شبکهٔ دوستونی ---------- */
.grid-2{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:14px;align-items:start}
@media (max-width:1020px){.grid-2{grid-template-columns:minmax(0,1fr)}}

/* ---------- نمودار ---------- */
.chart{display:flex;align-items:flex-end;gap:5px;height:168px;padding-top:8px;min-width:0}
.bar{flex:1;min-width:5px;background:var(--brand-soft);border:1px solid var(--brand-line);
  border-radius:5px 5px 3px 3px;transition:background .15s}
.bar:hover{background:var(--brand-line)}
.chart-x{display:flex;gap:5px;margin-top:8px;border-top:1px solid var(--line);padding-top:7px}
.chart-x span{flex:1;text-align:center;font-size:10.5px;color:var(--ink-3);font-family:var(--mono);
  overflow:hidden;white-space:nowrap}

/* ---------- رویدادها ---------- */
.logs{display:flex;flex-direction:column;max-height:420px;overflow:auto}
.log{display:flex;align-items:flex-start;gap:9px;padding:9px 0;border-bottom:1px solid var(--line);font-size:12.5px}
.log:last-child{border-bottom:none}
.log time{font-family:var(--mono);font-size:11px;color:var(--ink-3);flex:0 0 42px;padding-top:3px}
.log .lv{width:7px;height:7px;border-radius:50%;background:var(--ink-3);flex:0 0 7px;margin-top:7px}
.log .lv.ok{background:var(--ok)}
.log .lv.err{background:var(--err)}
.log .lv.info{background:var(--brand)}

/* ---------- واکنشگرا ---------- */
@media (max-width:900px){
  .app{grid-template-columns:minmax(0,1fr)}
  .side{position:static;height:auto;flex-direction:column;border-left:none;border-bottom:1px solid var(--line)}
  .nav{flex-direction:row;flex-wrap:wrap;gap:6px}
  .nav-label{display:none}
  .nav-item{border:1px solid var(--line);background:var(--surface-2)}
  .side-foot{display:none}
  .main{padding:20px 16px 56px}
}
"""

DASH_BODY = r"""
<div class="app">
  <aside class="side">
    <div class="brand">
      <div class="brand-box">OX</div>
      <div>
        <div class="brand-name">OXNET Gateway</div>
        <div class="brand-sub">نسخه ۱.۰.۰</div>
      </div>
    </div>
    <nav class="nav">
      <div class="nav-label">مدیریت</div>
      <div class="nav-item active" data-view="overview">نمای کلی</div>
      <div class="nav-item" data-view="configs">کانفیگ‌ها <span class="count" id="nav-configs">0</span></div>
      <div class="nav-item" data-view="telegram">پروکسی تلگرام <span class="count" id="nav-tg">0</span></div>
      <div class="nav-item" data-view="subs">گروه‌های اشتراک <span class="count" id="nav-subs">0</span></div>
      <div class="nav-label">پایش</div>
      <div class="nav-item" data-view="connections">اتصالات لحظه‌ای <span class="count" id="nav-conns">0</span></div>
      <div class="nav-item" data-view="activity">رویدادها</div>
      <div class="nav-label">تنطیمات</div>
      <div class="nav-item" data-view="settings">تنظیمات پنل</div>
    </nav>
    <div class="side-foot">
      <div>میزبان: <span class="mono" id="host-name">—</span></div>
      <div style="margin-top:6px">زمان فعالیت: <span class="mono" id="foot-uptime">—</span></div>
    </div>
  </aside>

  <main class="main">
    <!-- نمای کلی -->
    <section class="view active" id="view-overview">
      <div class="topbar">
        <div>
          <h1 class="page-title">نمای کلی</h1>
          <p class="page-desc">وضعیت لحظه‌ای سرویس و مصرف ترافیک</p>
        </div>
        <div class="topbar-actions">
          <button class="btn btn-sm" onclick="refreshAll()">به‌روزرسانی</button>
          <button class="btn btn-sm btn-primary" onclick="openCreate()">کانفیگ جدید</button>
        </div>
      </div>
      <div class="metrics">
        <div class="metric"><div class="metric-k">اتصالات فعال</div><div class="metric-v" id="m-conns">0</div></div>
        <div class="metric"><div class="metric-k">ترافیک کل</div><div class="metric-v" id="m-traffic">0<span class="metric-u">مگابایت</span></div></div>
        <div class="metric"><div class="metric-k">کانفیگ فعال</div><div class="metric-v" id="m-links">0</div></div>
        <div class="metric"><div class="metric-k">درخواست‌ها</div><div class="metric-v" id="m-req">0</div></div>
        <div class="metric"><div class="metric-k">خطاها</div><div class="metric-v" id="m-err">0</div></div>
      </div>
      <div class="grid-2">
        <div class="card">
          <div class="card-title">ترافیک ساعتی</div>
          <div class="card-sub">مجموع مصرف در ۲۴ ساعت اخیر (به وقت تهران)</div>
          <div class="chart" id="chart"></div>
          <div class="chart-x" id="chart-x"></div>
        </div>
        <div class="card">
          <div class="card-title">آخرین رویدادها</div>
          <div class="card-sub">۱۲ رویداد اخیر سرویس</div>
          <div class="logs" id="logs-mini"></div>
        </div>
      </div>
    </section>

    <!-- کانفیگ‌ها -->
    <section class="view" id="view-configs">
      <div class="topbar">
        <div>
          <h1 class="page-title">کانفیگ‌ها</h1>
          <p class="page-desc">ساخت و مدیریت کانفیگ، مسیر دلخواه و حالت مولتی‌پروتکل</p>
        </div>
        <div class="topbar-actions">
          <button class="btn btn-sm" onclick="copyText(location.origin+'/sub-all','لینک ساب کل کپی شد')">ساب همهٔ کانفیگ‌ها</button>
          <button class="btn btn-sm btn-primary" onclick="openCreate()">کانفیگ جدید</button>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th>نام</th><th>پروتکل</th><th>مسیر</th><th>مصرف</th><th>انقضا</th><th>وضعیت</th><th></th>
          </tr></thead>
          <tbody id="tb-configs"></tbody>
        </table>
        <div class="empty" id="empty-configs" style="display:none">
          <h4>هنوز کانفیگی ساخته نشده</h4>
          <p>برای شروع، اولین کانفیگ را بسازید.</p>
        </div>
      </div>
    </section>

    <!-- پروکسی تلگرام -->
    <section class="view" id="view-telegram">
      <div class="topbar">
        <div>
          <h1 class="page-title">پروکسی تلگرام</h1>
          <p class="page-desc">ساخت یک‌مرحله‌ای پروکسی MTProto همراه با لینک آمادهٔ اشتراک</p>
        </div>
        <div class="topbar-actions">
          <button class="btn btn-sm btn-accent" onclick="quickTelegram()" id="btn-tg-quick">ساخت سریع پروکسی</button>
          <button class="btn btn-sm" onclick="openCreate('mtproto')">ساخت با تنطیمات دلخواه</button>
        </div>
      </div>
      <div class="card" style="margin-bottom:16px">
        <div class="card-title">راهنمای سریع</div>
        <div class="card-sub">۱) دکمهٔ «ساخت سریع پروکسی» را بزنید. ۲) چند لحظه برای آماده‌سازی درگاه عمومی صبر کنید. ۳) لینک tg:// را کپی یا مستقیم باز کنید.</div>
        <div id="tg-latest"></div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>نام</th><th>درگاه</th><th>مصرف</th><th>وضعیت</th><th></th></tr></thead>
          <tbody id="tb-telegram"></tbody>
        </table>
        <div class="empty" id="empty-telegram" style="display:none">
          <h4>پروکسی تلگرامی وجود ندارد</h4>
          <p>با یک کلیک اولین پروکسی را بسازید.</p>
        </div>
      </div>
    </section>

    <!-- گروه‌های اشتراک -->
    <section class="view" id="view-subs">
      <div class="topbar">
        <div>
          <h1 class="page-title">گروه‌های اشتراک</h1>
          <p class="page-desc">چند کانفیگ در یک لینک اشتراک و یک صفحهٔ عمومی</p>
        </div>
        <div class="topbar-actions">
          <button class="btn btn-sm btn-primary" onclick="openSubCreate()">گروه جدید</button>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>نام گروه</th><th>کانفیگ‌ها</th><th>مصرف</th><th>رمز</th><th></th></tr></thead>
          <tbody id="tb-subs"></tbody>
        </table>
        <div class="empty" id="empty-subs" style="display:none">
          <h4>گروهی ساخته نشده</h4>
          <p>با ساخت گروه، چند کانفیگ را در یک لینک جمع کنید.</p>
        </div>
      </div>
    </section>

    <!-- اتصالات -->
    <section class="view" id="view-connections">
      <div class="topbar">
        <div>
          <h1 class="page-title">اتصالات لحظه‌ای</h1>
          <p class="page-desc">فهرست آی‌پی‌های متصل و حجم مصرفی هر کدام</p>
        </div>
        <div class="topbar-actions"><button class="btn btn-sm" onclick="loadConnections()">به‌روزرسانی</button></div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>آدرس آی‌پی</th><th>کانفیگ</th><th>پروتکل</th><th>نشست‌ها</th><th>حجم</th></tr></thead>
          <tbody id="tb-conns"></tbody>
        </table>
        <div class="empty" id="empty-conns" style="display:none">
          <h4>اتصال فعالی وجود ندارد</h4>
          <p>به محض اتصال کاربران، اینجا نمایش داده می‌شود.</p>
        </div>
      </div>
    </section>

    <!-- رویدادها -->
    <section class="view" id="view-activity">
      <div class="topbar">
        <div>
          <h1 class="page-title">رویدادها</h1>
          <p class="page-desc">تاریخچهٔ عملکرد سرویس و تغییرات پنل</p>
        </div>
        <div class="topbar-actions"><button class="btn btn-sm" onclick="loadActivity()">به‌روزرسانی</button></div>
      </div>
      <div class="card"><div class="logs" id="logs-full" style="max-height:none"></div></div>
    </section>

    <!-- تنطیمات -->
    <section class="view" id="view-settings">
      <div class="topbar">
        <div>
          <h1 class="page-title">تنظیمات پنل</h1>
          <p class="page-desc">رمز عبور، اطلاعات سرویس و خروج از حساب</p>
        </div>
      </div>
      <div class="grid-2">
        <div class="card">
          <div class="card-title">تغییر رمز عبور</div>
          <div class="card-sub">پس از تغییر رمز، سایر نشست‌ها بسته می‌شوند</div>
          <div class="field">
            <label for="pw-cur">رمز فعلی</label>
            <input id="pw-cur" type="password" placeholder="رمز فعلی">
          </div>
          <div class="field">
            <label for="pw-new">رمز جدید</label>
            <input id="pw-new" type="password" placeholder="حداقل ۴ کاراکتر">
          </div>
          <button class="btn btn-primary" onclick="changePassword()">ذخیرهٔ رمز جدید</button>
        </div>
        <div class="card">
          <div class="card-title">اطلاعات سرویس</div>
          <div class="card-sub">مشخصات فعلی نمونهٔ در حال اجرا</div>
          <table style="border:1px solid var(--line); border-radius:var(--radius)">
            <tbody>
              <tr><td>نسخه</td><td class="mono">1.0.0</td></tr>
              <tr><td>میزبان</td><td class="mono" id="set-host">—</td></tr>
              <tr><td>زمان فعالیت</td><td class="mono" id="set-uptime">—</td></tr>
              <tr><td>کانال رسمی</td><td><a href="https://t.me/oxnet_ir" target="_blank" rel="noopener">@oxnet_ir</a></td></tr>
            </tbody>
          </table>
          <button class="btn btn-danger" style="margin-top:16px" onclick="logout()">خروج از پنل</button>
        </div>
      </div>
    </section>
  </main>
</div>

<!-- مودال ساخت کانفیگ -->
<div class="modal" id="modal-create">
  <div class="modal-box wide">
    <div class="modal-head">
      <div>
        <div class="modal-title">کانفیگ جدید</div>
        <div class="modal-desc">پروتکل، مسیر دلخواه و محدودیت‌ها را مشخص کنید</div>
      </div>
      <button class="btn btn-sm btn-ghost" onclick="closeModal('modal-create')">بستن</button>
    </div>

    <div class="field">
      <label>پروتکل</label>
      <div class="opts" id="proto-opts"></div>
    </div>

    <div class="field" id="multi-box" style="display:none">
      <label>پروتکل‌های داخل ساب مولتی</label>
      <div class="checks" id="multi-checks"></div>
      <span class="hint">همهٔ پروتکل‌های انتخابی در یک لینک اشتراک تحویل داده می‌شوند. پروکسی تلگرام در این حالت قرار نمی‌گیرد.</span>
    </div>

    <div class="row">
      <div class="field">
        <label for="c-label">نام کانفیگ</label>
        <input id="c-label" type="text" placeholder="مانند: کاربر ۱">
      </div>
      <div class="field" id="path-field">
        <label for="c-path">مسیر دلخواه</label>
        <input id="c-path" type="text" class="ltr" placeholder="PlanAsli">
        <span class="hint">مسیر نهایی: <span class="mono" id="path-preview">/ws/PlanAsli</span> — خالی بگذارید تا خودکار ساخته شود.</span>
      </div>
    </div>

    <div class="row">
      <div class="field">
        <label for="c-limit">محدودیت حجم</label>
        <input id="c-limit" type="number" min="0" step="0.1" placeholder="0 = نامحدود">
      </div>
      <div class="field">
        <label for="c-unit">واحد</label>
        <select id="c-unit"><option value="GB">گیگابایت</option><option value="MB">مگابایت</option></select>
      </div>
      <div class="field">
        <label for="c-days">انقضا (روز)</label>
        <input id="c-days" type="number" min="0" placeholder="0 = بی‌انقضا">
      </div>
    </div>

    <div id="mt-box" style="display:none">
      <div class="row">
        <div class="field">
          <label for="c-mt-domain">دامنهٔ Fake-TLS</label>
          <input id="c-mt-domain" type="text" class="ltr" placeholder="www.cloudflare.com">
          <span class="hint">خالی بگذارید تا مقدار پیش‌فرض استفاده شود.</span>
        </div>
        <div class="field">
          <label for="c-mt-port">پورت دلخواه</label>
          <input id="c-mt-port" type="number" min="0" max="65535" placeholder="خودکار">
          <span class="hint">برای درگاه عمومی خودکار، خالی بگذارید.</span>
        </div>
      </div>
    </div>

    <div class="field">
      <label for="c-note">یادداشت</label>
      <input id="c-note" type="text" placeholder="اختیاری">
    </div>

    <div class="modal-foot">
      <button class="btn" onclick="closeModal('modal-create')">لغو</button>
      <button class="btn btn-primary" id="btn-create" onclick="submitCreate()">ساخت کانفیگ</button>
    </div>
  </div>
</div>

<!-- مودال لینک‌ها -->
<div class="modal" id="modal-links">
  <div class="modal-box wide">
    <div class="modal-head">
      <div>
        <div class="modal-title" id="links-title">لینک‌های کانفیگ</div>
        <div class="modal-desc" id="links-desc"></div>
      </div>
      <button class="btn btn-sm btn-ghost" onclick="closeModal('modal-links')">بستن</button>
    </div>
    <div id="links-body"></div>
  </div>
</div>

<!-- مودال ویرایش -->
<div class="modal" id="modal-edit">
  <div class="modal-box">
    <div class="modal-head">
      <div>
        <div class="modal-title">ویرایش کانفیگ</div>
        <div class="modal-desc" id="edit-desc"></div>
      </div>
      <button class="btn btn-sm btn-ghost" onclick="closeModal('modal-edit')">بستن</button>
    </div>
    <div class="field">
      <label for="e-label">نام کانفیگ</label>
      <input id="e-label" type="text">
    </div>
    <div class="field">
      <label for="e-path">مسیر دلخواه</label>
      <input id="e-path" type="text" class="ltr" placeholder="PlanAsli">
      <span class="hint">خالی کردن این فیلد، مسیر را به شناسهٔ پیش‌فرض بازمی‌گرداند.</span>
    </div>
    <div class="row">
      <div class="field">
        <label for="e-limit">محدودیت حجم</label>
        <input id="e-limit" type="number" min="0" step="0.1" placeholder="0 = نامحدود">
      </div>
      <div class="field">
        <label for="e-unit">واحد</label>
        <select id="e-unit"><option value="GB">گیگابایت</option><option value="MB">مگابایت</option></select>
      </div>
      <div class="field">
        <label for="e-days">انقضا (روز)</label>
        <input id="e-days" type="number" min="0" placeholder="بدون تغییر">
      </div>
    </div>
    <div class="field">
      <label for="e-note">یادداشت</label>
      <input id="e-note" type="text">
    </div>
    <div class="modal-foot">
      <button class="btn btn-danger" onclick="resetUsage()">ریست مصرف</button>
      <button class="btn" onclick="closeModal('modal-edit')">لغو</button>
      <button class="btn btn-primary" onclick="submitEdit()">ذخیره</button>
    </div>
  </div>
</div>

<!-- مودال گروه -->
<div class="modal" id="modal-sub">
  <div class="modal-box">
    <div class="modal-head">
      <div>
        <div class="modal-title">گروه اشتراک جدید</div>
        <div class="modal-desc">پس از ساخت، کانفیگ‌ها را به گروه اضافه کنید</div>
      </div>
      <button class="btn btn-sm btn-ghost" onclick="closeModal('modal-sub')">بستن</button>
    </div>
    <div class="field">
      <label for="s-name">نام گروه</label>
      <input id="s-name" type="text" placeholder="مانند: مشترکان طرح پایه">
    </div>
    <div class="field">
      <label for="s-desc">توضیح</label>
      <input id="s-desc" type="text" placeholder="اختیاری">
    </div>
    <div class="field">
      <label for="s-pass">رمز صفحهٔ عمومی</label>
      <input id="s-pass" type="text" class="ltr" placeholder="خالی = بدون رمز">
    </div>
    <div class="modal-foot">
      <button class="btn" onclick="closeModal('modal-sub')">لغو</button>
      <button class="btn btn-primary" onclick="submitSub()">ساخت گروه</button>
    </div>
  </div>
</div>

<!-- مودال اعضای گروه -->
<div class="modal" id="modal-sub-links">
  <div class="modal-box">
    <div class="modal-head">
      <div>
        <div class="modal-title">کانفیگ‌های گروه</div>
        <div class="modal-desc" id="sl-desc"></div>
      </div>
      <button class="btn btn-sm btn-ghost" onclick="closeModal('modal-sub-links')">بستن</button>
    </div>
    <div class="checks" id="sl-checks"></div>
    <div class="modal-foot">
      <button class="btn" onclick="closeModal('modal-sub-links')">بستن</button>
      <button class="btn btn-primary" onclick="submitSubLinks()">ذخیرهٔ تغییرات</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>
"""

DASH_SCRIPT = r"""
const PROTOS = [
  {id:'multi', t:'مولتی‌پروتکل', d:'همهٔ پروتکل‌ها در یک لینک اشتراک'},
  {id:'vless-ws', t:'VLESS WebSocket', d:'ساده، پایدار و سازگار'},
  {id:'xhttp-stream-up', t:'VLESS XHTTP stream-up', d:'مناسب شبکه‌های سختگیر'},
  {id:'xhttp-packet-up', t:'VLESS XHTTP packet-up', d:'پایدار در اختلال شدید'},
  {id:'xhttp-stream-one', t:'VLESS XHTTP stream-one', d:'تک‌جریانی و کم‌تاخیر'},
  {id:'trojan-ws', t:'Trojan WebSocket', d:'رمز درون جریان ارسال می‌شود'},
  {id:'trojan-xhttp-stream-up', t:'Trojan XHTTP stream-up', d:'تروجان روی XHTTP'},
  {id:'trojan-xhttp-packet-up', t:'Trojan XHTTP packet-up', d:'تروجان بسته‌ای'},
  {id:'mtproto', t:'پروکسی تلگرام', d:'MTProto با لینک آمادهٔ tg://'},
];
const MULTI_LIST = PROTOS.filter(p=>p.id!=='multi' && p.id!=='mtproto');
let LINKS=[], SUBS=[], SEL_PROTO='vless-ws', EDIT_UID=null, SL_SUB=null;

/* ابزارهای پایه */
const $ = (id)=>document.getElementById(id);
function toast(msg, isErr){
  const t=$('toast'); t.textContent=msg; t.className='toast show'+(isErr?' err':'');
  clearTimeout(t._h); t._h=setTimeout(()=>t.className='toast',2600);
}
async function api(url, opts){
  const r = await fetch(url, Object.assign({headers:{'Content-Type':'application/json'}}, opts||{}));
  if(r.status===401){ location.href='/login'; throw new Error('unauthorized'); }
  return r;
}
async function apiJson(url, opts){
  const r = await api(url, opts);
  const d = await r.json().catch(()=>({}));
  if(!r.ok) throw new Error(d.detail || 'درخواست ناموفق بود');
  return d;
}
function esc(s){ return String(s==null?'':s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function copyText(txt, msg){
  navigator.clipboard.writeText(txt).then(()=>toast(msg||'کپی شد')).catch(()=>toast('کپی ناموفق بود', true));
}
function openModal(id){ $(id).classList.add('open'); }
function closeModal(id){ $(id).classList.remove('open'); }
document.addEventListener('click', e=>{ if(e.target.classList.contains('modal')) e.target.classList.remove('open'); });
document.addEventListener('keydown', e=>{ if(e.key==='Escape') document.querySelectorAll('.modal.open').forEach(m=>m.classList.remove('open')); });

/* ناوبری */
document.querySelectorAll('.nav-item').forEach(it=>{
  it.addEventListener('click', ()=>{
    document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));
    document.querySelectorAll('.view').forEach(v=>v.classList.remove('active'));
    it.classList.add('active');
    $('view-'+it.dataset.view).classList.add('active');
    if(it.dataset.view==='connections') loadConnections();
    if(it.dataset.view==='activity') loadActivity();
  });
});

/* آمار */
function fmtNum(n){ return Number(n||0).toLocaleString('fa-IR'); }
async function loadStats(){
  try{
    const d = await apiJson('/stats');
    $('m-conns').textContent = fmtNum(d.active_connections);
    $('m-traffic').innerHTML = fmtNum(d.total_traffic_mb)+'<span class="metric-u">مگابایت</span>';
    $('m-links').textContent = fmtNum(d.active_links)+' / '+fmtNum(d.links_count);
    $('m-req').textContent = fmtNum(d.total_requests);
    $('m-err').textContent = fmtNum(d.total_errors);
    $('nav-conns').textContent = fmtNum(d.active_connections);
    $('foot-uptime').textContent = d.uptime;
    $('set-uptime').textContent = d.uptime;
    drawChart(d.hourly||{});
  }catch(_){}
}
function drawChart(hourly){
  const keys = Object.keys(hourly).sort();
  const wrap=$('chart'), xs=$('chart-x');
  if(!keys.length){
    wrap.innerHTML='<div class="empty" style="padding:34px 0;width:100%">هنوز ترافیکی ثبت نشده است</div>'; xs.innerHTML=''; return;
  }
  const max = Math.max(...keys.map(k=>hourly[k]))||1;
  wrap.innerHTML = keys.map(k=>{
    const h = Math.max(3, Math.round(hourly[k]/max*100));
    return '<div class="bar" style="height:'+h+'%" title="'+esc(k)+'"></div>';
  }).join('');
  xs.innerHTML = keys.map(k=>'<span>'+esc(k.split(':')[0])+'</span>').join('');
}

/* کانفیگ‌ها */
function usageBar(l){
  if(!l.limit_bytes) return '<div class="meta">نامحدود</div>';
  const pct = Math.min(100, Math.round(l.used_bytes/l.limit_bytes*100));
  const cls = pct>=100?'full':(pct>=80?'hi':'');
  return '<div class="usage-b"><i class="'+cls+'" style="width:'+pct+'%"></i></div><div class="meta">'+pct+'%</div>';
}
function statusTag(l){
  if(l.expired) return '<span class="tag tag-err"><i class="dot"></i>منقضی</span>';
  if(!l.active) return '<span class="tag tag-off"><i class="dot"></i>غیرفعال</span>';
  if(l.limit_bytes && l.used_bytes>=l.limit_bytes) return '<span class="tag tag-warn"><i class="dot"></i>حجم تمام</span>';
  return '<span class="tag tag-ok"><i class="dot"></i>فعال</span>';
}
function expiryText(l){
  if(!l.expires_at) return '<span class="meta">بی‌انقضا</span>';
  const d = new Date(l.expires_at);
  const days = Math.ceil((d-new Date())/86400000);
  return '<div>'+d.toLocaleDateString('fa-IR')+'</div><div class="meta">'+(days>0?days+' روز مانده':'پایان یافته')+'</div>';
}
async function loadLinks(){
  try{
    const d = await apiJson('/api/links');
    LINKS = d.links||[];
    $('nav-configs').textContent = fmtNum(LINKS.length);
    renderConfigs(); renderTelegram(); renderSubs();
  }catch(e){ toast(e.message, true); }
}
function renderConfigs(){
  const rows = LINKS.filter(l=>l.protocol!=='mtproto');
  $('empty-configs').style.display = rows.length?'none':'block';
  $('tb-configs').innerHTML = rows.map(l=>{
    const protoCount = (l.protocols||[]).length;
    const proto = l.protocol==='multi'
      ? '<span class="tag tag-neutral">مولتی‌پروتکل</span><div class="meta">'+protoCount+' پروتکل</div>'
      : '<div>'+esc(l.protocol_label||l.protocol)+'</div>';
    return '<tr>'+
      '<td><div class="name">'+esc(l.label)+'</div>'+(l.note?'<div class="meta">'+esc(l.note)+'</div>':'')+'</td>'+
      '<td>'+proto+'</td>'+
      '<td><span class="mono">'+esc(l.path)+'</span>'+(l.path_key?'':'<div class="meta">پیش‌فرض</div>')+'</td>'+
      '<td class="usage"><div>'+esc(l.used_fmt)+' از '+esc(l.limit_fmt)+'</div>'+usageBar(l)+'</td>'+
      '<td>'+expiryText(l)+'</td>'+
      '<td>'+statusTag(l)+'</td>'+
      '<td><div class="actions">'+
        '<button class="btn btn-sm" onclick="showLinks(\''+l.uuid+'\')">لینک‌ها</button>'+
        '<button class="btn btn-sm" onclick="copyText(\''+l.sub_url+'\',\'لینک ساب کپی شد\')">ساب</button>'+
        '<button class="btn btn-sm" onclick="toggleLink(\''+l.uuid+'\','+(l.active?'false':'true')+')">'+(l.active?'غیرفعال':'فعال')+'</button>'+
        '<button class="btn btn-sm" onclick="openEdit(\''+l.uuid+'\')">ویرایش</button>'+
        '<button class="btn btn-sm btn-danger" onclick="delLink(\''+l.uuid+'\')">حذف</button>'+
      '</div></td></tr>';
  }).join('');
}
function linkBlock(title, url){
  return '<div class="link-title">'+esc(title)+'</div><div class="link-row"><div class="link-out">'+esc(url)+
    '</div><button class="btn btn-sm" onclick="copyText(this.previousElementSibling.textContent)">کپی</button></div>';
}
function showLinks(uid){
  const l = LINKS.find(x=>x.uuid===uid); if(!l) return;
  $('links-title').textContent = l.label;
  $('links-desc').textContent = (l.protocol==='multi' ? 'حالت مولتی‌پروتکل — همه در یک لینک اشتراک' : (l.protocol_label||l.protocol));
  let html = linkBlock('لینک اشتراک (ساب)', l.sub_url);
  (l.links||[]).forEach((u,i)=>{
    const name = (l.protocols&&l.protocols.length>1) ? ('لینک '+(i+1)+' — '+(l.protocols[i]||'')) : 'لینک مستقیم';
    html += linkBlock(name, u);
  });
  if((l.links||[]).length>1){
    html += '<div style="margin-top:14px"><button class="btn btn-accent" onclick="copyText('+JSON.stringify(JSON.stringify((l.links||[]).join('\n')))+'.slice(1,-1).replace(/\\\\n/g,String.fromCharCode(10)),\'همهٔ لینک‌ها کپی شد\')">کپی همهٔ لینک‌ها</button></div>';
  }
  $('links-body').innerHTML = html;
  openModal('modal-links');
}

/* ساخت کانفیگ */
function renderProtoOpts(){
  $('proto-opts').innerHTML = PROTOS.map(p=>
    '<div class="opt'+(p.id===SEL_PROTO?' sel':'')+'" data-p="'+p.id+'">'+
    '<div class="opt-t">'+esc(p.t)+'</div><div class="opt-d">'+esc(p.d)+'</div></div>').join('');
  $('proto-opts').querySelectorAll('.opt').forEach(o=>o.addEventListener('click', ()=>{
    SEL_PROTO=o.dataset.p; renderProtoOpts(); syncCreateForm();
  }));
  $('multi-checks').innerHTML = MULTI_LIST.map(p=>
    '<label class="check"><input type="checkbox" value="'+p.id+'" checked> '+esc(p.t)+'</label>').join('');
}
function pathPreview(){
  const v = ($('c-path').value||'').trim() || '<uuid>';
  if(SEL_PROTO==='mtproto') return 'بدون مسیر — پروکسی تلگرام';
  if(SEL_PROTO==='multi') return '/ws/'+v+' و /xhttp-siz10/.../'+v;
  if(SEL_PROTO==='vless-ws') return '/ws/'+v;
  if(SEL_PROTO==='trojan-ws') return '/trojan-ws (رمز: '+v+')';
  return '/xhttp-siz10/'+SEL_PROTO.replace('trojan-xhttp-','').replace('xhttp-','')+'/'+v;
}
function syncCreateForm(){
  const isMt = SEL_PROTO==='mtproto';
  $('mt-box').style.display = isMt?'block':'none';
  $('multi-box').style.display = SEL_PROTO==='multi'?'block':'none';
  $('path-field').style.display = isMt?'none':'flex';
  $('path-preview').textContent = pathPreview();
}
function openCreate(proto){
  SEL_PROTO = proto || 'vless-ws';
  ['c-label','c-path','c-limit','c-days','c-note','c-mt-domain','c-mt-port'].forEach(id=>$(id).value='');
  renderProtoOpts(); syncCreateForm(); openModal('modal-create');
}
async function submitCreate(){
  const btn=$('btn-create'); btn.disabled=true; btn.textContent='در حال ساخت...';
  try{
    const body = {
      label: $('c-label').value.trim() || 'کانفیگ جدید',
      protocol: SEL_PROTO,
      limit_value: parseFloat($('c-limit').value||'0'),
      limit_unit: $('c-unit').value,
      expires_days: parseInt($('c-days').value||'0'),
      note: $('c-note').value.trim(),
    };
    if(SEL_PROTO!=='mtproto'){ const p=$('c-path').value.trim(); if(p) body.path=p; }
    if(SEL_PROTO==='multi'){
      body.multi_protocols = Array.from($('multi-checks').querySelectorAll('input:checked')).map(i=>i.value);
      if(!body.multi_protocols.length) throw new Error('حداقل یک پروتکل را انتخاب کنید');
    }
    if(SEL_PROTO==='mtproto'){
      const dom=$('c-mt-domain').value.trim(), port=$('c-mt-port').value.trim();
      if(dom) body.mtproto_domain=dom;
      if(port) body.mtproto_port=parseInt(port);
    }
    const created = await apiJson('/api/links',{method:'POST', body:JSON.stringify(body)});
    closeModal('modal-create');
    toast('کانفیگ ساخته شد');
    await loadLinks();
    if(created.protocol==='mtproto'){ showTelegramLink(created.uuid); waitTelegram(created.uuid); }
    else showLinks(created.uuid);
  }catch(e){ toast(e.message, true); }
  btn.disabled=false; btn.textContent='ساخت کانفیگ';
}

/* ویرایش / حذف */
function openEdit(uid){
  const l = LINKS.find(x=>x.uuid===uid); if(!l) return;
  EDIT_UID = uid;
  $('edit-desc').textContent = l.protocol_label||l.protocol;
  $('e-label').value = l.label||'';
  $('e-path').value = l.path_key||'';
  $('e-note').value = l.note||'';
  $('e-limit').value = l.limit_bytes ? (l.limit_bytes/1073741824).toFixed(2) : '';
  $('e-unit').value='GB'; $('e-days').value='';
  $('e-path').parentElement.style.display = (l.protocol==='mtproto')?'none':'flex';
  openModal('modal-edit');
}
async function submitEdit(){
  try{
    const body = { label:$('e-label').value.trim(), note:$('e-note').value.trim(), path:$('e-path').value.trim() };
    const lim = $('e-limit').value.trim();
    if(lim!==''){ body.limit_value=parseFloat(lim); body.limit_unit=$('e-unit').value; }
    const days = $('e-days').value.trim();
    if(days!=='') body.expires_days=parseInt(days);
    await apiJson('/api/links/'+EDIT_UID,{method:'PATCH', body:JSON.stringify(body)});
    closeModal('modal-edit'); toast('تغییرات ذخیره شد'); loadLinks();
  }catch(e){ toast(e.message, true); }
}
async function resetUsage(){
  try{
    await apiJson('/api/links/'+EDIT_UID,{method:'PATCH', body:JSON.stringify({reset_usage:true})});
    closeModal('modal-edit'); toast('مصرف ریست شد'); loadLinks();
  }catch(e){ toast(e.message, true); }
}
async function toggleLink(uid, active){
  try{
    await apiJson('/api/links/'+uid,{method:'PATCH', body:JSON.stringify({active:active})});
    toast(active?'کانفیگ فعال شد':'کانفیگ غیرفعال شد'); loadLinks();
  }catch(e){ toast(e.message, true); }
}
async function delLink(uid){
  const l = LINKS.find(x=>x.uuid===uid);
  if(!confirm('کانفیگ «'+(l?l.label:'')+'» حذف شود؟')) return;
  try{ await apiJson('/api/links/'+uid,{method:'DELETE'}); toast('کانفیگ حذف شد'); loadLinks(); }
  catch(e){ toast(e.message, true); }
}

/* پروکسی تلگرام */
function renderTelegram(){
  const rows = LINKS.filter(l=>l.protocol==='mtproto');
  $('nav-tg').textContent = fmtNum(rows.length);
  $('empty-telegram').style.display = rows.length?'none':'block';
  $('tb-telegram').innerHTML = rows.map(l=>{
    const host = l.mtproto_public_host || '—';
    const port = l.mtproto_public_port || l.mtproto_port || '—';
    const pending = l.mtproto_public_pending;
    return '<tr>'+
      '<td><div class="name">'+esc(l.label)+'</div><div class="meta">'+esc(l.mtproto_domain||'')+'</div></td>'+
      '<td><span class="mono">'+esc(host)+':'+esc(port)+'</span>'+(pending?'<div class="meta">در حال آماده‌سازی درگاه عمومی</div>':'')+'</td>'+
      '<td>'+esc(l.used_fmt)+'</td>'+
      '<td>'+statusTag(l)+'</td>'+
      '<td><div class="actions">'+
        '<button class="btn btn-sm btn-accent" onclick="showTelegramLink(\''+l.uuid+'\')">دریافت لینک</button>'+
        '<button class="btn btn-sm" onclick="toggleLink(\''+l.uuid+'\','+(l.active?'false':'true')+')">'+(l.active?'غیرفعال':'فعال')+'</button>'+
        '<button class="btn btn-sm" onclick="openEdit(\''+l.uuid+'\')">ویرایش</button>'+
        '<button class="btn btn-sm btn-danger" onclick="delLink(\''+l.uuid+'\')">حذف</button>'+
      '</div></td></tr>';
  }).join('');
}
async function quickTelegram(){
  const btn=$('btn-tg-quick'); btn.disabled=true; btn.textContent='در حال ساخت...';
  try{
    const n = LINKS.filter(l=>l.protocol==='mtproto').length + 1;
    const created = await apiJson('/api/links',{method:'POST',
      body:JSON.stringify({label:'پروکسی تلگرام '+n, protocol:'mtproto'})});
    toast('پروکسی ساخته شد');
    await loadLinks(); showTelegramLink(created.uuid); waitTelegram(created.uuid);
  }catch(e){ toast(e.message, true); }
  btn.disabled=false; btn.textContent='ساخت سریع پروکسی';
}
function showTelegramLink(uid){
  const l = LINKS.find(x=>x.uuid===uid);
  const box = $('tg-latest');
  if(!l){ box.innerHTML=''; return; }
  if(!l.mtproto_link){
    box.innerHTML = '<div class="link-title">'+esc(l.label)+'</div><div class="link-out">در حال آماده‌سازی درگاه عمومی... تا چند لحظه دیگر لینک نمایش داده می‌شود.</div>';
    return;
  }
  let html = '<div class="link-title">'+esc(l.label)+' — لینک پروکسی</div>'+
    '<div class="link-row"><div class="link-out">'+esc(l.mtproto_link)+'</div>'+
    '<button class="btn btn-sm" onclick="copyText(this.previousElementSibling.textContent,\'لینک پروکسی کپی شد\')">کپی</button>'+
    '<a class="btn btn-sm btn-accent" href="'+esc(l.mtproto_link)+'">اتصال</a></div>';
  if(l.mtproto_web_link){
    html += '<div class="link-title">لینک وب (قابل اشتراک در پیام‌رسان)</div>'+
      '<div class="link-row"><div class="link-out">'+esc(l.mtproto_web_link)+'</div>'+
      '<button class="btn btn-sm" onclick="copyText(this.previousElementSibling.textContent,\'لینک وب کپی شد\')">کپی</button></div>';
  }
  box.innerHTML = html;
}
function waitTelegram(uid, tries){
  tries = tries||0;
  if(tries>12) return;
  setTimeout(async ()=>{
    await loadLinks();
    const l = LINKS.find(x=>x.uuid===uid);
    showTelegramLink(uid);
    if(l && l.mtproto_public_pending) waitTelegram(uid, tries+1);
  }, 2500);
}

/* گروه‌ها */
async function loadSubs(){
  try{ const d = await apiJson('/api/subs'); SUBS = d.subs||[]; renderSubs(); }catch(e){}
}
function renderSubs(){
  $('nav-subs').textContent = fmtNum(SUBS.length);
  $('empty-subs').style.display = SUBS.length?'none':'block';
  $('tb-subs').innerHTML = SUBS.map(s=>'<tr>'+
    '<td><div class="name">'+esc(s.name)+'</div>'+(s.desc?'<div class="meta">'+esc(s.desc)+'</div>':'')+'</td>'+
    '<td>'+fmtNum(s.active_count)+' فعال از '+fmtNum(s.links_count)+'</td>'+
    '<td>'+esc(s.total_used_fmt)+'</td>'+
    '<td>'+(s.has_password?'<span class="tag tag-neutral">دارد</span>':'<span class="tag tag-off">بدون رمز</span>')+'</td>'+
    '<td><div class="actions">'+
      '<button class="btn btn-sm" onclick="openSubLinks(\''+s.sub_id+'\')">کانفیگ‌ها</button>'+
      '<button class="btn btn-sm" onclick="copyText(\''+s.sub_url+'\',\'لینک اشتراک کپی شد\')">لینک ساب</button>'+
      '<button class="btn btn-sm" onclick="window.open(\''+s.public_url+'\',\'_blank\')">صفحهٔ عمومی</button>'+
      '<button class="btn btn-sm btn-danger" onclick="delSub(\''+s.sub_id+'\')">حذف</button>'+
    '</div></td></tr>').join('');
}
function openSubCreate(){ ['s-name','s-desc','s-pass'].forEach(i=>$(i).value=''); openModal('modal-sub'); }
async function submitSub(){
  try{
    await apiJson('/api/subs',{method:'POST', body:JSON.stringify({
      name:$('s-name').value.trim()||'گروه جدید', desc:$('s-desc').value.trim(), password:$('s-pass').value.trim()})});
    closeModal('modal-sub'); toast('گروه ساخته شد'); loadSubs();
  }catch(e){ toast(e.message, true); }
}
async function delSub(id){
  if(!confirm('این گروه حذف شود؟')) return;
  try{ await apiJson('/api/subs/'+id,{method:'DELETE'}); toast('گروه حذف شد'); loadSubs(); loadLinks(); }
  catch(e){ toast(e.message, true); }
}
function openSubLinks(id){
  const s = SUBS.find(x=>x.sub_id===id); if(!s) return;
  SL_SUB = id;
  $('sl-desc').textContent = s.name;
  const ids = s.link_ids||[];
  $('sl-checks').innerHTML = LINKS.map(l=>
    '<label class="check"><input type="checkbox" value="'+l.uuid+'"'+(ids.includes(l.uuid)?' checked':'')+'> '+
    esc(l.label)+'</label>').join('') || '<div class="empty">کانفیگی برای افزودن وجود ندارد</div>';
  openModal('modal-sub-links');
}
async function submitSubLinks(){
  try{
    const ids = Array.from($('sl-checks').querySelectorAll('input:checked')).map(i=>i.value);
    await apiJson('/api/subs/'+SL_SUB,{method:'PATCH', body:JSON.stringify({link_ids:ids})});
    closeModal('modal-sub-links'); toast('کانفیگ‌های گروه ذخیره شد'); loadSubs();
  }catch(e){ toast(e.message, true); }
}

/* اتصالات و رویدادها */
async function loadConnections(){
  try{
    const d = await apiJson('/api/connections');
    const rows = d.connections||[];
    $('empty-conns').style.display = rows.length?'none':'block';
    $('tb-conns').innerHTML = rows.map(c=>'<tr>'+
      '<td><span class="mono">'+esc(c.ip)+'</span></td>'+
      '<td>'+esc(c.label)+'</td>'+
      '<td><div class="pill-row">'+(c.transports||[]).map(t=>'<span class="tag tag-off">'+esc(t)+'</span>').join('')+'</div></td>'+
      '<td>'+fmtNum(c.sessions)+'</td>'+
      '<td>'+esc(c.bytes_fmt)+'</td></tr>').join('');
  }catch(e){}
}
function logRow(l){
  const t = new Date(l.time).toLocaleTimeString('fa-IR',{hour:'2-digit',minute:'2-digit'});
  return '<div class="log"><i class="lv '+esc(l.level||'info')+'"></i><time>'+t+'</time><div>'+esc(l.message)+'</div></div>';
}
async function loadActivity(){
  try{
    const d = await apiJson('/api/activity');
    const logs = (d.logs||[]).slice().reverse();
    $('logs-full').innerHTML = logs.map(logRow).join('') || '<div class="empty">رویدادی ثبت نشده است</div>';
    $('logs-mini').innerHTML = logs.slice(0,12).map(logRow).join('') || '<div class="empty" style="padding:24px 0">رویدادی ثبت نشده است</div>';
  }catch(e){}
}

/* تنطیمات */
async function changePassword(){
  try{
    await apiJson('/api/change-password',{method:'POST', body:JSON.stringify({
      current_password:$('pw-cur').value, new_password:$('pw-new').value})});
    $('pw-cur').value=''; $('pw-new').value=''; toast('رمز عبور تغییر کرد');
  }catch(e){ toast(e.message, true); }
}
async function logout(){ await api('/api/logout',{method:'POST'}); location.href='/login'; }

/* راه‌اندازی */
function refreshAll(){ loadStats(); loadLinks(); loadSubs(); loadActivity(); }
$('c-path').addEventListener('input', ()=>{ $('path-preview').textContent = pathPreview(); });
$('host-name').textContent = location.hostname;
$('set-host').textContent = location.hostname;
renderProtoOpts(); syncCreateForm(); refreshAll();
setInterval(loadStats, 10000);
setInterval(()=>{ if($('view-connections').classList.contains('active')) loadConnections(); }, 8000);
"""

DASHBOARD_HTML = (
    """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>پنل مدیریت · OXNET Gateway</title>
<style>"""
    + THEME_CSS
    + BASE_CSS
    + DASH_STYLE
    + """</style>
</head>
<body>"""
    + DASH_BODY
    + """<script>"""
    + DASH_SCRIPT
    + """</script>
</body>
</html>"""
)


PUBLIC_STYLE = r"""
body{display:flex;justify-content:center;padding:36px 18px;min-height:100vh;
  background:
    radial-gradient(900px 400px at 50% -14%, var(--brand-soft) 0%, rgba(255,255,255,0) 70%),
    var(--bg)}
.wrap{width:100%;max-width:620px}
.head{display:flex;align-items:center;gap:11px;margin-bottom:20px}
.head h1{font-size:16px;font-weight:650}
.head p{font-size:12px;color:var(--ink-3);margin-top:1px}
.wrap .card{margin-bottom:14px}
.msg{min-height:19px;font-size:12.5px;color:var(--err);margin-bottom:6px}
.rows{display:flex;flex-direction:column;gap:10px}
.row-item{border:1px solid var(--line);border-radius:var(--r);background:var(--surface-2);padding:13px 14px}
.row-top{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:9px}
.row-name{font-size:13.5px;font-weight:600}
.row-meta{font-size:11.5px;color:var(--ink-2);margin-top:2px}
.out{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-sm);padding:9px 11px;
  font-family:var(--mono);font-size:11.5px;color:var(--ink-2);direction:ltr;text-align:left;
  word-break:break-all;max-height:88px;overflow:auto}
.bar-u{height:5px;border-radius:4px;background:var(--surface-3);overflow:hidden;margin-top:9px}
.bar-u i{display:block;height:100%;background:var(--ok);border-radius:4px}
.bar-u i.hi{background:var(--warn)}
.bar-u i.full{background:var(--err)}
.foot{text-align:center;font-size:12px;color:var(--ink-3);padding:6px 0 22px}
.foot a{color:var(--ink-2)}
.hidden{display:none}
"""


def get_public_page_html(uuid_key: str) -> str:
    return (
        """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>اشتراک من · OXNET</title>
<style>"""
        + THEME_CSS
        + BASE_CSS
        + PUBLIC_STYLE
        + """</style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <div class="mark">OX</div>
    <div>
      <h1>OXNET Gateway</h1>
      <p>صفحهٔ اشتراک شما</p>
    </div>
  </div>

  <div class="card" id="auth">
    <div class="card-title">ورود به صفحهٔ اشتراک</div>
    <div class="card-sub">برای مشاهدهٔ لینک‌ها، رمز دریافتی را وارد کنید.</div>
    <div class="msg" id="msg"></div>
    <div class="field">
      <label for="pw">رمز اشتراک</label>
      <input id="pw" type="password" placeholder="رمز را وارد کنید">
    </div>
    <button class="btn btn-primary btn-block" onclick="load()">مشاهدهٔ اشتراک</button>
  </div>

  <div id="panel" class="hidden">
    <div class="card">
      <div class="card-title" id="p-name">اشتراک</div>
      <div class="card-sub" id="p-desc"></div>
      <div class="field">
        <label>لینک اشتراک (در برنامهٔ خود وارد کنید)</label>
        <div class="out" id="p-sub"></div>
      </div>
      <button class="btn btn-primary" onclick="copyEl('p-sub')">کپی لینک اشتراک</button>
    </div>
    <div class="card">
      <div class="card-title">کانفیگ‌ها</div>
      <div class="card-sub">وضعیت مصرف و لینک مستقیم هر کانفیگ</div>
      <div class="rows" id="p-rows"></div>
    </div>
  </div>

  <div class="foot">OXNET Gateway · <a href="https://t.me/oxnet_ir" target="_blank" rel="noopener">@oxnet_ir</a></div>
</div>
<div class="toast" id="toast"></div>
<script>
const KEY = "__KEY__";
const $ = (i)=>document.getElementById(i);
function esc(s){ return String(s==null?'':s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function toast(m){ const t=$('toast'); t.textContent=m; t.className='toast show';
  clearTimeout(t._h); t._h=setTimeout(()=>t.className='toast',2200); }
function copyEl(id){ navigator.clipboard.writeText($(id).textContent).then(()=>toast('کپی شد')).catch(()=>{}); }
async function load(){
  $('msg').textContent = '';
  try{
    const r = await fetch('/api/public/sub/'+KEY, {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({password: $('pw').value})
    });
    const d = await r.json().catch(()=>({}));
    if(!r.ok){ $('msg').textContent = d.detail || 'دریافت اطلاعات ناموفق بود'; return; }
    render(d);
  }catch(e){ $('msg').textContent = 'خطا در ارتباط با سرور'; }
}
function render(d){
  $('auth').classList.add('hidden');
  $('panel').classList.remove('hidden');
  $('p-name').textContent = d.name || 'اشتراک';
  $('p-desc').textContent = d.desc || '';
  $('p-sub').textContent = d.sub_url || '';
  const links = d.links || [];
  $('p-rows').innerHTML = links.length ? links.map(l=>{
    let bar = '';
    if(l.limit_bytes){
      const pct = Math.min(100, Math.round(l.used_bytes/l.limit_bytes*100));
      const cls = pct>=100?'full':(pct>=80?'hi':'');
      bar = '<div class="bar-u"><i class="'+cls+'" style="width:'+pct+'%"></i></div>';
    }
    const st = l.expired ? '<span class="tag tag-err"><i class="dot"></i>منقضی</span>'
      : (l.active ? '<span class="tag tag-ok"><i class="dot"></i>فعال</span>'
                  : '<span class="tag tag-off"><i class="dot"></i>غیرفعال</span>');
    const first = (l.links && l.links.length) ? l.links[0] : (l.vless_link || l.mtproto_link || '');
    return '<div class="row-item">'+
      '<div class="row-top"><div><div class="row-name">'+esc(l.label)+'</div>'+
      '<div class="row-meta">'+esc(l.protocol_label||l.protocol||'')+' · '+esc(l.used_fmt)+' از '+esc(l.limit_fmt)+'</div></div>'+st+'</div>'+
      (first ? '<div class="out">'+esc(first)+'</div>' : '')+bar+'</div>';
  }).join('') : '<div class="row-meta">کانفیگی در این اشتراک قرار نگرفته است.</div>';
}
$('pw').addEventListener('keydown', e=>{ if(e.key==='Enter') load(); });
load();
</script>
</body>
</html>""".replace(
            "__KEY__", uuid_key
        )
    )
