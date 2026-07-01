(function(){'use strict';
var KEY='wdfc-theme';
function getPref(){var s=localStorage.getItem(KEY);if(s==='light'||s==='dark')return s;return window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'}
function setTheme(t){document.documentElement.setAttribute('data-theme',t);localStorage.setItem(KEY,t);var m=document.querySelector('meta[name="theme-color"]');if(m)m.content=t==='dark'?'#000000':'#f5f5f7'}
function init(){setTheme(getPref());var btn=document.getElementById('theme-toggle');if(btn){btn.addEventListener('click',function(){var c=document.documentElement.getAttribute('data-theme');setTheme(c==='dark'?'light':'dark')})}
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change',function(e){if(!localStorage.getItem(KEY))setTheme(e.matches?'dark':'light')})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();
