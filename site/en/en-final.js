/* ==========================================================================
   en-final.js — 大学英语 B1 期末复习页的交互
   --------------------------------------------------------------------------
   只做五件事，全部纯前端、不联网：
     1) 词汇总表：搜索过滤 + 「遮住右列」自测（#memoWrap.veil）
     2) 词汇自测 16 题：填空判分 / 显示答案 / 重做，答案存 localStorage
     3) 写作练习区：textarea 实时统计词数（120–180 词区间高亮），草稿存本机
     4) 检查清单 / 7 天打卡：勾选状态存本机
     5) 锚点落在折叠的 <details> 里时，先摊开再定位
   侧栏折叠、主题、搜索过滤、阅读进度、「标记已学」仍由 en.js 负责
   （body[data-book="enfinal"]）。
   ========================================================================== */
(function () {
  'use strict';

  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  var store = {
    get: function (k, d) {
      try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; }
    },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { } },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) { } }
  };

  /* ============================================================ 1. 词汇总表 */
  var memoWrap = $('#memoWrap');
  var memoQ = $('#mfMemoQ');
  var memoMeta = $('#mfMemoMeta');
  var memoEmpty = $('#mfMemoEmpty');
  var memoClear = $('#mfMemoClear');
  var veilBtn = $('#mfVeilBtn');

  if (memoWrap && memoQ) {
    var rows = $$('tr[data-mf]', memoWrap);
    var groups = $$('.fxgrp', memoWrap);
    rows.forEach(function (tr) {
      tr.__t = (tr.textContent || '').replace(/\s+/g, '').toLowerCase();
    });

    var applyMemo = function () {
      var q = (memoQ.value || '').replace(/\s+/g, '').toLowerCase();
      var hit = 0;
      rows.forEach(function (tr) {
        var ok = !q || tr.__t.indexOf(q) > -1;
        tr.hidden = !ok;
        if (ok) hit++;
      });
      groups.forEach(function (g) {
        g.classList.toggle('is-empty', !g.querySelector('tr[data-mf]:not([hidden])'));
      });
      if (memoMeta) memoMeta.textContent = q ? (hit + ' / ' + rows.length + ' 条') : ('共 ' + rows.length + ' 条');
      if (memoEmpty) memoEmpty.hidden = hit > 0;
      if (memoClear) memoClear.hidden = !q;
    };

    var timer = null;
    memoQ.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(applyMemo, 50);
    });
    memoQ.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { memoQ.value = ''; applyMemo(); memoQ.blur(); }
    });
    if (memoClear) {
      memoClear.addEventListener('click', function () { memoQ.value = ''; applyMemo(); memoQ.focus(); });
    }
    applyMemo();
  }

  if (veilBtn && memoWrap) {
    veilBtn.addEventListener('click', function () {
      var on = memoWrap.classList.toggle('veil');
      veilBtn.classList.toggle('on', on);
      veilBtn.textContent = on ? '显示右列' : '遮住右列自测';
      veilBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  /* ---- M5 课文生词表：搜索 + 遮住释义 */
  var taWrap = $('#taWrap');
  var taQ = $('#mfTaQ');
  var taMeta = $('#mfTaMeta');
  var taEmpty = $('#mfTaEmpty');
  var taClear = $('#mfTaClear');
  var taVeilBtn = $('#mfTaVeilBtn');
  if (taWrap && taQ) {
    var taRows = $$('tr[data-ta]', taWrap);
    var taGroups = $$('.fxgrp', taWrap);
    taRows.forEach(function (tr) {
      tr.__t = (tr.textContent || '').replace(/\s+/g, '').toLowerCase();
    });
    var applyTa = function () {
      var q = (taQ.value || '').replace(/\s+/g, '').toLowerCase();
      var hit = 0;
      taRows.forEach(function (tr) {
        var ok = !q || tr.__t.indexOf(q) > -1;
        tr.hidden = !ok;
        if (ok) hit++;
      });
      taGroups.forEach(function (g) {
        g.classList.toggle('is-empty', !g.querySelector('tr[data-ta]:not([hidden])'));
      });
      if (taMeta) taMeta.textContent = q ? (hit + ' / ' + taRows.length + ' 条') : ('共 ' + taRows.length + ' 条');
      if (taEmpty) taEmpty.hidden = hit > 0;
      if (taClear) taClear.hidden = !q;
    };
    var taTimer = null;
    taQ.addEventListener('input', function () {
      clearTimeout(taTimer);
      taTimer = setTimeout(applyTa, 50);
    });
    taQ.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { taQ.value = ''; applyTa(); taQ.blur(); }
    });
    if (taClear) {
      taClear.addEventListener('click', function () { taQ.value = ''; applyTa(); taQ.focus(); });
    }
    applyTa();
  }
  if (taVeilBtn && taWrap) {
    taVeilBtn.addEventListener('click', function () {
      var on = taWrap.classList.toggle('veil');
      taVeilBtn.classList.toggle('on', on);
      taVeilBtn.textContent = on ? '显示释义' : '遮住释义自测';
      taVeilBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  /* ============================================================ 2. 词汇自测 */
  var CKEY = 'cw.enfinal.cloze';
  var clzBox = $('#clzBox');
  var clzInputs = clzBox ? $$('.clz-in', clzBox) : [];
  var clzCheck = $('#clzCheck');
  var clzShow = $('#clzShow');
  var clzReset = $('#clzReset');
  var clzScore = $('#clzScore');

  function normalize(s) {
    return String(s || '')
      .replace(/[\u2018\u2019\u201B`]/g, "'")
      .replace(/[\u201C\u201D]/g, '"')
      .replace(/[.,!?;:]+/g, ' ')
      .replace(/\s+/g, ' ')
      .trim()
      .toLowerCase();
  }

  function answersOf(inp) {
    return (inp.getAttribute('data-ans') || '').split('|').map(normalize);
  }

  function saveCloze() {
    var o = {};
    clzInputs.forEach(function (inp, i) { if (inp.value.trim()) o[i] = inp.value; });
    store.set(CKEY, JSON.stringify(o));
  }

  function loadCloze() {
    var o = {};
    try { o = JSON.parse(store.get(CKEY, '{}')) || {}; } catch (e) { o = {}; }
    clzInputs.forEach(function (inp, i) { if (o[i]) inp.value = o[i]; });
  }

  function revealExp(inp, show) {
    var item = inp.closest('.clz-item');
    if (!item) return;
    var exp = $('.clz-exp', item);
    if (exp) exp.hidden = !show;
  }

  function checkCloze() {
    if (!clzInputs.length) return;
    var right = 0;
    clzInputs.forEach(function (inp) {
      var val = normalize(inp.value);
      var ok = !!val && answersOf(inp).indexOf(val) > -1;
      inp.classList.remove('ok', 'no', 'shown');
      if (ok) { inp.classList.add('ok'); right++; }
      else if (val) { inp.classList.add('no'); }
      revealExp(inp, true);
    });
    if (clzScore) clzScore.innerHTML = '答对 <b>' + right + '</b> / ' + clzInputs.length;
    saveCloze();
  }

  if (clzBox && clzInputs.length) {
    loadCloze();
    clzInputs.forEach(function (inp) {
      inp.addEventListener('input', function () {
        inp.classList.remove('ok', 'no', 'shown');
        saveCloze();
      });
      inp.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { e.preventDefault(); checkCloze(); }
      });
    });
    if (clzCheck) clzCheck.addEventListener('click', checkCloze);
    if (clzShow) clzShow.addEventListener('click', function () {
      clzInputs.forEach(function (inp) {
        var first = (inp.getAttribute('data-ans') || '').split('|')[0];
        inp.value = first;
        inp.classList.remove('ok', 'no');
        inp.classList.add('shown');
        revealExp(inp, true);
      });
      if (clzScore) clzScore.textContent = '已显示全部答案';
    });
    if (clzReset) clzReset.addEventListener('click', function () {
      clzInputs.forEach(function (inp) {
        inp.value = '';
        inp.classList.remove('ok', 'no', 'shown');
        revealExp(inp, false);
      });
      if (clzScore) clzScore.textContent = '还没检查';
      store.del(CKEY);
    });
  }

  /* ============================================================ 3. 写作草稿 */
  var DKEY = 'cw.enfinal.draft';
  var draftBox = $('#draftBox');
  var draftState = $('#draftState');
  var draftClear = $('#draftClear');
  var draftBar = $('#draftBar');

  function paintDraft() {
    if (!draftBox || !draftState) return;
    var words = draftBox.value.trim() ? draftBox.value.trim().split(/\s+/).filter(Boolean).length : 0;
    var cls = 'draft-state', txt;
    if (words === 0) {
      txt = '0 词 · 还差 120 词';
    } else if (words < 120) {
      txt = words + ' 词 · 还差 ' + (120 - words) + ' 词';
      cls += words >= 90 ? ' near' : ' bad';
    } else if (words <= 180) {
      txt = words + ' 词 · 字数达标';
      cls += ' ok';
    } else {
      txt = words + ' 词 · 超出 ' + (words - 180) + ' 词';
      cls += ' bad';
    }
    draftState.textContent = txt;
    draftState.className = cls;
    if (draftBar) draftBar.style.width = Math.min(100, (words / 180) * 100).toFixed(1) + '%';
  }

  if (draftBox) {
    draftBox.value = store.get(DKEY, '');
    paintDraft();
    var dtimer = null;
    draftBox.addEventListener('input', function () {
      paintDraft();
      clearTimeout(dtimer);
      dtimer = setTimeout(function () { store.set(DKEY, draftBox.value); }, 250);
    });
    if (draftClear) {
      draftClear.addEventListener('click', function () {
        draftBox.value = '';
        store.del(DKEY);
        paintDraft();
        draftBox.focus();
      });
    }
  }

  /* ============================================================ 4. 检查清单 */
  var CHKEY = 'cw.enfinal.checks';
  var checks = {};
  try { checks = JSON.parse(store.get(CHKEY, '{}')) || {}; } catch (e) { checks = {}; }
  var checkInputs = $$('input[data-check]');
  checkInputs.forEach(function (c) {
    var k = c.getAttribute('data-check');
    c.checked = !!checks[k];
    c.addEventListener('change', function () {
      if (c.checked) checks[k] = 1; else delete checks[k];
      store.set(CHKEY, JSON.stringify(checks));
    });
  });

  /* ============================================================ 6.5 U校园 Further listening 答案 */
  var ucWrap = $('#ucWrap');
  var ucBtn = $('#ucAnsBtn');
  if (ucWrap && ucBtn) {
    ucBtn.addEventListener('click', function () {
      var on = ucWrap.classList.toggle('uc-show');
      ucBtn.textContent = on ? '隐藏答案' : '显示答案';
      ucBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  /* ============================================================ 6. Use of Language 原题 */
  var uolWrap = $('#uolWrap');
  var uolBtn = $('#uolVeilBtn');
  if (uolWrap && uolBtn) {
    uolBtn.addEventListener('click', function () {
      var on = uolWrap.classList.toggle('veil');
      uolBtn.classList.toggle('on', on);
      uolBtn.textContent = on ? '显示答案' : '遮住答案';
      uolBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (!on) {
        $$('.uol-a.reveal', uolWrap).forEach(function (a) { a.classList.remove('reveal'); });
      }
    });
    uolWrap.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('.uol-a') : null;
      if (a && uolWrap.classList.contains('veil')) a.classList.toggle('reveal');
    });
  }

  /* ============================================================ 5. 锚点展开 */
  function openForHash() {
    var h = location.hash ? location.hash.slice(1) : '';
    if (!h) return;
    var el = document.getElementById(decodeURIComponent(h));
    if (!el) return;
    var p = el;
    while (p && p !== document.body) {
      if (p.tagName === 'DETAILS') p.open = true;
      p = p.parentElement;
    }
  }
  window.addEventListener('hashchange', openForHash);
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a) return;
    setTimeout(openForHash, 0);
  });
  openForHash();
})();
