from pathlib import Path

out = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\cleanbite-bbb-ui-mock\openeducat-style.html")
out.parent.mkdir(parents=True, exist_ok=True)
logo = "assets/main-logo.png"

dietitian = "Amina Okafor"
client = "Jordan Mensah"
client_email = "jordan.mensah@example.test"
goal = "Type 2 diabetes support"
appt = "Tue 22 Dec 2026, 10:00-10:45 (UK)"
appt_title = "Initial dietitian consultation (synthetic)"

cursor_svg = '''<svg width="28" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 2L3 20L8 15L12 22L15 20.5L11 13.5L18 13.5L3 2Z" fill="#111" stroke="white" stroke-width="1.5"/></svg>'''
def cursor(x,y): return f'<div class="cursor" style="left:{x}px;top:{y}px">{cursor_svg}</div>'
def highlight(x,y,w,h,label=""):
    lab = f'<div class="hl-label" style="left:{x}px;top:{y-22}px">{label}</div>' if label else ''
    return f'<div class="hl" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>{lab}'

css = r'''
*{box-sizing:border-box} body{margin:0;background:#d9d9d9;font-family:"Segoe UI",Arial,sans-serif;color:#4c4c4c}
.top{background:#71639e;color:#fff;height:46px;display:flex;align-items:center;padding:0 12px;font-size:14px}
.top .menu{font-size:20px;margin-right:14px;opacity:.9}
.top .app{font-weight:600;margin-right:20px}
.top .nav span{margin-right:16px;opacity:.95}
.top .right{margin-left:auto;display:flex;gap:14px;align-items:center}
.top .avatar{width:28px;height:28px;background:#b0d163;color:#263b22;border-radius:3px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:11px}
.sub{background:#f8f8f8;border-bottom:1px solid #d8d8d8;padding:8px 14px;display:flex;align-items:center;gap:10px}
.btn{background:#fff;border:1px solid #c8c8c8;padding:5px 10px;border-radius:3px;font-size:13px;color:#4c4c4c}
.btn.primary{background:#017e84;border-color:#017e84;color:#fff}
.breadcrumb{margin-left:10px;color:#666;font-size:13px}
.sheet{max-width:1180px;margin:16px auto;background:#fff;border:1px solid #d3d3d3;min-height:620px;padding:20px 24px;position:relative}
h1{font-size:28px;margin:0 0 14px 0;font-weight:500;color:#444}
h2{font-size:20px;margin:18px 0 10px 0;font-weight:500;color:#444}
.label{font-size:13px;font-weight:600;color:#666;margin-bottom:4px}
.field{margin-bottom:14px}
.input{width:100%;border:1px solid #ccc;border-radius:0;padding:7px 8px;font-size:13px;background:#fff}
.input.focus{border-color:#71639e;box-shadow:inset 0 0 0 1px #71639e}
.row{display:flex;gap:28px}.col{flex:1}
.block{margin:18px 0;padding:14px 0;border-top:1px solid #e5e5e5}
.small{font-size:12px;color:#777}
.statusbar{display:flex;gap:0;margin-left:auto}
.statusbar span{padding:6px 12px;border-left:1px solid #ddd;font-size:12px;color:#777;background:#fafafa}
.statusbar span.active{color:#017e84;font-weight:700;background:#f0fbfb}
table.list{width:100%;border-collapse:collapse;font-size:13px}
table.list th{background:#f8f8f8;border-bottom:1px solid #d8d8d8;padding:8px;text-align:left;color:#666}
table.list td{padding:9px 8px;border-bottom:1px solid #eee}
.form-title{font-size:24px;color:#666;margin:8px 0 18px}
.smart{display:flex;justify-content:flex-end;gap:8px;margin-bottom:10px}
.smart .sbtn{border:1px solid #ddd;background:#fff;padding:8px 12px;font-size:12px;color:#555}
.modal-bg{position:absolute;inset:0;background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center}
.modal{width:760px;background:#fff;border:1px solid #999;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.mhead{padding:12px 16px;border-bottom:1px solid #ddd;font-size:20px;color:#555}
.mbody{padding:16px}.mfoot{padding:12px 16px;border-top:1px solid #ddd;display:flex;gap:8px}
.cb-brand{display:flex;align-items:center;gap:8px;margin-right:18px}
.cb-brand img{height:26px;background:#fff;border-radius:3px;padding:2px 4px}
.cb-brand span{font-weight:700;color:#fff}
.screen{margin:24px auto;max-width:1260px}
.meta{margin:10px 4px;color:#333}
.meta h3{margin:0 0 4px 0;font-size:20px;color:#263b22}
.meta p{margin:0;font-size:13px;color:#555}
.wrap{position:relative}
.cursor{position:absolute;z-index:30;pointer-events:none;filter:drop-shadow(0 2px 2px rgba(0,0,0,.35))}
.hl{position:absolute;border:3px solid #ff3b30;z-index:20;box-shadow:0 0 0 3px rgba(255,59,48,.12);pointer-events:none}
.hl-label{position:absolute;z-index:21;background:#ff3b30;color:#fff;font-size:11px;font-weight:700;padding:2px 6px;border-radius:4px}
.note{margin:8px 4px 0 4px;font-size:13px;color:#333}
.banner{background:#e8f6e8;border:1px solid #b9d9b9;color:#2f5a16;padding:8px 12px;margin-bottom:12px;font-size:13px}
'''

