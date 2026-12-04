/* Reusable image viewer: any element with data-zoom="<image url>" (and optional data-alt) opens it.
   Smooth open/close, pinch to zoom with two fingers, drag to pan, double-tap or double-click to zoom,
   mouse wheel zoom, +/- buttons, Esc to close. Needs no markup: it builds its own and injects its own CSS. */
(function () {
  'use strict';
  var triggers = document.querySelectorAll('[data-zoom]');
  if (!triggers.length) return;

  var css = '.lbx{position:fixed;inset:0;z-index:400;display:flex;flex-direction:column;background:rgba(4,22,19,.96);opacity:0;visibility:hidden;transition:opacity .25s ease,visibility 0s linear .25s;overscroll-behavior:contain}' +
    '.lbx.open{opacity:1;visibility:visible;transition:opacity .25s ease}' +
    '.lbx-stage{position:relative;flex:1;overflow:hidden;touch-action:none;cursor:zoom-in;-webkit-user-select:none;user-select:none}' +
    '.lbx-stage.zoomed{cursor:grab}.lbx-stage.drag{cursor:grabbing}' +
    '.lbx-img{position:absolute;left:0;top:0;max-width:96%;max-height:92%;width:auto;height:auto;background:#fff;border-radius:6px;transform-origin:50% 50%;will-change:transform;opacity:0;transition:opacity .25s ease;-webkit-user-drag:none;pointer-events:none}' +
    '.lbx.open .lbx-img.ready{opacity:1}' +
    '.lbx-img.smooth{transition:opacity .25s ease,transform .25s ease}' +
    '.lbx-bar{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;color:#fff;font:600 13.5px/1.3 system-ui,sans-serif}' +
    '.lbx-cap{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;opacity:.9}' +
    '.lbx-btns{display:flex;gap:8px}' +
    '.lbx-b{width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.12);color:#fff;font:600 20px/1 system-ui,sans-serif;display:grid;place-items:center;cursor:pointer;padding:0}' +
    '.lbx-b:hover,.lbx-b:focus-visible{background:rgba(255,255,255,.25);outline:2px solid #e8b03f;outline-offset:2px}' +
    '.lbx-hint{position:absolute;left:0;right:0;bottom:10px;text-align:center;color:rgba(255,255,255,.65);font:12px/1.3 system-ui,sans-serif;pointer-events:none;transition:opacity .4s}' +
    '@media (prefers-reduced-motion:reduce){.lbx,.lbx-img,.lbx-img.smooth{transition:none!important}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var root = document.createElement('div');
  root.className = 'lbx'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', 'Image viewer');
  root.innerHTML = '<div class="lbx-bar"><span class="lbx-cap" id="lbxCap"></span><span class="lbx-btns">' +
    '<button type="button" class="lbx-b" data-a="out" aria-label="Zoom out">&minus;</button>' +
    '<button type="button" class="lbx-b" data-a="in" aria-label="Zoom in">+</button>' +
    '<button type="button" class="lbx-b" data-a="close" aria-label="Close image">&times;</button></span></div>' +
    '<div class="lbx-stage"><img class="lbx-img" alt=""><p class="lbx-hint">Pinch or double-tap to zoom &middot; drag to move &middot; tap outside to close</p></div>';
  document.body.appendChild(root);

  var stage = root.querySelector('.lbx-stage'), img = root.querySelector('.lbx-img'), cap = root.querySelector('#lbxCap'), hint = root.querySelector('.lbx-hint');
  var s = 1, tx = 0, ty = 0, MAX = 5, last = null, ptrs = {}, pinch = null, pan = null, tapT = 0, tapX = 0, tapY = 0, moved = 0, downT = 0;

  function clamp() {
    var w = img.offsetWidth * s, h = img.offsetHeight * s, sw = stage.clientWidth, sh = stage.clientHeight;
    var bx = Math.max(0, (w - sw) / 2), by = Math.max(0, (h - sh) / 2);
    tx = Math.min(bx, Math.max(-bx, tx)); ty = Math.min(by, Math.max(-by, ty));
  }
  function apply(smooth) {
    clamp();
    img.classList.toggle('smooth', !!smooth);
    var bx = (stage.clientWidth - img.offsetWidth) / 2, by = (stage.clientHeight - img.offsetHeight) / 2;
    img.style.transform = 'translate(' + (bx + tx).toFixed(1) + 'px,' + (by + ty).toFixed(1) + 'px) scale(' + s.toFixed(4) + ')';
    stage.classList.toggle('zoomed', s > 1.01);
  }
  // keep the point (px,py), given in stage coordinates, fixed while changing scale
  function zoomAt(ns, px, py, smooth) {
    ns = Math.min(MAX, Math.max(1, ns));
    var cx = stage.clientWidth / 2, cy = stage.clientHeight / 2, k = ns / s;
    tx = (px - cx) - ((px - cx) - tx) * k; ty = (py - cy) - ((py - cy) - ty) * k;
    s = ns; if (s === 1) { tx = 0; ty = 0; }
    apply(smooth);
  }
  function open(el) {
    last = el;
    var src = el.getAttribute('data-zoom'), alt = el.getAttribute('data-alt') || '';
    s = 1; tx = 0; ty = 0; ptrs = {}; pinch = null; pan = null;
    img.classList.remove('ready', 'smooth'); img.alt = alt; cap.textContent = alt;
    hint.style.opacity = 1; setTimeout(function () { hint.style.opacity = 0; }, 3200);
    img.onload = function () { apply(false); requestAnimationFrame(function () { apply(false); img.classList.add('ready'); }); };
    img.src = src;
    root.classList.add('open'); document.body.style.overflow = 'hidden';
    root.querySelector('[data-a="close"]').focus({ preventScroll: true });
    if (img.complete && img.naturalWidth) img.onload();
  }
  function close() {
    if (!root.classList.contains('open')) return;
    root.classList.remove('open'); document.body.style.overflow = '';
    if (last) { try { last.focus({ preventScroll: true }); } catch (e) {} }
  }

  Array.prototype.forEach.call(triggers, function (el) { el.addEventListener('click', function (e) { e.preventDefault(); open(el); }); });
  root.querySelector('.lbx-bar').addEventListener('click', function (e) {
    var a = e.target.closest('[data-a]'); if (!a) return;
    var act = a.getAttribute('data-a'), cx = stage.clientWidth / 2, cy = stage.clientHeight / 2;
    if (act === 'close') close(); else if (act === 'in') zoomAt(s * 1.6, cx, cy, true); else zoomAt(s / 1.6, cx, cy, true);
  });
  document.addEventListener('keydown', function (e) {
    if (!root.classList.contains('open')) return;
    var cx = stage.clientWidth / 2, cy = stage.clientHeight / 2;
    if (e.key === 'Escape') close();
    else if (e.key === '+' || e.key === '=') zoomAt(s * 1.5, cx, cy, true);
    else if (e.key === '-') zoomAt(s / 1.5, cx, cy, true);
    else if (e.key === '0') zoomAt(1, cx, cy, true);
  });

  function pos(e) { var r = stage.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }
  function dist(a, b) { return Math.hypot(a.x - b.x, a.y - b.y); }
  stage.addEventListener('pointerdown', function (e) {
    stage.setPointerCapture(e.pointerId);
    ptrs[e.pointerId] = pos(e); var ids = Object.keys(ptrs);
    if (ids.length === 1) { pan = { x: ptrs[ids[0]].x, y: ptrs[ids[0]].y, tx: tx, ty: ty }; moved = 0; downT = Date.now(); }
    if (ids.length === 2) {
      var a = ptrs[ids[0]], b = ptrs[ids[1]];
      pinch = { d: dist(a, b), s: s, mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2 }; pan = null; moved = 99;
    }
    stage.classList.add('drag');
  });
  stage.addEventListener('pointermove', function (e) {
    if (!ptrs[e.pointerId]) return;
    ptrs[e.pointerId] = pos(e); var ids = Object.keys(ptrs);
    if (ids.length >= 2 && pinch) {
      var a = ptrs[ids[0]], b = ptrs[ids[1]], mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
      var ns = Math.min(MAX, Math.max(1, pinch.s * dist(a, b) / pinch.d));
      // zoom about the fingers' midpoint, and follow the midpoint as it moves
      var cx = stage.clientWidth / 2, cy = stage.clientHeight / 2, k = ns / s;
      tx = (pinch.mx - cx) - ((pinch.mx - cx) - tx) * k + (mx - pinch.mx); ty = (pinch.my - cy) - ((pinch.my - cy) - ty) * k + (my - pinch.my);
      s = ns; pinch.mx = mx; pinch.my = my; if (s === 1) { tx = 0; ty = 0; } apply(false);
    } else if (pan) {
      var p = ptrs[ids[0]], dx = p.x - pan.x, dy = p.y - pan.y; moved = Math.max(moved, Math.abs(dx) + Math.abs(dy));
      if (s > 1.01) { tx = pan.tx + dx; ty = pan.ty + dy; apply(false); }
    }
  });
  function up(e) {
    if (!ptrs[e.pointerId]) return;
    var p = ptrs[e.pointerId]; delete ptrs[e.pointerId]; var left = Object.keys(ptrs);
    if (left.length === 1) { var q = ptrs[left[0]]; pan = { x: q.x, y: q.y, tx: tx, ty: ty }; pinch = null; }
    if (left.length === 0) {
      stage.classList.remove('drag'); pinch = null; pan = null;
      if (s < 1.05) { s = 1; tx = 0; ty = 0; apply(true); }
      if (e.type === 'pointerup' && moved < 8 && Date.now() - downT < 400) {
        var now = Date.now(), onImg = (function () { var r = img.getBoundingClientRect(); return e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom; })();
        if (now - tapT < 320 && Math.hypot(p.x - tapX, p.y - tapY) < 30) { tapT = 0; zoomAt(s > 1.2 ? 1 : 2.6, p.x, p.y, true); }
        else { tapT = now; tapX = p.x; tapY = p.y; if (!onImg) { var t = tapT; setTimeout(function () { if (tapT === t && root.classList.contains('open')) close(); }, 330); } }
      }
    }
  }
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('wheel', function (e) { e.preventDefault(); var p = pos(e); zoomAt(s * Math.exp(-e.deltaY * 0.0022), p.x, p.y, false); }, { passive: false });
  window.addEventListener('resize', function () { if (root.classList.contains('open')) apply(false); });
})();
