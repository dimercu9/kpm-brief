import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(ROOT, "data", "editions.json")) as f:
    data = json.load(f)

editions_json = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("</", "<\\/")

html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>The Platform Components Retail Media Minute</title>
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0D1B2A;--amber:#F5A623;--paper:#F7F4EE;--slate:#8A9BB0;--ink:#1C2B3A;--rule:#D6D0C4;
--sf:#0176D3;--id:#0A7E45;--hr:#6B3FA0;--agy:#D97706}
body{background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;font-size:14px;line-height:1.6}

/* ARCHIVE */
.ap{min-height:100vh;background:var(--navy)}
.ah{max-width:960px;margin:0 auto;padding:60px 24px 44px}
.aey{font-family:"Courier New",monospace;font-size:10px;font-weight:600;letter-spacing:.2em;color:var(--amber);text-transform:uppercase;margin-bottom:12px}
.at{font-family:Georgia,serif;font-size:clamp(36px,7vw,68px);color:#fff;line-height:1;letter-spacing:-.03em}
.at em{color:var(--amber);font-style:italic}
.asub{font-family:"Courier New",monospace;font-size:11px;color:var(--slate);line-height:1.8;margin-top:16px}
.abadge{display:inline-block;font-family:"Courier New",monospace;font-size:10px;font-weight:700;letter-spacing:.12em;background:rgba(245,166,35,.15);color:var(--amber);padding:4px 10px;margin-top:14px;border:1px solid rgba(245,166,35,.3)}
.abtn{font-family:"Courier New",monospace;font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;background:var(--amber);color:var(--navy);border:none;padding:11px 22px;cursor:pointer;margin-top:26px}
.adiv{border-top:1px solid rgba(255,255,255,.08);margin-top:40px}
.alist{max-width:960px;margin:0 auto;padding:36px 24px 70px}
.albl{font-family:"Courier New",monospace;font-size:10px;font-weight:600;letter-spacing:.16em;color:var(--slate);text-transform:uppercase;margin-bottom:20px;display:flex;align-items:center;gap:12px}
.albl::after{content:"";flex:1;height:1px;background:rgba(255,255,255,.08)}

/* Expanded weekly tiles */
.etile{display:block;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);padding:22px 24px;cursor:pointer;text-decoration:none;margin-bottom:10px;transition:background .15s,border-color .15s}
.etile:hover{background:rgba(255,255,255,.07);border-color:rgba(245,166,35,.3)}
.etile-top{display:flex;justify-content:space-between;align-items:flex-start;gap:14px;flex-wrap:wrap;margin-bottom:12px}
.etile-date{font-family:Georgia,serif;font-size:21px;color:#F7F4EE;letter-spacing:-.01em;margin-bottom:3px}
.etile-week{font-family:"Courier New",monospace;font-size:11px;color:var(--amber);letter-spacing:.1em;font-weight:600}
.etile-count{font-family:"Courier New",monospace;font-size:10px;color:var(--slate);letter-spacing:.06em;white-space:nowrap}
.etile-teaser{font-family:Georgia,serif;font-size:14px;font-style:italic;color:#B8C4D0;line-height:1.5;padding:12px 0 0;border-top:1px solid rgba(255,255,255,.07);margin-top:4px}
.etile-tracks{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}
.ttag{font-family:"Courier New",monospace;font-size:9px;font-weight:700;letter-spacing:.08em;padding:3px 8px;border-radius:2px}
.tt-r{background:rgba(224,62,45,.15);color:#FF8A7A}
.tt-a{background:rgba(217,119,6,.15);color:#FBBF60}
.tt-s{background:rgba(1,118,211,.15);color:#5AB4F7}
.tt-i{background:rgba(10,126,69,.15);color:#4DC98A}
.tt-h{background:rgba(107,63,160,.15);color:#C4A0F5}
.afoot{border-top:1px solid rgba(255,255,255,.06);padding:22px 24px;text-align:center;font-family:"Courier New",monospace;font-size:10px;color:#4B5563;letter-spacing:.06em}

/* EDITION */
.ep{min-height:100vh;background:var(--paper);display:none}
.emh{background:var(--navy)}
.ein{max-width:960px;margin:0 auto;padding:26px 24px 0}
.bbtn{font-family:"Courier New",monospace;font-size:10px;color:var(--slate);background:none;border:1px solid rgba(255,255,255,.15);padding:5px 14px;cursor:pointer;margin-bottom:18px;letter-spacing:.08em}
.bbtn:hover{color:#fff}
.eey{font-family:"Courier New",monospace;font-size:10px;font-weight:600;letter-spacing:.18em;color:var(--amber);text-transform:uppercase;margin-bottom:8px}
.ett{font-family:Georgia,serif;font-size:clamp(28px,5vw,44px);color:#fff;line-height:1.05;letter-spacing:-.02em}
.ett em{color:var(--amber);font-style:italic}
.emeta{display:flex;align-items:flex-end;justify-content:space-between;margin-top:20px;padding-top:16px;border-top:1px solid rgba(255,255,255,.08);flex-wrap:wrap;gap:12px}
.ebyl{font-family:"Courier New",monospace;font-size:11px;color:var(--slate);line-height:1.7}
.ebyl strong{color:rgba(255,255,255,.75)}
.edb{text-align:right}
.edt{font-family:Georgia,serif;font-size:16px;color:#fff}
.eed{font-family:"Courier New",monospace;font-size:10px;color:var(--slate);letter-spacing:.1em;margin-top:3px}
.eweek{display:inline-block;font-family:"Courier New",monospace;font-size:10px;font-weight:700;letter-spacing:.1em;background:var(--amber);color:var(--navy);padding:4px 11px;margin-top:8px}

/* Week in Review */
.wir{background:#132433;border-bottom:3px solid var(--amber)}
.wir-in{max-width:960px;margin:0 auto;padding:24px}
.wir-lbl{font-family:"Courier New",monospace;font-size:10px;font-weight:700;letter-spacing:.16em;color:var(--amber);text-transform:uppercase;margin-bottom:10px}
.wir-txt{font-family:Georgia,serif;font-size:15px;line-height:1.75;color:#D8E0E8}

/* Track nav */
.tnav{border-top:1px solid rgba(255,255,255,.07)}
.tnin{max-width:960px;margin:0 auto;padding:0 24px;display:flex;overflow-x:auto}
.tnin a{font-family:"Courier New",monospace;font-size:10px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;padding:11px 15px;color:var(--slate);border-bottom:2px solid transparent;white-space:nowrap;cursor:pointer}
.n1{border-color:var(--amber)!important;color:var(--amber)!important}
.n2{border-color:var(--agy)!important;color:#FBBF60!important}
.n3{border-color:var(--sf)!important;color:#5AB4F7!important}
.n4{border-color:var(--id)!important;color:#4DC98A!important}
.n5{border-color:var(--hr)!important;color:#C4A0F5!important}
.n6{border-color:#00A1E0!important;color:#7FD3F5!important}
.tt-d{background:rgba(0,161,224,.18);color:#7FD3F5}
.spbadge{display:inline-block;font-family:"Courier New",monospace;font-size:9px;font-weight:700;letter-spacing:.12em;background:#00A1E0;color:#fff;padding:3px 8px;margin-left:8px;vertical-align:middle}

/* Ticker */
.tkr{background:var(--amber);padding:7px 0;overflow:hidden;white-space:nowrap}
.tki{display:inline-block;animation:tks 50s linear infinite}
.tkr:hover .tki{animation-play-state:paused}
.ti{display:inline-block;font-family:"Courier New",monospace;font-size:11px;font-weight:600;color:var(--navy);padding:0 28px;letter-spacing:.04em}
@keyframes tks{from{transform:translateX(0)}to{transform:translateX(-50%)}}

/* Body */
.ebody{max-width:960px;margin:0 auto;padding:8px 24px 40px}
.tgap{margin-top:48px}
.ban{padding:14px 20px;margin-bottom:2px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px}
.bnt{font-family:Georgia,serif;font-size:18px;color:#fff}
.bns{font-family:"Courier New",monospace;font-size:10px;color:rgba(255,255,255,.45);letter-spacing:.1em;text-transform:uppercase}

/* Cards */
.card{display:grid;grid-template-columns:4px 1fr;margin-bottom:2px;background:#fff;border:1px solid var(--rule);cursor:pointer;transition:border-color .15s}
.card:hover{border-color:var(--slate)}
.card.op{border-color:var(--navy)}
.cst{width:4px}
.cbd{padding:18px 20px}
.ctop{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;margin-bottom:10px;flex-wrap:wrap}
.ctags{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.ctag{font-family:"Courier New",monospace;font-size:10px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;padding:2px 8px;border:1px solid currentColor}
.csrc{font-family:"Courier New",monospace;font-size:10px;color:var(--slate);text-decoration:none;border-bottom:1px dotted var(--slate)}
.csrc:hover{color:var(--ink)}
.cfr{font-family:"Courier New",monospace;font-size:9px;font-weight:600;padding:2px 6px;border-radius:3px}
.fn{background:#E8F5E9;color:#1B5E20}
.fo{background:#FFF8E1;color:#856404}
.csig{display:flex;align-items:center;gap:6px;flex-shrink:0}
.csl{font-family:"Courier New",monospace;font-size:10px;color:var(--slate);letter-spacing:.08em}
.ctks{display:flex;gap:2px}
.ctks span{display:block;width:9px;height:11px}
.csc{font-family:"Courier New",monospace;font-size:10px;font-weight:700}
.ched{font-family:Georgia,serif;font-size:clamp(16px,2.5vw,20px);line-height:1.28;color:var(--navy);margin-bottom:10px;letter-spacing:-.01em}
.cco{display:flex;gap:10px;padding:9px 12px;margin-bottom:4px}
.ccl{font-family:"Courier New",monospace;font-size:10px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;flex-shrink:0;padding-top:1px}
.ccx{font-size:12px;line-height:1.55}
.chint{font-family:"Courier New",monospace;font-size:10px;color:var(--slate);margin-top:10px;letter-spacing:.06em}
.cflag{font-family:"Courier New",monospace;font-size:9px;font-weight:700;padding:2px 6px;border-radius:3px;background:#FDECEC;color:#9B1C1C;letter-spacing:.06em}
.csum.cpts{font-style:normal;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;padding:12px 0 4px 18px}
.cpts li{margin:5px 0}
.wir-top ol{padding-left:22px;margin-bottom:18px;color:#fff;font-family:Georgia,serif;font-size:16px;line-height:1.55}
.wir-top li{margin:6px 0}
.wir-empty{font-family:"Courier New",monospace;font-size:11px;color:var(--slate);margin-top:12px}
.csum{display:none;padding:12px 0 4px;border-top:1px solid var(--rule);margin-top:12px;font-family:Georgia,serif;font-style:italic;font-size:14px;line-height:1.75;color:#2C3E50}
.card.op .csum{display:block}
.card.op .chint{display:none}

/* Watchlist */
.wl{max-width:960px;margin:0 auto 48px;padding:0 24px}
.wl-box{background:#fff;border:2px solid var(--navy)}
.wl-hd{background:var(--navy);padding:12px 20px;font-family:"Courier New",monospace;font-size:11px;font-weight:700;letter-spacing:.14em;color:var(--amber);text-transform:uppercase}
.wl-row{display:flex;gap:16px;padding:11px 20px;border-bottom:1px solid #EFEAE0;align-items:baseline}
.wl-row:last-child{border-bottom:none}
.wl-date{font-family:"Courier New",monospace;font-size:11px;font-weight:700;color:var(--navy);min-width:88px;letter-spacing:.04em}
.wl-item{font-size:13px;color:#3C4A58;line-height:1.5}

.efoot{background:var(--navy);padding:22px 24px;text-align:center;font-family:"Courier New",monospace;font-size:10px;color:var(--slate);letter-spacing:.06em;line-height:1.9}
.efoot strong{color:rgba(255,255,255,.4)}
@media(max-width:640px){.ctop{flex-direction:column}.etile-top{flex-direction:column}}
</style>
</head>
<body>

<script id="data" type="application/json">
EDITIONS_JSON
</script>

<div class="ap" id="ap">
  <div class="ah">
    <div class="aey">The Platform Components</div>
    <h1 class="at">Retail Media<br><em>Minute</em></h1>
    <p class="asub" id="asub"></p>
    <div class="abadge">WEEKLY EDITION &middot; 5 TRACKS</div><br>
    <button class="abtn" onclick="openLatest()">Read Latest &rarr;</button>
  </div>
  <div class="adiv"></div>
  <div class="alist">
    <div class="albl">Edition Archive</div>
    <div id="elist"></div>
  </div>
  <div class="afoot">The Platform Components Retail Media Minute &middot; Mario DiMercurio &middot; Director of Product, Kroger Precision Marketing</div>
</div>

<div class="ep" id="ep">
  <header class="emh">
    <div class="ein">
      <button class="bbtn" onclick="showArchive()">&larr; All Editions</button>
      <div class="eey">The Platform Components &middot; Retail Media Minute</div>
      <h1 class="ett">Retail Media<br><em>Minute</em></h1>
      <div class="emeta">
        <div class="ebyl">Personalized for <strong>Mario DiMercurio</strong><br>Director of Product &middot; Kroger Precision Marketing</div>
        <div class="edb">
          <div class="edt" id="edt"></div>
          <div class="eed" id="eed"></div>
          <div class="eweek" id="eweek"></div>
        </div>
      </div>
    </div>
    <div class="tnav"><div class="tnin">
      <a onclick="jump('td')" class="n6" id="nav-df" style="display:none">Dreamforce Recap</a>
      <a onclick="jump('tr')" class="n1">Retail Media</a>
      <a onclick="jump('ta')" class="n2">Agency &amp; Holdcos</a>
      <a onclick="jump('ts')" class="n3">Salesforce</a>
      <a onclick="jump('ti')" class="n4">Identity</a>
      <a onclick="jump('th')" class="n5">HR &amp; L+D</a>
    </div></div>
  </header>

  <div class="wir" id="wir-block">
    <div class="wir-in">
      <div class="wir-top" id="wir-top"></div>
      <div class="wir-lbl">The Week in Review</div>
      <div class="wir-txt" id="wir-txt"></div>
      <div class="wir-empty" id="wir-empty"></div>
    </div>
  </div>

  <div class="tkr"><div class="tki" id="tki"></div></div>
  <main class="ebody" id="ebody"></main>

  <div class="wl" id="wl-block">
    <div class="wl-box">
      <div class="wl-hd">On the Watchlist</div>
      <div id="wl-rows"></div>
    </div>
  </div>

  <footer class="efoot">
    <strong>The Platform Components Retail Media Minute</strong> &middot; <span id="efdate"></span><br>
    Mario DiMercurio &middot; Director of Product, Kroger Precision Marketing &middot; Weekly
  </footer>
</div>

<script>
var ED = JSON.parse(document.getElementById('data').textContent);
var TC = {
  dreamforce:{label:'Special Section: Dreamforce 2026 Recap',color:'#032D60',id:'td',tag:'tt-d',abbr:'DF'},
  retail:{label:'Retail Media &amp; Commerce',color:'#0D1B2A',id:'tr',tag:'tt-r',abbr:'RETAIL'},
  agency:{label:'Agency &amp; Holding Companies',color:'#D97706',id:'ta',tag:'tt-a',abbr:'AGENCY'},
  sf:    {label:'Salesforce &amp; Sales Tech',   color:'#0176D3',id:'ts',tag:'tt-s',abbr:'SF'},
  iam:   {label:'Access, Identity &amp; Platform',color:'#0A7E45',id:'ti',tag:'tt-i',abbr:'IAM'},
  hr:    {label:'HR Systems &amp; Learning',     color:'#6B3FA0',id:'th',tag:'tt-h',abbr:'HR'}
};
var ORDER = ['dreamforce','retail','agency','sf','iam','hr'];
var FL = {secondary:'SECONDARY SOURCE',excerpt:'EXCERPT ONLY',headline:'HEADLINE ONLY'};

function totalStories(ed){
  var n=0; for(var i=0;i<ORDER.length;i++){ n+=((ed.tracks||{})[ORDER[i]]||[]).length; } return n;
}
function topStory(ed){
  for(var i=0;i<ORDER.length;i++){
    var arr=(ed.tracks||{})[ORDER[i]]||[];
    for(var j=0;j<arr.length;j++){ if(arr[j].score>=9) return arr[j].hed; }
  }
  var r=(ed.tracks||{}).retail||[]; return r.length?r[0].hed:'';
}
function jump(id){var e=document.getElementById(id);if(e)e.scrollIntoView({behavior:'smooth'});}

function buildArchive(){
  document.getElementById('asub').textContent =
    'Intelligence brief for Mario DiMercurio, Director of Product, Kroger Precision Marketing. Published weekly. '+
    ED.length+' edition'+(ED.length!==1?'s':'')+' archived.';
  var el=document.getElementById('elist'); el.innerHTML='';
  for(var i=0;i<ED.length;i++){
    (function(ed){
      var a=document.createElement('a');
      a.className='etile'; a.href='javascript:void(0)';
      a.onclick=function(e){e.preventDefault();openEdition(ed.id);};
      var tags='';
      for(var k=0;k<ORDER.length;k++){
        var cnt=((ed.tracks||{})[ORDER[k]]||[]).length;
        if(cnt>0) tags+='<span class="ttag '+TC[ORDER[k]].tag+'">'+TC[ORDER[k]].abbr+' '+cnt+'</span>';
      }
      var weekLine = ed.weekRange ? '<div class="etile-week">WEEK OF '+ed.weekRange.toUpperCase()+'</div>' : '';
      var teaser = topStory(ed);
      a.innerHTML=
        '<div class="etile-top">'+
          '<div><div class="etile-date">'+ed.date+(ed.special?'<span class="spbadge">'+ed.special.toUpperCase()+'</span>':'')+'</div>'+weekLine+'</div>'+
          '<div class="etile-count">'+totalStories(ed)+' STORIES &rarr;</div>'+
        '</div>'+
        (teaser?'<div class="etile-teaser">'+teaser+'</div>':'')+
        '<div class="etile-tracks">'+tags+'</div>';
      el.appendChild(a);
    })(ED[i]);
  }
}

function openLatest(){ openEdition(ED[0].id); }
function showArchive(){
  document.getElementById('ap').style.display='block';
  document.getElementById('ep').style.display='none';
  window.scrollTo(0,0);
}

function openEdition(id){
  var ed=null;
  for(var i=0;i<ED.length;i++){ if(ED[i].id===id){ed=ED[i];break;} }
  if(!ed) return;

  document.getElementById('edt').textContent = ed.date;
  document.getElementById('eed').textContent = totalStories(ed)+' STORIES \\u00B7 '+ORDER.filter(function(k){return ((ed.tracks||{})[k]||[]).length;}).length+' TRACKS';
  document.getElementById('efdate').textContent = ed.date;
  document.getElementById('eweek').textContent = (ed.special? ed.special.toUpperCase()+' \u00B7 ':'')+(ed.weekRange ? 'WEEK OF '+ed.weekRange.toUpperCase() : 'WEEKLY');
  document.getElementById('nav-df').style.display = ((ed.tracks||{}).dreamforce||[]).length ? '' : 'none';

  // Week in Review
  var wirB=document.getElementById('wir-block');
  var tp=document.getElementById('wir-top'), em=document.getElementById('wir-empty');
  tp.innerHTML=(ed.top3&&ed.top3.length)?'<div class="wir-lbl">3 Things to Know</div><ol>'+ed.top3.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ol>':'';
  em.textContent=(ed.empty&&ed.empty.length)?'No fresh items this week: '+ed.empty.join(', '):'';
  document.getElementById('wir-txt').textContent=ed.review||'';
  wirB.style.display=(ed.review||tp.innerHTML)?'block':'none';

  // Ticker
  var items=(ed.ticker||[]).concat(ed.ticker||[]);
  document.getElementById('tki').innerHTML=items.map(function(t){
    return '<span class="ti">'+t+' <span style="opacity:.35">///</span></span>';
  }).join('');

  // Body
  var body=document.getElementById('ebody'); body.innerHTML='';
  var first=true;
  for(var t=0;t<ORDER.length;t++){
    var key=ORDER[t];
    var arts=(ed.tracks||{})[key]||[];
    if(!arts.length) continue;
    var cfg=TC[key];
    var sec=document.createElement('div');
    sec.id=cfg.id;
    if(!first) sec.className='tgap';
    first=false;
    var ban=document.createElement('div');
    ban.className='ban'; ban.style.background=cfg.color;
    ban.innerHTML='<span class="bnt">'+cfg.label+'</span><span class="bns">'+arts.length+' stories</span>';
    sec.appendChild(ban);
    for(var j=0;j<arts.length;j++){
      var a=arts[j];
      var card=document.createElement('div');
      card.className='card';
      (function(c){
        c.onclick=function(){
          c.classList.toggle('op');
          var h=c.querySelector('.chint');
          if(h) h.textContent=c.classList.contains('op')?'\\u25b2 Collapse':'\\u25bc Read full brief';
        };
      })(card);
      var tks='';
      for(var s=0;s<10;s++) tks+='<span style="background:'+(s<a.score?a.sclr:'#E8E4DC')+'"></span>';
      var srcH=a.url
        ? '<a href="'+a.url+'" target="_blank" class="csrc" onclick="event.stopPropagation()">'+a.src+'</a>'
        : '<span style="font-size:10px;color:#8A9BB0;font-family:Courier New,monospace">'+a.src+'</span>';
      card.innerHTML=
        '<div class="cst" style="background:'+a.stripe+'"></div>'+
        '<div class="cbd">'+
          '<div class="ctop">'+
            '<div class="ctags">'+
              '<span class="ctag" style="color:'+a.catClr+';border-color:'+a.catClr+'">'+a.cat+'</span>'+
              srcH+
              '<span class="cfr '+(a.fresh?'fn':'fo')+'">'+(a.fresh?'&#127802;':'&#127825;')+' '+a.date+'</span>'+
              (a.flag&&FL[a.flag]?'<span class="cflag">'+FL[a.flag]+'</span>':'')+
            '</div>'+
            '<div class="csig"><span class="csl">SIGNAL</span><div class="ctks">'+tks+'</div>'+
            '<span class="csc" style="color:'+a.sclr+'">'+a.score+'/10</span></div>'+
          '</div>'+
          '<h3 class="ched">'+a.hed+'</h3>'+
          '<div class="cco" style="background:'+a.cbg+';border-left:3px solid '+a.cbdr+'">'+
            '<span class="ccl" style="color:'+a.clblclr+'">'+a.clbl+'</span>'+
            '<span class="ccx" style="color:'+a.ctxtclr+'">'+a.ctxt+(a.act?'<b style="display:block;margin-top:6px">&#8594; '+a.act+'</b>':'')+'</span>'+
          '</div>'+
          '<div class="chint">\\u25bc Read full brief</div>'+
          (a.pts&&a.pts.length?'<ul class="csum cpts">'+a.pts.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul>':'<p class="csum">'+a.sum+'</p>')+
        '</div>';
      sec.appendChild(card);
    }
    body.appendChild(sec);
  }

  // Watchlist
  var wlB=document.getElementById('wl-block');
  if(ed.watchlist && ed.watchlist.length){
    var rows=document.getElementById('wl-rows'); rows.innerHTML='';
    for(var w=0;w<ed.watchlist.length;w++){
      var it=ed.watchlist[w];
      var r=document.createElement('div');
      r.className='wl-row';
      r.innerHTML='<div class="wl-date">'+it.date+'</div><div class="wl-item">'+it.item+'</div>';
      rows.appendChild(r);
    }
    wlB.style.display='block';
  } else { wlB.style.display='none'; }

  document.getElementById('ap').style.display='none';
  document.getElementById('ep').style.display='block';
  window.scrollTo(0,0);
}

ED.sort(function(a,b){ return b.id.localeCompare(a.id); });
buildArchive();
</script>
</body>
</html>"""

html = html.replace("EDITIONS_JSON", editions_json)
with open(os.path.join(ROOT, "site", "index.html"), "w") as f:
    f.write(html)
with open(os.path.join(ROOT, "site", "version.txt"), "w") as f:
    f.write(data[0]["id"] + "\n")
print("Built site/index.html (" + str(len(data)) + " editions, newest " + data[0]["id"] + ")")