def screen(num, sid, title, subtitle, body, note):
    return f'''
<div class="screen" id="{sid}">
  <div class="meta"><h3>{num}. {title}</h3><p>{subtitle}</p></div>
  <div class="wrap">{body}</div>
  <p class="note"><strong>What this shows:</strong> {note}</p>
</div>'''

screens=[]

# 1 settings
body = f'''
<div class="top"><div class="menu">☰</div><div class="cb-brand"><img src="{logo}" alt="CleanBite"/><span>CleanBite</span></div><div class="nav"><span>Settings</span><span>Users &amp; Companies</span></div><div class="right"><span>🕒</span><span>💬</span><div class="avatar">AO</div></div></div>
<div class="sub"><span class="btn primary">Save</span><span class="btn">Discard</span><div class="breadcrumb">Settings</div></div>
<div class="sheet">
  <h1>Settings</h1>
  <div class="block">
    <h2>Online Tools Integration</h2>
    <div class="row">
      <div class="col"><div class="field"><div class="label">BigBlueButton Secret Key</div><input class="input" value="••••••••••••••••"/></div></div>
      <div class="col"><div class="field"><div class="label">BigBlueButton URL</div><input class="input focus" value="https://meet.cleanbite.example.test/bigbluebutton/"/></div></div>
    </div>
    <div class="small">CleanBite video consultations (synthetic demo). Admin only.</div>
  </div>
</div>
{highlight(790,245,420,34,'active field')}
{cursor(980,272)}
'''
screens.append(screen(1,'oe-1-settings','Settings: BBB URL/secret (Odoo/OpenEduCat-style layout)','CleanBite branded, synthetic server details.',body,'Odoo-style Settings form with Online Tools Integration fields. Cursor on BBB URL.'))

# 2 appointment list
body = f'''
<div class="top"><div class="menu">☰</div><div class="cb-brand"><img src="{logo}" alt="CleanBite"/><span>CleanBite</span></div><div class="nav"><span>Dashboard</span><span>Appointments</span><span>Contacts</span></div><div class="right"><span>🕒</span><span>💬</span><div class="avatar">AO</div></div></div>
<div class="sub"><span class="btn primary">New</span><div class="breadcrumb">Appointments</div></div>
<div class="sheet">
  <h1>Appointments</h1>
  <table class="list">
    <tr><th>Time</th><th>Client</th><th>Email</th><th>Primary health goal</th><th>Dietitian</th><th>Status</th></tr>
    <tr style="background:#f3f8ef"><td>{appt}</td><td>{client}</td><td>{client_email}</td><td>{goal}</td><td>{dietitian}</td><td>Booked</td></tr>
    <tr><td>Tue 22 Dec 2026, 12:00-12:30</td><td>Samira Bello</td><td>samira.bello@example.test</td><td>Weight management support</td><td>{dietitian}</td><td>Confirmed</td></tr>
  </table>
  <div class="small" style="margin-top:10px">Synthetic demo data only.</div>
</div>
{highlight(70,230,1060,34,'select appointment')}
{cursor(300,255)}
'''
screens.append(screen(2,'oe-2-appointments','Appointments list (Odoo/OpenEduCat-style layout)','Synthetic CleanBite consultation bookings.',body,'Odoo-style list view. Cursor selects Jordan Mensah appointment.'))

# 3 appointment form with create meeting button
body = f'''
<div class="top"><div class="menu">☰</div><div class="cb-brand"><img src="{logo}" alt="CleanBite"/><span>CleanBite</span></div><div class="nav"><span>Dashboard</span><span>Appointments</span><span>Contacts</span></div><div class="right"><span>🕒</span><span>💬</span><div class="avatar">AO</div></div></div>
<div class="sub"><span class="btn primary">Edit</span><span class="btn">Create</span><div class="breadcrumb">Appointments / {client}</div><div class="statusbar"><span>Draft</span><span class="active">Booked</span><span>Completed</span></div></div>
<div class="sheet">
  <div class="smart"><span class="sbtn">Online Meetings</span></div>
  <div class="form-title">{appt_title}</div>
  <div class="row">
    <div class="col"><div class="field"><div class="label">Client</div><div>{client}</div></div><div class="field"><div class="label">Email</div><div>{client_email}</div></div><div class="field"><div class="label">Primary health goal</div><div>{goal}</div></div></div>
    <div class="col"><div class="field"><div class="label">Dietitian</div><div>{dietitian}</div></div><div class="field"><div class="label">Start</div><div>{appt}</div></div><div class="field"><div class="label">Meeting</div><div class="small">No room created yet</div></div></div>
  </div>
  <div style="margin-top:18px"><span class="btn primary">Create BigBlueButton Meeting</span></div>
</div>
{highlight(70,430,220,34,'create meeting')}
{cursor(190,456)}
'''
screens.append(screen(3,'oe-3-create','Appointment form: create BBB meeting (Odoo/OpenEduCat-style layout)','Synthetic appointment; cursor on Create BigBlueButton Meeting.',body,'Odoo-style form view with smart button area and Create BigBlueButton Meeting action.'))

