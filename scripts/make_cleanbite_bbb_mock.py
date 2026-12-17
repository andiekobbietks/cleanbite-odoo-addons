from pathlib import Path

out = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\cleanbite-bbb-ui-mock\index.html")
out.parent.mkdir(parents=True, exist_ok=True)

logo = "assets/main-logo.png"
# synthetic data
dietitian = "Amina Okafor"
dietitian_role = "Dietitian (moderator, synthetic)"
client = "Jordan Mensah"
client_email = "jordan.mensah@example.test"
client_phone = "+44 7700 900123"
goal = "Type 2 diabetes support"
appt = "Tue 22 Dec 2026, 10:00-10:45 (UK)"
appt_title = "Initial dietitian consultation (synthetic)"
bbb_url = "https://meet.cleanbite.example.test/bigbluebutton/"
bbb_secret = "••••••••••••••••"
join_mod = "https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=moderator"
join_att = "https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=attendee"

cursor_svg = '''<svg width="28" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M3 2L3 20L8 15L12 22L15 20.5L11 13.5L18 13.5L3 2Z" fill="#111" stroke="white" stroke-width="1.5"/>
</svg>'''

def cursor(x,y):
    return f'<div class="cursor" style="left:{x}px;top:{y}px">{cursor_svg}</div>'

def highlight(x,y,w,h,label=""):
    lab = f'<div class="hl-label" style="left:{x}px;top:{y-22}px">{label}</div>' if label else ''
    return f'<div class="hl" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>{lab}'

def screen(id, title, subtitle, body, note=""):
    return f'''
<section class="screen" id="{id}">
  <div class="screen-meta">
    <div class="screen-kicker">CleanBite branded UI (synthetic data)</div>
    <h2>{title}</h2>
    <p>{subtitle}</p>
  </div>
  <div class="mock-wrap">{body}</div>
  <p class="note"><strong>What this shows:</strong> {note}</p>
</section>
'''

