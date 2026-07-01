(function(){'use strict';
/* SVG Chart Helpers — NXP-style inline SVG charts without Chart.js */

window.WDFC_Charts = {};

// Helper: format large numbers
function fmt(val){if(val>=1e9)return '$'+(val/1e9).toFixed(2)+'B';if(val>=1e6)return '$'+(val/1e6).toFixed(1)+'M';if(val>=1e3)return '$'+(val/1e3).toFixed(0)+'K';return '$'+val.toLocaleString()}
function fmtB(val){return (val/1e9).toFixed(2)}
function fmtM(val){return (val/1e6).toFixed(1)}

// Trend line chart (SVG path with draw animation)
WDFC_Charts.trend = function(svgId, data, opts){
  opts = opts || {};
  var svg = document.getElementById(svgId); if(!svg) return;
  var w = opts.width || 900, h = opts.height || 260;
  var padL = opts.padL || 10, padR = opts.padR || 10, padT = opts.padT || 20, padB = opts.padB || 20;
  svg.setAttribute('viewBox','0 0 '+w+' '+h);
  svg.setAttribute('preserveAspectRatio','none');
  var series = data.series || [];
  var labels = data.labels || [];
  var dataMin = Infinity, dataMax = -Infinity;
  series.forEach(function(s){s.values.forEach(function(v){if(v<dataMin)dataMin=v;if(v>dataMax)dataMax=v})});
  var range = dataMax - dataMin || 1;
  var padRange = range * 0.1;
  var yMin = dataMin - padRange, yMax = dataMax + padRange;
  function xFor(i){return padL + i*((w-padL-padR)/((series[0]?series[0].values.length:2)-1))}
  function yFor(v){return h-padB - ((v-yMin)/(yMax-yMin))*(h-padT-padB)}

  var html = '';
  series.forEach(function(s, si){
    var pts = s.values.map(function(v,i){return (i===0?'M':'L')+xFor(i).toFixed(1)+','+yFor(v).toFixed(1)}).join(' ');
    var dash = s.dash || 'none';
    html += '<path class="trend-path series-'+si+'" d="'+pts+'" stroke="'+(s.color||'#2997ff')+'" stroke-dasharray="'+(dash==='none'?'none':'5 5')+'"/>';
    s.values.forEach(function(v,i){
      html += '<circle class="trend-pt" cx="'+xFor(i)+'" cy="'+yFor(v)+'" r="5" fill="'+(s.color||'#2997ff')+'" stroke="#000" stroke-width="2"/>';
      var labelY = si === 0 ? yFor(v)-14 : yFor(v)+22;
      var labelColor = si === 0 ? '#f5f5f7' : '#c9a9f9';
      var display = (opts.format||fmt)(v);
      html += '<text x="'+xFor(i)+'" y="'+labelY+'" text-anchor="middle" font-size="13" font-weight="700" fill="'+labelColor+'">'+display+'</text>';
    });
  });
  svg.innerHTML = html;
  // Animate path draw
  setTimeout(function(){
    series.forEach(function(s, si){
      var path = svg.querySelector('.series-'+si);
      if(!path) return;
      var len = path.getTotalLength();
      path.style.strokeDasharray = len;
      path.style.strokeDashoffset = len;
      requestAnimationFrame(function(){
        path.style.transition = 'stroke-dashoffset 1.8s cubic-bezier(.16,1,.3,1)';
        path.style.strokeDashoffset = 0;
      });
    });
  }, 150);
};

// Donut chart
WDFC_Charts.donut = function(svgId, parts, centerLabel, centerValue){
  var svg = document.getElementById(svgId); if(!svg) return;
  var w = parseInt(svg.getAttribute('width')) || 230;
  var h = parseInt(svg.getAttribute('height')) || 230;
  var cx = w/2, cy = h/2, r = Math.min(cx,cy)*0.76, stroke = Math.min(cx,cy)*0.26;
  var circ = 2*Math.PI*r;
  var total = parts.reduce(function(a,p){return a+p.value},0);
  if(!total) return;
  var offset = 0;
  var html = '<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="'+stroke+'"/>';
  parts.forEach(function(p){
    var frac = p.value/total;
    var len = frac * circ;
    html += '<circle class="donut-seg" data-len="'+len+'" data-circ="'+circ+'" cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="'+(p.color||'#2997ff')+'" stroke-width="'+stroke+'" stroke-dasharray="0 '+circ+'" stroke-dashoffset="'+(-offset)+'" transform="rotate(-90 '+cx+' '+cy+')"/>';
    offset += len;
  });
  if(centerLabel || centerValue){
    html += '<text x="'+cx+'" y="'+(cy-6)+'" text-anchor="middle" font-family="Inter" font-size="11" fill="#98989d">'+(centerLabel||'')+'</text>';
    html += '<text x="'+cx+'" y="'+(cy+16)+'" text-anchor="middle" font-family="Inter" font-size="19" font-weight="700" fill="#f5f5f7">'+(centerValue||'')+'</text>';
  }
  svg.innerHTML = html;
  requestAnimationFrame(function(){
    setTimeout(function(){
      svg.querySelectorAll('.donut-seg').forEach(function(seg){
        seg.style.transition = 'stroke-dasharray 1.2s cubic-bezier(.16,1,.3,1)';
        seg.setAttribute('stroke-dasharray', seg.dataset.len+' '+seg.dataset.circ);
      });
    }, 100);
  });
};

// Rings (concentric donuts for margin comparison)
WDFC_Charts.rings = function(svgId, ringData, legendId){
  var svg = document.getElementById(svgId); if(!svg) return;
  var cx=130, cy=130, radii=[105,78,51], strokeW=16;
  var html = '';
  ringData.forEach(function(r,i){
    var rad = radii[i];
    var circ = 2*Math.PI*rad;
    var pct = r.current/100;
    var len = pct*circ;
    html += '<circle cx="'+cx+'" cy="'+cy+'" r="'+rad+'" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="'+strokeW+'"/>';
    html += '<circle class="ring-fill" data-len="'+len+'" data-circ="'+circ+'" cx="'+cx+'" cy="'+cy+'" r="'+rad+'" fill="none" stroke="'+(r.color||'#2997ff')+'" stroke-width="'+strokeW+'" stroke-linecap="round" stroke-dasharray="'+circ+'" stroke-dashoffset="'+circ+'" transform="rotate(-90 '+cx+' '+cy+')"/>';
  });
  svg.innerHTML = html;
  requestAnimationFrame(function(){
    setTimeout(function(){
      svg.querySelectorAll('.ring-fill').forEach(function(c){
        c.style.transition = 'stroke-dashoffset 1.4s cubic-bezier(.16,1,.3,1)';
        c.style.strokeDashoffset = (parseFloat(c.dataset.circ) - parseFloat(c.dataset.len));
      });
    }, 100);
  });
  if(legendId){
    var leg = document.getElementById(legendId); if(!leg) return;
    leg.innerHTML = '';
    ringData.forEach(function(r){
      var div = document.createElement('div');
      div.className='ring-item';
      div.innerHTML = '<span class="ring-swatch" style="background:'+(r.color||'#2997ff')+'"></span><div><h5>'+r.label+'</h5><p><span class="rv">'+r.current.toFixed(1)+'%</span> '+r.note+'</p></div>';
      leg.appendChild(div);
    });
  }
};

// Bridge / waterfall chart
WDFC_Charts.bridge = function(containerId, steps, scale){
  var wrap = document.getElementById(containerId); if(!wrap) return;
  wrap.innerHTML = '';
  var maxScale = scale || 2700;
  steps.forEach(function(step){
    var node = document.createElement('div');
    var cls = step.type==='total'?'total':(step.value>=0?'pos':'neg');
    node.className = 'bnode '+cls;
    var h = (Math.abs(step.value)/maxScale*100).toFixed(1);
    var display = step.type==='total'?step.display||('$'+Math.abs(step.value).toLocaleString()+'M'):(step.value>=0?'+$':'−$')+Math.abs(step.value).toLocaleString()+'M';
    node.innerHTML = '<div class="bar" data-h="'+h+'"><span class="bar-label">'+display+'</span></div><div class="cat-label">'+step.label+'</div>';
    wrap.appendChild(node);
  });
  requestAnimationFrame(function(){
    wrap.querySelectorAll('.bnode .bar').forEach(function(b){b.style.height=b.dataset.h+'%'});
  });
};

// Market bars with tabs
WDFC_Charts.marketBars = function(containerId, marketData, maxVal){
  var list = document.getElementById(containerId); if(!list) return;
  list.innerHTML = '';
  maxVal = maxVal || Math.max.apply(null, marketData.map(function(d){return d.cur}));
  marketData.forEach(function(d){
    var growth = ((d.cur-d.prev)/d.prev*100).toFixed(1);
    var pct = (d.cur/maxVal*100).toFixed(1);
    var row = document.createElement('div');
    row.className='market-row';
    row.innerHTML = '<div class="market-name">'+d.name+'<small>'+d.sub+'</small></div><div class="market-track"><div class="market-fill" data-w="'+pct+'" style="background:'+(d.color||'#2997ff')+'"></div></div><div class="market-val">'+(d.prefix||'$')+(d.cur).toLocaleString()+(d.suffix||'M')+'<span class="d" style="color:'+(growth>=0?'var(--green)':'var(--red)')+'">'+(growth>=0?'▲':'▼')+' '+Math.abs(growth)+'%</span></div>';
    list.appendChild(row);
  });
  requestAnimationFrame(function(){
    list.querySelectorAll('.market-fill').forEach(function(b){b.style.width=b.dataset.w+'%'});
  });
};

// Quarter bars
WDFC_Charts.qBars = function(containerId, qdata, formatFn){
  var wrap = document.getElementById(containerId); if(!wrap) return;
  var maxVal = Math.max.apply(null, qdata.map(function(q){return q.val}));
  wrap.innerHTML = '';
  qdata.forEach(function(q){
    var pct = (q.val/maxVal*100).toFixed(1);
    var el = document.createElement('div');
    el.className='qbar';
    var display = formatFn ? formatFn(q.val) : q.val;
    el.innerHTML = '<div class="bar" data-h="'+pct+'"><span>'+display+'</span></div><div class="qlabel">'+q.label+'</div>';
    wrap.appendChild(el);
  });
  requestAnimationFrame(function(){
    wrap.querySelectorAll('.qbar .bar').forEach(function(b){b.style.height=b.dataset.h+'%'});
  });
};

// Driver tracks
WDFC_Charts.drivers = function(containerId, driverData){
  var wrap = document.getElementById(containerId); if(!wrap) return;
  wrap.innerHTML = '';
  var maxAbs = Math.max.apply(null, driverData.map(function(d){return Math.abs(d.value)}));
  driverData.forEach(function(d){
    var halfPct = (Math.abs(d.value)/maxAbs/2*100).toFixed(1);
    var row = document.createElement('div');
    row.className='driver-row';
    var isPos = d.value>=0;
    row.innerHTML = '<div style="font-size:13.5px;color:var(--text-dim);font-weight:500;">'+d.label+'</div><div class="driver-track"><div class="driver-center"></div><div class="driver-fill" data-w="'+halfPct+'" data-pos="'+isPos+'" style="background:'+(d.color||'var(--green)')+';"></div></div><div style="font-size:14px;font-weight:700;text-align:right;color:'+(isPos?'var(--green)':'var(--red)')+'">'+(isPos?'+':'')+d.value.toFixed(1)+'</div>';
    wrap.appendChild(row);
  });
  requestAnimationFrame(function(){
    wrap.querySelectorAll('.driver-fill').forEach(function(f){
      var w = f.dataset.w, isPos = f.dataset.pos === 'true';
      f.style.width = w+'%';
      f.style.left = isPos ? '50%' : (50-parseFloat(w))+'%';
    });
  });
};

// CF chart (stacked horizontal)
WDFC_Charts.cfChart = function(containerId, items){
  var chart = document.getElementById(containerId); if(!chart) return;
  var totalAbs = items.reduce(function(a,i){return a+Math.abs(i.value)}, 0);
  if(!totalAbs) return;
  chart.innerHTML = '';
  items.forEach(function(i){
    var w = (Math.abs(i.value)/totalAbs*100).toFixed(1);
    var seg = document.createElement('div');
    seg.className='cf-seg';
    seg.style.background = i.color || '#30d158';
    seg.dataset.w = w;
    seg.textContent = (i.value>=0?'+$':'−$')+Math.abs(i.value).toLocaleString()+'M';
    chart.appendChild(seg);
  });
  requestAnimationFrame(function(){
    chart.querySelectorAll('.cf-seg').forEach(function(s){s.style.width=s.dataset.w+'%'});
  });
};
})();
