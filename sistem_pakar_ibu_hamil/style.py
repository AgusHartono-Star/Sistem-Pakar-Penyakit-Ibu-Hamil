"""Gaya tampilan (CSS) bertema biru langit seperti poster referensi."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,600;0,700;0,800;1,500;1,600&display=swap');
.stApp{background:linear-gradient(180deg,#a9d3f7 0%,#d9ecfd 38%,#f2f9ff 100%);background-attachment:fixed}
[data-testid="stHeader"]{background:transparent}
footer,#MainMenu{visibility:hidden}
.block-container{max-width:880px;padding-top:2rem;padding-bottom:3rem}
.sp,.sp *{font-family:'Poppins',sans-serif}
.sp{color:#12306B}
.hero{background:linear-gradient(135deg,#1E4DB7,#2F7BE8);border-radius:26px;padding:26px 28px 0;display:flex;align-items:flex-end;gap:10px;box-shadow:0 10px 26px rgba(30,77,183,.28);overflow:hidden;flex-wrap:wrap}
.hero-text{flex:1 1 320px;padding-bottom:28px;color:#fff}
.chip{display:inline-block;background:rgba(255,255,255,.16);border:1.5px dashed rgba(255,255,255,.75);color:#fff;border-radius:999px;padding:3px 12px;font-size:12px;font-weight:600;margin:0 6px 8px 0}
.hero-title{font-size:40px;line-height:1.05;font-weight:800;color:#fff;letter-spacing:.4px;text-shadow:0 3px 0 rgba(10,40,110,.35);margin:4px 0 10px}
.hero-sub{font-size:14px;line-height:1.55;color:#eaf3ff}
.hero img{height:240px;display:block;flex:0 0 auto;margin:0 auto}
.label{display:inline-block;background:#1E4DB7;color:#fff;font-style:italic;font-weight:700;font-size:22px;padding:6px 22px;border:2.5px dashed #fff;outline:3px solid #1E4DB7;border-radius:6px;margin:26px 0 12px}
.para{font-style:italic;font-size:15px;line-height:1.65;text-align:justify;color:#12306B}
.sec-title{font-weight:800;font-size:30px;color:#12306B;margin:28px 0 6px;letter-spacing:.3px}
.feat{display:flex;gap:14px;align-items:center;margin:14px 0}
.ico{width:62px;height:62px;flex:0 0 62px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;box-shadow:0 4px 10px rgba(0,0,0,.2)}
.feat b{font-size:17px;display:block;color:#12306B}
.feat span{font-size:14px;color:#1c3f86}
.intro-flex{display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.intro-flex .para{flex:1 1 300px}
.pic{width:190px;border-radius:20px;background:#fff;padding:6px;box-shadow:0 6px 16px rgba(30,77,183,.22);display:block;margin:0 auto}
.who{display:flex;gap:12px;flex-wrap:wrap;margin-top:12px}
.who div{flex:1 1 230px;background:#1E4DB7;color:#fff;border:3px dashed #fff;outline:3px solid #1E4DB7;border-radius:10px;padding:14px 16px;font-size:13px;line-height:1.5}
.who b{display:block;font-size:17px;margin-bottom:4px;letter-spacing:.5px}
.cta{text-align:center;font-weight:800;font-size:24px;color:#1E4DB7;margin:30px 0 8px}
.topbar{display:flex;align-items:center;gap:12px;background:#fff;border-radius:18px;padding:10px 16px;box-shadow:0 4px 12px rgba(30,77,183,.14);margin-bottom:8px}
.topbar img{width:44px;height:44px;border-radius:50%;object-fit:cover;object-position:top;background:#cfe3fb}
.topbar b{font-size:16px;color:#12306B;display:block;line-height:1.2}
.topbar span{font-size:12px;color:#3d62ad}
.stepper{display:flex;align-items:center;justify-content:center;margin:14px 0 4px}
.dot{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:14px;border:3px solid #1E4DB7;background:#fff;color:#1E4DB7}
.dot.done{background:#1E4DB7;color:#fff}
.dot.now{background:#F29A2E;border-color:#F29A2E;color:#fff;box-shadow:0 0 0 5px rgba(242,154,46,.3)}
.line{width:30px;height:4px;background:#9cc3f0}
.line.done{background:#1E4DB7}
.steptitle{text-align:center;font-weight:800;font-size:22px;color:#12306B;margin:8px 0 2px}
.stepcap{text-align:center;font-size:13px;color:#3d62ad;margin-bottom:10px}
[class*="st-key-q_"]{background:#fff;border:2.5px dashed #1E4DB7;border-radius:18px;padding:16px 22px 10px;margin-bottom:12px;box-shadow:0 4px 12px rgba(30,77,183,.12)}
.qnum{display:inline-block;background:#1E4DB7;color:#fff;border-radius:999px;font-size:12px;font-weight:700;padding:2px 12px;margin-bottom:6px}
.qtext{font-weight:700;font-size:16px;color:#12306B;line-height:1.4;margin-bottom:4px}
[data-testid="stBaseButton-primary"]{background:#F29A2E;border:none;color:#fff;font-weight:700;border-radius:12px;padding:.55rem 1.4rem;box-shadow:0 4px 0 #c97a14}
[data-testid="stBaseButton-primary"]:hover{background:#f5a944;color:#fff}
[data-testid="stBaseButton-secondary"]{background:#fff;border:2px solid #1E4DB7;color:#1E4DB7;font-weight:600;border-radius:12px}
.result{background:linear-gradient(135deg,#1E4DB7,#2F7BE8);color:#fff;border-radius:24px;padding:24px 26px;display:flex;gap:18px;align-items:center;flex-wrap:wrap;box-shadow:0 10px 26px rgba(30,77,183,.28)}
.result-text{flex:1 1 300px}
.result .small{font-size:13px;letter-spacing:1px;text-transform:uppercase;color:#cfe3ff;font-weight:600}
.result .name{font-size:30px;font-weight:800;line-height:1.1;color:#fff;margin:2px 0 6px}
.result .pct{font-size:56px;font-weight:800;color:#FFD38A;line-height:1}
.badge{display:inline-block;background:#F29A2E;color:#fff;font-weight:700;border-radius:999px;padding:3px 14px;font-size:13px;margin-left:8px;vertical-align:middle}
.result img{width:150px;border-radius:18px;background:#fff;padding:5px;display:block;margin:0 auto}
.card{background:#fff;border-radius:18px;padding:16px 22px;margin:14px 0;border:2.5px dashed #1E4DB7;color:#12306B;font-size:15px;line-height:1.6}
.card b.h{display:block;color:#1E4DB7;font-size:17px;margin-bottom:2px}
.bar-row{margin:12px 0}
.bar-label{display:flex;justify-content:space-between;font-weight:600;font-size:14px;margin-bottom:3px}
.bar{height:14px;border-radius:99px;background:#d9e8fa;overflow:hidden}
.bar>i{display:block;height:100%;border-radius:99px;background:#2F7BE8}
.bar.top>i{background:#F29A2E}
.note{text-align:center;font-size:12px;color:#3d62ad;margin-top:10px}
.card code{background:#e8f1fd;color:#1E4DB7;padding:2px 7px;border-radius:6px;font-size:13px}
.stApp h1,.stApp h2,.stApp h3{color:#12306B}
button[data-baseweb="tab"]{background:rgba(255,255,255,.78)!important;border-radius:12px 12px 0 0;padding:8px 18px;margin-right:6px;opacity:1}
button[data-baseweb="tab"][aria-selected="true"]{background:#fff!important}
button[data-baseweb="tab"] p{font-weight:700}
button[data-baseweb="tab"][aria-selected="false"] p{color:#12306B!important}
button[data-baseweb="tab"][aria-selected="true"] p{color:#1E4DB7!important}
[data-baseweb="tab-highlight"]{background-color:#1E4DB7!important;height:3px}
[data-baseweb="tab-border"]{background-color:#9cc3f0!important}
[data-baseweb="slider"] [role="slider"]{background-color:#1E4DB7!important;border-color:#1E4DB7!important}
[data-testid="stSliderThumbValue"]{color:#1E4DB7!important;font-weight:700}
</style>
"""