base_css = r'''
:root{
  --cb-dark:#263b22; --cb-green:#496b25; --cb-lime:#b0d163; --cb-lime2:#78bb07;
  --cb-bg:#f6f8f4; --cb-card:#ffffff; --cb-line:#dfe9d0; --cb-text:#223645; --cb-muted:#5f6f65;
  --cb-danger:#b42318; --cb-blue:#1f6fb2;
}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,Segoe UI,Arial,sans-serif;background:#eef3ea;color:var(--cb-text);}
.topbar{background:var(--cb-dark);color:#fff;padding:18px 28px;display:flex;align-items:center;gap:16px;position:sticky;top:0;z-index:5}
.topbar img{height:44px;background:#fff;border-radius:8px;padding:4px 8px}
.topbar .brand{font-weight:700;font-size:20px;letter-spacing:.2px}
.topbar .tag{margin-left:auto;background:#3a5a2f;padding:6px 10px;border-radius:999px;font-size:12px}
.page{max-width:1280px;margin:0 auto;padding:24px}
.intro{background:#fff;border:1px solid var(--cb-line);border-radius:14px;padding:20px 24px;margin-bottom:22px}
.intro h1{margin:0 0 8px 0;font-size:28px;color:var(--cb-dark)}
.intro p{margin:6px 0;color:var(--cb-muted);line-height:1.5}
.pill{display:inline-block;background:#edf5df;color:#2f5a16;border:1px solid #d5e7b4;padding:4px 10px;border-radius:999px;font-size:12px;margin-right:8px}
.screen{margin:28px 0 36px 0}
.screen-meta{margin:0 0 10px 2px}
.screen-kicker{font-size:12px;font-weight:700;color:#4f7a1f;text-transform:uppercase;letter-spacing:.08em}
.screen-meta h2{margin:4px 0;font-size:22px;color:var(--cb-dark)}
.screen-meta p{margin:0;color:var(--cb-muted)}
.mock-wrap{position:relative;background:#dfe7d8;border:1px solid #cfdac5;border-radius:16px;padding:18px;overflow:hidden}
.note{margin:10px 4px 0 4px;color:#42544a;line-height:1.5}
.cursor{position:absolute;z-index:30;pointer-events:none;filter:drop-shadow(0 2px 2px rgba(0,0,0,.35))}
.hl{position:absolute;border:3px solid #ff3b30;border-radius:8px;z-index:20;box-shadow:0 0 0 3px rgba(255,59,48,.12);pointer-events:none}
.hl-label{position:absolute;z-index:21;background:#ff3b30;color:#fff;font-size:11px;font-weight:700;padding:2px 6px;border-radius:4px}
/* app shell */
.app{background:#f3f5f2;border:1px solid #ccd8c3;border-radius:12px;overflow:hidden;min-height:620px;box-shadow:0 8px 24px rgba(34,54,69,.08)}
.app-top{background:#fff;border-bottom:1px solid #dbe5d4;padding:10px 16px;display:flex;align-items:center;gap:14px}
.app-top .logo{height:34px}
.app-top .appname{font-weight:700;color:var(--cb-dark)}
.app-top .search{margin-left:20px;background:#f3f6f1;border:1px solid #d7e2cf;border-radius:6px;padding:7px 10px;color:#7a8a80;width:260px;font-size:13px}
.app-top .right{margin-left:auto;display:flex;gap:10px;align-items:center;color:#5e6f66;font-size:13px}
.avatar{width:30px;height:30px;border-radius:50%;background:#b0d163;color:#1f3a16;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:12px}
.app-body{display:flex;min-height:570px}
.side{width:210px;background:#fbfcfa;border-right:1px solid #dde6d6;padding:14px 10px}
.side .group{font-size:11px;color:#7a8a80;text-transform:uppercase;margin:10px 10px 6px;font-weight:700}
.side .item{padding:9px 10px;border-radius:8px;color:#3f5448;font-size:14px;margin:2px 0}
.side .item.active{background:#edf5df;color:#2f5a16;font-weight:700}
.main{flex:1;padding:18px 22px;background:#f6f8f4}
.breadcrumb{font-size:12px;color:#6d7e74;margin-bottom:8px}
h3.page-title{margin:0 0 14px 0;font-size:28px;color:#2f3f39;font-weight:700}
.card{background:#fff;border:1px solid #dbe5d4;border-radius:10px;padding:18px;margin-bottom:16px}
.card h4{margin:0 0 12px 0;color:var(--cb-dark);font-size:16px}
.label{font-size:13px;color:#41544a;font-weight:600;margin-bottom:6px;display:block}
.input{width:100%;padding:10px 12px;border:1px solid #cfdac7;border-radius:6px;font-size:14px;background:#fff;color:#223645}
.input.focus{border-color:#78bb07;box-shadow:0 0 0 3px rgba(120,187,7,.12)}
.row{display:flex;gap:18px}.col{flex:1}
.btn{display:inline-block;padding:9px 16px;border-radius:6px;font-weight:700;font-size:14px;border:1px solid transparent}
.btn-primary{background:var(--cb-green);color:#fff}
.btn-secondary{background:#fff;color:#3e5447;border-color:#cfdac7}
.btn-light{background:#edf5df;color:#2f5a16;border-color:#c9ddb0}
/* Working tooltip overlay: CSS-only, hover + keyboard focus, 350ms delay. */
[data-tip]{position:relative}
[data-tip]::after{content:attr(data-tip);position:absolute;bottom:calc(100% + 8px);left:50%;transform:translateX(-50%) translateY(4px);background:#263b22;color:#ffffff;padding:6px 9px;border-radius:6px;font-size:12px;line-height:1.35;white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .15s ease .35s,transform .15s ease .35s;z-index:60}
[data-tip]:hover::after,[data-tip]:focus-visible::after{opacity:1;transform:translateX(-50%) translateY(0)}
.badge{display:inline-block;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700}
.badge-green{background:#e8f4d8;color:#2f5a16}
.badge-amber{background:#fff4d6;color:#8a5a00}
.badge-blue{background:#e6f2fb;color:#1f5f99}
.table{width:100%;border-collapse:collapse;font-size:14px}
.table th{ text-align:left;padding:10px 8px;border-bottom:2px solid #dbe5d4;color:#5f6f65;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
.table td{padding:12px 8px;border-bottom:1px solid #e6ece1;color:#2f3f39}
.kpi{display:flex;gap:14px;margin-bottom:16px}
.kpi .box{background:#fff;border:1px solid #dbe5d4;border-radius:10px;padding:14px 16px;flex:1}
.kpi .num{font-size:24px;font-weight:800;color:var(--cb-dark)}
.kpi .lab{font-size:12px;color:#6d7e74;margin-top:4px}
.banner{background:#edf7e2;border:1px solid #cfe3af;color:#2f5a16;padding:10px 14px;border-radius:8px;font-size:14px;margin-bottom:14px}
.small{font-size:12px;color:#6d7e74}
.modal-back{position:absolute;inset:0;background:rgba(34,54,69,.25);display:flex;align-items:center;justify-content:center;z-index:10}
.modal{background:#fff;border-radius:12px;width:720px;max-width:92%;border:1px solid #d5e1cc;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.modal .mhead{padding:16px 20px;border-bottom:1px solid #e3eadc;font-size:20px;font-weight:700;color:var(--cb-dark);display:flex;justify-content:space-between;align-items:center}
.modal .mbody{padding:18px 20px}
.modal .mfoot{padding:14px 20px;border-top:1px solid #e3eadc;display:flex;gap:10px;justify-content:flex-end}
.check{display:flex;gap:10px;align-items:center;margin:8px 0;font-size:14px}
.check .box{width:18px;height:18px;border:2px solid #8fb569;border-radius:4px;background:#f3f9ea;display:flex;align-items:center;justify-content:center;color:#4f7a1f;font-weight:800;font-size:12px}
.linkbox{background:#f6faf2;border:1px solid #d7e5c8;border-radius:8px;padding:12px 14px;font-size:13px;word-break:break-all;margin:8px 0}
.email{background:#fff;border:1px solid #dbe5d4;border-radius:10px;padding:0;overflow:hidden}
.email .ehead{background:#f7faf4;padding:14px 18px;border-bottom:1px solid #e3eadc;font-size:13px;color:#44584c;line-height:1.7}
.email .ebody{padding:22px}
.join-btn{display:inline-block;background:var(--cb-green);color:#fff;padding:12px 20px;border-radius:8px;font-weight:700;text-decoration:none}
.meeting{background:#1f2f24;border-radius:12px;min-height:520px;padding:16px;color:#fff;position:relative}
.meet-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
.meet-title{font-weight:700}.meet-pill{background:#3f6a33;padding:6px 10px;border-radius:999px;font-size:12px}
.tiles{display:grid;grid-template-columns:2fr 1fr;gap:14px;height:390px}
.tile{background:#2f4638;border-radius:10px;display:flex;align-items:center;justify-content:center;position:relative;border:1px solid #3e5b48}
.tile .who{position:absolute;left:12px;bottom:12px;background:rgba(0,0,0,.45);padding:5px 9px;border-radius:6px;font-size:12px}
.tile .big{font-size:54px;color:#b0d163;font-weight:800}
.tile.smallt{height:188px}
.sidecol{display:flex;flex-direction:column;gap:14px}
.meet-controls{display:flex;justify-content:center;gap:10px;margin-top:14px}
.ctrl{width:42px;height:42px;border-radius:50%;background:#3a5143;display:flex;align-items:center;justify-content:center;font-size:16px}
.ctrl.red{background:#c0392b}
.note-panel{background:#fff;border:1px solid #dbe5d4;border-radius:10px;padding:18px}
textarea.input{min-height:120px;resize:vertical;font-family:inherit}
'''