# 4 wizard
body = f'''
<div class="top"><div class="menu">☰</div><div class="cb-brand"><img src="{logo}" alt="CleanBite"/><span>CleanBite</span></div><div class="nav"><span>Dashboard</span><span>Appointments</span><span>Contacts</span></div><div class="right"><span>🕒</span><span>💬</span><div class="avatar">AO</div></div></div>
<div class="sub"><span class="btn primary">Edit</span><div class="breadcrumb">Appointments / {client}</div></div>
<div class="sheet" style="min-height:620px">
  <div class="form-title">{appt_title}</div>
  <div class="modal-bg">
    <div class="modal">
      <div class="mhead">Create BigBlueButton Meeting</div>
      <div class="mbody">
        <div class="row">
          <div class="col"><div class="field"><div class="label">Invite via Email</div><input class="input" value="Yes"/></div><div class="field"><div class="label">Attendee Password</div><input class="input" value="cb-attend-4291"/></div></div>
          <div class="col"><div class="field"><div class="label">Moderator Password</div><input class="input" value="cb-mod-8830"/></div><div class="field"><div class="label">Welcome String</div><input class="input" value="Welcome to your CleanBite consultation. Your dietitian will admit you shortly."/></div></div>
        </div>
        <div class="small">Synthetic demo. Recording off by default.</div>
      </div>
      <div class="mfoot"><span class="btn primary">Create Meeting</span><span class="btn">Cancel</span></div>
    </div>
  </div>
</div>
{highlight(548,500,118,34,'create meeting')}
{cursor(610,526)}
'''
screens.append(screen(4,'oe-4-wizard','Create meeting wizard (Odoo/OpenEduCat-style layout)','Synthetic wizard values; cursor on Create Meeting.',body,'Odoo-style modal wizard matching the OpenEduCat BBB flow (invite/password/welcome).'))

# 5 invitations + follow-up
body = f'''
<div class="top"><div class="menu">☰</div><div class="cb-brand"><img src="{logo}" alt="CleanBite"/><span>CleanBite</span></div><div class="nav"><span>Dashboard</span><span>Appointments</span><span>Contacts</span></div><div class="right"><span>🕒</span><span>💬</span><div class="avatar">AO</div></div></div>
<div class="sub"><span class="btn">Edit</span><div class="breadcrumb">Appointments / {client} / Online Meeting</div><div class="statusbar"><span>Draft</span><span>Booked</span><span class="active">Completed</span></div></div>
<div class="sheet">
  <div class="banner">Meeting created. Invitation email queued to {client_email} (synthetic). Appointment completed after call.</div>
  <div class="form-title">{appt_title}</div>
  <h2>Invitations</h2>
  <table class="list">
    <tr><th>Role</th><th>Name</th><th>Join link</th></tr>
    <tr><td>Moderator</td><td>{dietitian}</td><td>https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=moderator</td></tr>
    <tr><td>Attendee</td><td>{client}</td><td>https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=attendee</td></tr>
  </table>
  <h2>Follow-up note (human entered, synthetic)</h2>
  <div class="field"><input class="input" value="Discussed Type 2 diabetes support goals. Agreed simple meal routine and follow-up appointment."/></div>
  <div style="margin-top:10px"><span class="btn primary">Save</span></div>
</div>
{highlight(72,520,56,34,'save note')}
{cursor(98,548)}
'''
screens.append(screen(5,'oe-5-followup','Invitations and follow-up (Odoo/OpenEduCat-style layout)','Meeting created then completed; manual synthetic follow-up note.',body,'Odoo-style form/list details showing invitation links and a manual follow-up note save action.'))

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CleanBite BBB Flow - Odoo/OpenEduCat-style mock (synthetic)</title>
<style>{css}</style></head>
<body>
<div style="background:#263b22;color:#fff;padding:14px 18px;font-family:Segoe UI,Arial,sans-serif">
  <strong>CleanBite BBB flow (Odoo/OpenEduCat-style layout, synthetic data)</strong>
  <div style="font-size:12px;opacity:.9;margin-top:4px">Prototype reference only. Layout/style follows Odoo/OpenEduCat backend patterns; branded for CleanBite with fake data.</div>
</div>
<div style="max-width:1260px;margin:0 auto;padding:10px 16px 30px 16px">
{''.join(screens)}
</div>
</body></html>'''
out.write_text(html, encoding='utf-8')
print('wrote', out)
print('screens', len(screens))
