(function(){'use strict';
var CHAPTERS=[
  {num:'01',name:'Company Foundation',start:1,end:6},
  {num:'02',name:'Revenue & Growth',start:7,end:14},
  {num:'03',name:'Costs & Margins',start:15,end:22},
  {num:'04',name:'Profitability',start:23,end:30},
  {num:'05',name:'Balance Sheet',start:31,end:38},
  {num:'06',name:'Cash Flow',start:39,end:44},
  {num:'07',name:'Valuation & Ratios',start:45,end:50},
  {num:'08',name:'Risk & Outlook',start:51,end:55}
];
var PAGE_TITLES=[
  'Welcome','About WD-40 Company','Company History & Milestones','The WD-40 Brand & Product Portfolio','Global Operations Footprint','Competitive Advantage & Strategy',
  'Revenue Overview','Revenue by Geography: Americas','Revenue by Geography: EMEA','Revenue by Geography: APAC','Revenue Growth Drivers','Constant Currency Analysis','Quarterly Revenue Trends','Revenue Concentration & Risk',
  'Cost of Goods Sold Deep Dive','Gross Margin Analysis','Operating Expenses Overview','SG&A & Advertising Spend','EBITDA & Operating Margin','Operating Leverage Analysis','Quarterly Margin Trends','From Revenue to Operating Income',
  'Net Income Overview','Earnings Per Share (EPS)','Dividend History','Share Buybacks','Return on Equity (ROE)','Return on Invested Capital (ROIC)','Profitability Summary Dashboard','Quarterly Profit Trends',
  'Balance Sheet Overview','Cash & Investments','Accounts Receivable','Inventory Analysis','Total Assets & Growth','Debt & Liabilities','Shareholders\' Equity','Working Capital & Liquidity',
  'Cash Flow Overview','Operating Cash Flow','Free Cash Flow','Capital Expenditures','Cash Conversion Cycle','Cash Allocation Strategy',
  'Valuation Overview','P/E Ratio History','EV/EBITDA Analysis','Dividend Yield & Payout Ratio','Peer Comparison','Intrinsic Value Estimation',
  'Risk Factor Analysis','Foreign Exchange Exposure','Raw Material & Supply Chain','Management & Governance','Strategy & Future Outlook','The Complete Picture'
];
function getPage(){return parseInt(document.body.getAttribute('data-page'))||0}
function padTwo(n){return n<10?'0'+n:''+n}

function renderSidebar(){
  var c=document.getElementById('sidebar-scroll');if(!c)return;
  var p=getPage(),html='';
  CHAPTERS.forEach(function(ch){
    var ex=p>=ch.start&&p<=ch.end;
    html+='<div class="sidebar-chapter'+(ex?'':' chapter-collapsed')+'">';
    html+='<button class="sidebar-chapter-header" onclick="window.toggleChapter(this)">';
    html+='<span class="chapter-number">'+ch.num+'</span><span class="chapter-name">'+ch.name+'</span><span class="chapter-pages">'+ch.start+'–'+ch.end+'</span>';
    html+='<svg class="chapter-chevron" viewBox="0 0 24 24" width="13" height="13"><path d="M8 4l8 8-8 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    html+='</button><div class="sidebar-chapter-pages"><div class="sidebar-chapter-pages-inner">';
    for(var i=ch.start-1;i<ch.end;i++){
      var n=i+1,href=i===0?'index.html':'page-'+padTwo(i)+'.html',a=n===p?' active':'';
      html+='<a class="sidebar-page-link'+a+'" href="'+href+'" data-page="'+n+'"><span class="page-dot"></span><span class="page-num">'+n+'</span><span class="page-title">'+PAGE_TITLES[i]+'</span></a>';
    }
    html+='</div></div></div>';
  });
  c.innerHTML=html;
}

function updateNav(){
  var p=getPage(),c=document.getElementById('page-counter');if(c)c.textContent='Page '+p+' of 55';
  var pl=document.getElementById('prev-page'),nl=document.getElementById('next-page'),pt=document.getElementById('prev-title'),nt=document.getElementById('next-title');
  if(p<=1){if(pl)pl.style.visibility='hidden'}else if(pl){pl.style.visibility='';var pi=p-2;pl.href=pi===0?'index.html':'page-'+padTwo(pi)+'.html';if(pt)pt.textContent=PAGE_TITLES[pi]}
  if(p>=55){if(nl)nl.style.visibility='hidden'}else if(nl){nl.style.visibility='';nl.href='page-'+padTwo(p)+'.html';if(nt)nt.textContent=PAGE_TITLES[p]}
  var cl=document.getElementById('chapter-label');if(cl){for(var ci=0;ci<CHAPTERS.length;ci++){if(p>=CHAPTERS[ci].start&&p<=CHAPTERS[ci].end){cl.textContent='Chapter '+CHAPTERS[ci].num+': '+CHAPTERS[ci].name;break}}}
}

function initTopBar(){
  var tb=document.getElementById('top-bar'),sn=document.getElementById('scroll-sentinel');
  if(!tb||!sn)return;
  var io=new IntersectionObserver(function(e){e.forEach(function(e){tb.classList.toggle('top-bar--shrunk',!e.isIntersecting)})},{threshold:0});io.observe(sn)
}

function initKeyboard(){
  document.addEventListener('keydown',function(e){
    if(e.key==='ArrowRight'){var n=document.getElementById('next-page');if(n&&n.href&&n.style.visibility!=='hidden')go(n.href)}
    if(e.key==='ArrowLeft'){var p=document.getElementById('prev-page');if(p&&p.href&&p.style.visibility!=='hidden')go(p.href)}
  });
}

function initNavBtns(){
  document.querySelectorAll('.nav-btn').forEach(function(btn){
    btn.addEventListener('click',function(e){var h=btn.getAttribute('href');if(h&&h!=='#'){e.preventDefault();go(h)}});
  });
}

function go(url){
  var o=document.createElement('div');
  o.style.cssText='position:fixed;inset:0;z-index:9999;backdrop-filter:blur(0px);-webkit-backdrop-filter:blur(0px);opacity:0;transition:all .4s;pointer-events:none;background:var(--bg)';
  document.body.appendChild(o);
  requestAnimationFrame(function(){o.style.backdropFilter='blur(16px)';o.style.webkitBackdropFilter='blur(16px)';o.style.opacity='1'});
  setTimeout(function(){window.location.href=url},400);
}

function saveProgress(){
  var p=getPage();if(p&&!isNaN(p)){var s=parseInt(localStorage.getItem('wdfc-last-page')||'0');if(p>s)localStorage.setItem('wdfc-last-page',p.toString())}
}

function init(){
  renderSidebar();updateNav();initTopBar();initKeyboard();initNavBtns();saveProgress();
  setTimeout(function(){var a=document.querySelector('.sidebar-page-link.active');if(a)a.scrollIntoView({block:'center',behavior:'smooth'})},100);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
window.toggleChapter=function(b){var ch=b.closest('.sidebar-chapter');if(ch)ch.classList.toggle('chapter-collapsed')};
window.transitionTo=go;
})();