# Build screens
screens = []

# 1 settings focus
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search...</div><div class="right"><span>Admin</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side">
      <div class="group">CleanBite</div>
      <div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item">Appointments</div>
      <div class="group">Configuration</div>
      <div class="item active">Settings</div><div class="item">Users</div>
    </div>
    <div class="main">
      <div class="breadcrumb">Settings / Online Tools Integration</div>
      <h3 class="page-title">Settings</h3>
      <div class="card" style="max-width:760px">
        <h4>Online Meeting Integration (BigBlueButton)</h4>
        <div class="row">
          <div class="col"><label class="label">BigBlueButton URL</label><input class="input focus" value="{bbb_url}" /></div>
          <div class="col"><label class="label">BigBlueButton Secret Key</label><input class="input" value="" placeholder="Paste shared secret" /></div>
        </div>
        <p class="small" style="margin-top:10px">Used to create CleanBite video consultation rooms. Admin only.</p>
        <div style="margin-top:16px"><span class="btn btn-primary" tabindex="0" data-tip="Save BBB connection settings (synthetic demo)">Save</span> <span class="btn btn-secondary">Discard</span></div>
      </div>
    </div>
  </div>
</div>
{highlight(292,260,320,44,'active field')}
{cursor(560,292)}
'''
screens.append(screen('cb-1-settings-focus','1. Settings: enter BBB URL','Admin opens Settings and enters the CleanBite BBB server URL (synthetic).',body,'State shows cursor in the BigBlueButton URL field. Synthetic server name uses meet.cleanbite.example.test.'))

# 2 settings filled save
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search...</div><div class="right"><span>Admin</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side">
      <div class="group">CleanBite</div>
      <div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item">Appointments</div>
      <div class="group">Configuration</div>
      <div class="item active">Settings</div><div class="item">Users</div>
    </div>
    <div class="main">
      <div class="breadcrumb">Settings / Online Tools Integration</div>
      <h3 class="page-title">Settings</h3>
      <div class="card" style="max-width:760px">
        <h4>Online Meeting Integration (BigBlueButton)</h4>
        <div class="row">
          <div class="col"><label class="label">BigBlueButton URL</label><input class="input" value="{bbb_url}" /></div>
          <div class="col"><label class="label">BigBlueButton Secret Key</label><input class="input" value="{bbb_secret}" /></div>
        </div>
        <p class="small" style="margin-top:10px">Used to create CleanBite video consultation rooms. Admin only.</p>
        <div style="margin-top:16px"><span class="btn btn-primary" tabindex="0" data-tip="Save BBB connection settings (synthetic demo)">Save</span> <span class="btn btn-secondary">Discard</span></div>
      </div>
    </div>
  </div>
</div>
{highlight(292,392,72,38,'click Save')}
{cursor(330,420)}
'''
screens.append(screen('cb-2-settings-save','2. Settings: save BBB connection','URL and secret are filled (secret masked). Cursor is on Save.',body,'State change: both fields completed; cursor moved to Save button.'))

# 3 saved
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search...</div><div class="right"><span>Admin</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side">
      <div class="group">CleanBite</div>
      <div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item">Appointments</div>
      <div class="group">Configuration</div>
      <div class="item active">Settings</div><div class="item">Users</div>
    </div>
    <div class="main">
      <div class="breadcrumb">Settings / Online Tools Integration</div>
      <h3 class="page-title">Settings</h3>
      <div class="banner">Settings saved. BigBlueButton connection ready for CleanBite consultations (synthetic environment).</div>
      <div class="card" style="max-width:760px">
        <h4>Online Meeting Integration (BigBlueButton)</h4>
        <div class="row">
          <div class="col"><label class="label">BigBlueButton URL</label><input class="input" value="{bbb_url}" /></div>
          <div class="col"><label class="label">BigBlueButton Secret Key</label><input class="input" value="{bbb_secret}" /></div>
        </div>
        <p class="small" style="margin-top:10px">Last saved by Amina Okafor on 16 Dec 2026, 22:41 (synthetic).</p>
        <div style="margin-top:16px"><span class="btn btn-secondary">Edit</span></div>
      </div>
    </div>
  </div>
</div>
{highlight(292,210,760,44,'saved state')}
{cursor(700,232)}
'''
screens.append(screen('cb-3-settings-saved','3. Settings: saved confirmation','Save completed. Confirmation banner appears.',body,'State change after save: green confirmation banner and saved timestamp.'))

# 4 appointments list
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search appointments...</div><div class="right"><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side">
      <div class="group">CleanBite</div>
      <div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item active">Appointments</div>
      <div class="group">Video</div>
      <div class="item">Online Meetings</div>
    </div>
    <div class="main">
      <div class="breadcrumb">Appointments / All appointments</div>
      <h3 class="page-title">Appointments</h3>
      <div class="kpi">
        <div class="box"><div class="num">3</div><div class="lab">Today (synthetic)</div></div>
        <div class="box"><div class="num">1</div><div class="lab">Waiting for meeting link</div></div>
        <div class="box"><div class="num">2</div><div class="lab">Confirmed</div></div>
      </div>
      <div class="card">
        <table class="table">
          <tr><th>Time</th><th>Client</th><th>Goal</th><th>Dietitian</th><th>Status</th><th>Action</th></tr>
          <tr style="background:#fbfdf8"><td>{appt}</td><td><strong>{client}</strong><div class="small">{client_email}</div></td><td>{goal}</td><td>{dietitian}</td><td><span class="badge badge-amber">Booked</span></td><td><span class="btn btn-light">Online Meeting</span></td></tr>
          <tr><td>Tue 22 Dec 2026, 12:00-12:30</td><td><strong>Samira Bello</strong><div class="small">samira.bello@example.test</div></td><td>Weight management support</td><td>{dietitian}</td><td><span class="badge badge-green">Confirmed</span></td><td><span class="btn btn-secondary">Open</span></td></tr>
          <tr><td>Tue 22 Dec 2026, 14:00-14:30</td><td><strong>Taylor Green</strong><div class="small">taylor.green@example.test</div></td><td>High cholesterol support</td><td>{dietitian}</td><td><span class="badge badge-blue">Draft</span></td><td><span class="btn btn-secondary">Open</span></td></tr>
        </table>
      </div>
    </div>
  </div>
</div>
{highlight(1035,392,130,36,'click Online Meeting')}
{cursor(1100,418)}
'''
screens.append(screen('cb-4-appointments','4. Appointments: select booking and open Online Meeting','Dietitian sees booked CleanBite consultations (synthetic). Cursor selects Online Meeting for Jordan Mensah.',body,'State: appointment list with synthetic clients. Action button is highlighted for the target booking.'))

# 5 appointment detail / create bbb
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search appointments...</div><div class="right"><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side">
      <div class="group">CleanBite</div>
      <div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item active">Appointments</div>
      <div class="group">Video</div>
      <div class="item">Online Meetings</div>
    </div>
    <div class="main">
      <div class="breadcrumb">Appointments / {client}</div>
      <h3 class="page-title">{appt_title}</h3>
      <div class="card">
        <div class="row">
          <div class="col"><div class="label">Client</div><div>{client} ({client_email}, {client_phone})</div></div>
          <div class="col"><div class="label">Primary health goal</div><div>{goal}</div></div>
        </div>
        <div class="row" style="margin-top:14px">
          <div class="col"><div class="label">Time</div><div>{appt}</div></div>
          <div class="col"><div class="label">Dietitian</div><div>{dietitian}</div></div>
        </div>
        <div style="margin-top:18px;display:flex;gap:10px;align-items:center">
          <span class="btn btn-primary" tabindex="0" data-tip="Create a BigBlueButton room for this appointment">Create BigBlueButton Meeting</span>
          <span class="btn btn-secondary">Edit</span>
          <span class="small">No room created yet.</span>
        </div>
      </div>
      <div class="card">
        <h4>Notes (internal)</h4>
        <div class="small">Synthetic intake source: Jotform waitlist. Consent to contact: Yes (synthetic).</div>
      </div>
    </div>
  </div>
</div>
{highlight(292,408,250,40,'click Create BigBlueButton Meeting')}
{cursor(430,438)}
'''
screens.append(screen('cb-5-create-button','5. Appointment detail: create BBB meeting','Appointment is open. Cursor is on Create BigBlueButton Meeting.',body,'State: booking details are visible (synthetic). The create meeting action is the next step.'))

# 6 wizard
body = f'''
<div class="app" style="position:relative">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search appointments...</div><div class="right"><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side"><div class="group">CleanBite</div><div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item active">Appointments</div></div>
    <div class="main"><div class="breadcrumb">Appointments / {client}</div><h3 class="page-title">{appt_title}</h3><div class="card" style="height:260px;opacity:.45"><div class="small">Appointment details behind modal...</div></div></div>
  </div>
  <div class="modal-back">
    <div class="modal">
      <div class="mhead"><span>Create BigBlueButton Meeting</span><span style="color:#7a8a80">x</span></div>
      <div class="mbody">
        <div class="row">
          <div class="col"><label class="label">Meeting name</label><input class="input" value="{appt_title}" /></div>
          <div class="col"><label class="label">Invite via email</label><div class="check"><div class="box">✓</div><span>Send join link to client</span></div></div>
        </div>
        <div class="row" style="margin-top:10px">
          <div class="col"><label class="label">Moderator (dietitian)</label><input class="input" value="{dietitian}" /></div>
          <div class="col"><label class="label">Attendee (client)</label><input class="input" value="{client} ({client_email})" /></div>
        </div>
        <div class="row" style="margin-top:10px">
          <div class="col"><label class="label">Attendee password</label><input class="input" value="cb-attend-4291" /></div>
          <div class="col"><label class="label">Moderator password</label><input class="input" value="cb-mod-8830" /></div>
        </div>
        <div style="margin-top:10px"><label class="label">Welcome message</label><input class="input" value="Welcome to your CleanBite consultation. Your dietitian will admit you shortly." /></div>
        <div class="small" style="margin-top:10px">Recording: off by default (pilot). Use synthetic data only.</div>
      </div>
      <div class="mfoot"><span class="btn btn-secondary">Cancel</span><span class="btn btn-primary" tabindex="0" data-tip="Create the meeting and generate role join links">Create Meeting</span></div>
    </div>
  </div>
</div>
{highlight(885,548,132,40,'click Create Meeting')}
{cursor(955,578)}
'''
screens.append(screen('cb-6-wizard','6. Wizard: create meeting options','Modal is open with synthetic meeting details. Cursor is on Create Meeting.',body,'State: meeting wizard filled with CleanBite names, emails, passwords and welcome text. Recording is off by default.'))

# 7 invitations
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search appointments...</div><div class="right"><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side"><div class="group">CleanBite</div><div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item active">Appointments</div></div>
    <div class="main">
      <div class="breadcrumb">Appointments / {client} / Online Meeting</div>
      <h3 class="page-title">Meeting created: {appt_title}</h3>
      <div class="banner">BigBlueButton room created. Invitation email queued for {client_email} (synthetic).</div>
      <div class="card">
        <h4>Join links (role specific)</h4>
        <div class="label">Moderator link (dietitian)</div>
        <div class="linkbox">{join_mod}</div>
        <div class="label">Attendee link (client)</div>
        <div class="linkbox">{join_att} <span style="float:right" class="btn btn-light" tabindex="0" data-tip="Copy the attendee join link">Copy link</span></div>
        <div class="small">Links are for this appointment only. Synthetic example.</div>
      </div>
      <div class="card">
        <h4>Meeting details</h4>
        <div class="row"><div class="col"><div class="label">Status</div><span class="badge badge-green">Ready</span></div><div class="col"><div class="label">Recording</div><span class="badge badge-amber">Off</span></div><div class="col"><div class="label">Time</div>{appt}</div></div>
      </div>
    </div>
  </div>
</div>
{highlight(1005,432,96,36,'copy link')}
{cursor(1050,458)}
'''
screens.append(screen('cb-7-invitations','7. Meeting created: invitation links','Meeting is created. Cursor is on Copy link for the attendee invite.',body,'State change after create: room ready, join links shown by role, email queued confirmation.'))

# 8 email
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search...</div><div class="right"><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side"><div class="group">CleanBite</div><div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item active">Appointments</div></div>
    <div class="main">
      <div class="breadcrumb">Appointments / {client} / Email preview</div>
      <h3 class="page-title">Invitation email (preview)</h3>
      <div class="email">
        <div class="ehead">
          <div><strong>From:</strong> CleanBite Care Team &lt;care@cleanbite.example.test&gt;</div>
          <div><strong>To:</strong> {client} &lt;{client_email}&gt;</div>
          <div><strong>Subject:</strong> Your CleanBite consultation link ({appt})</div>
        </div>
        <div class="ebody">
          <p>Hi {client.split()[0]},</p>
          <p>Your CleanBite dietitian consultation is booked for <strong>{appt}</strong>.</p>
          <p>Use the button below to join when it is time.</p>
          <p><span class="join-btn" tabindex="0" data-tip="Join the consultation at the booked time (synthetic demo)">Join consultation</span></p>
          <p class="small">If you need help, reply to this email. This is a synthetic demo message.</p>
          <p style="margin-top:22px;color:#5f6f65">CleanBite<br/><span class="small">Culturally sensitive dietetic care</span></p>
        </div>
      </div>
    </div>
  </div>
</div>
{highlight(322,430,170,46,'join button')}
{cursor(420,462)}
'''
screens.append(screen('cb-8-email','8. Client email invite (preview)','Client receives a CleanBite branded join email (synthetic).',body,'State: email preview showing CleanBite sender, appointment time, and Join consultation button.'))

# 9 live session
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Live consultation</div><div class="right"><span class="badge badge-green">Live</span><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body" style="display:block;padding:18px;background:#eef3ea">
    <div class="meeting">
      <div class="meet-top"><div class="meet-title">CleanBite consultation: {client} (synthetic)</div><div class="meet-pill">Recording off</div></div>
      <div class="tiles">
        <div class="tile"><div class="big">AO</div><div class="who">{dietitian} (moderator)</div></div>
        <div class="sidecol">
          <div class="tile smallt"><div class="big" style="font-size:34px">JM</div><div class="who">{client} (attendee)</div></div>
          <div class="tile smallt" style="background:#f7faf4;color:#33483d;align-items:flex-start;justify-content:flex-start;padding:12px">
            <div style="font-size:12px;width:100%">
              <div style="font-weight:700;color:#2f5a16;margin-bottom:8px">Shared notes (synthetic)</div>
              <div>- Goal: {goal}</div>
              <div>- Prefers evening meals</div>
              <div>- Agreed next step: follow-up plan</div>
            </div>
          </div>
        </div>
      </div>
      <div class="meet-controls">
        <div class="ctrl">Mic</div><div class="ctrl">Cam</div><div class="ctrl">Share</div><div class="ctrl">Notes</div><div class="ctrl red">End</div>
      </div>
    </div>
  </div>
</div>
{highlight(742,620,42,42,'end meeting')}
{cursor(762,650)}
'''
screens.append(screen('cb-9-live','9. Live BBB consultation (CleanBite branded room context)','Dietitian and client are in the live room (synthetic). Cursor is on End.',body,'State: live session view with moderator/attendee labels and shared notes. Recording is off.'))

# 10 follow up
body = f'''
<div class="app">
  <div class="app-top"><img class="logo" src="{logo}" alt="CleanBite logo"><div class="appname">CleanBite Workspace</div><div class="search">Search...</div><div class="right"><span>{dietitian}</span><div class="avatar">AO</div></div></div>
  <div class="app-body">
    <div class="side"><div class="group">CleanBite</div><div class="item">Dashboard</div><div class="item">Waitlist</div><div class="item">Contacts</div><div class="item active">Appointments</div></div>
    <div class="main">
      <div class="breadcrumb">Appointments / {client} / Follow-up</div>
      <h3 class="page-title">Consultation follow-up (synthetic)</h3>
      <div class="banner">Meeting ended. Appointment marked as completed. No clinical record written automatically.</div>
      <div class="card">
        <div class="row">
          <div class="col"><div class="label">Appointment status</div><span class="badge badge-green">Completed</span></div>
          <div class="col"><div class="label">Attendance</div><span class="badge badge-green">Client attended</span></div>
          <div class="col"><div class="label">Next action</div><span class="badge badge-blue">Send follow-up plan</span></div>
        </div>
      </div>
      <div class="card note-panel">
        <h4>Dietitian follow-up note (human entered)</h4>
        <label class="label">Summary (synthetic)</label>
        <textarea class="input">Discussed Type 2 diabetes support goals. Agreed simple meal routine and follow-up appointment. Client confirmed preferred evening check-ins.</textarea>
        <div style="margin-top:12px;display:flex;gap:10px"><span class="btn btn-primary" tabindex="0" data-tip="Save the dietitian follow-up note (synthetic demo)">Save note</span><span class="btn btn-secondary">Back to appointments</span></div>
        <p class="small" style="margin-top:10px">Synthetic data only. Human review required before any real record use.</p>
      </div>
    </div>
  </div>
</div>
{highlight(292,585,100,38,'save note')}
{cursor(340,614)}
'''
screens.append(screen('cb-10-followup','10. Post-session follow-up in Odoo','After meeting ends, dietitian records follow-up note manually (synthetic).',body,'State: appointment completed, attendance captured, human-entered follow-up note ready to save.'))

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>CleanBite BBB UI Flow (Synthetic)</title>
<style>{base_css}</style>
</head>
<body>
  <div class="topbar">
    <img src="{logo}" alt="CleanBite logo"/>
    <div class="brand">CleanBite BBB consultation flow (synthetic demo)</div>
    <div class="tag">Generic OpenEduCat flow shown in companion doc first</div>
  </div>
  <div class="page">
    <div class="intro">
      <h1>CleanBite version: Odoo + BigBlueButton UI flow</h1>
      <p><span class="pill">Synthetic data only</span><span class="pill">No real patient data</span><span class="pill">Branding from CleanBite brand kit</span></p>
      <p>This mock shows how the OpenEduCat BBB flow can look when adapted for CleanBite. It uses fake names, fake contact details, fake appointment data, and a fake BBB server URL. It is for product/demo planning only.</p>
      <p><strong>Synthetic people:</strong> Dietitian: {dietitian} (synthetic). Client: {client} ({client_email}, {client_phone}). Goal from Jotform-style waitlist: {goal}.</p>
    </div>
    {''.join(screens)}
  </div>
</body>
</html>'''
out.write_text(html, encoding='utf-8')
print('wrote', out)
print('screens', len(screens))
