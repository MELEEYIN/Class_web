/* ==========================================================================
   math-final.js — 高数 B1 期末复习页的交互
   --------------------------------------------------------------------------
   只做四件事，全部纯前端、不联网：
     1) 真题演练：客观题点选项即判分，主观题展开参考答案后自评；
        进度按题号存入 localStorage（键 cw.mathfinal.quiz），刷新不丢
     2) 必背速查：即时过滤公式行 + 「遮住右列」自测开关
     3) 冲刺计划：打卡勾选 + D-day 倒计时，存本机
     4) 锚点落在折叠的 <details> 里时，先摊开再定位
   侧栏折叠、主题、阅读进度、章末「标记已学」「做过了」仍由 en.js 负责。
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

  /* ============================================================ 1. 真题演练 */
  var QKEY = 'cw.mathfinal.quiz';
  var qstate = {};
  try { qstate = JSON.parse(store.get(QKEY, '{}')) || {}; } catch (e) { qstate = {}; }

  function saveQuiz() { store.set(QKEY, JSON.stringify(qstate)); }

  function paintCard(card) {
    var id = card.getAttribute('data-qid');
    if (!id) return;
    var st = qstate[id] || {};
    var kind = card.getAttribute('data-kind');

    if (kind === 'auto') {
      var ans = (card.getAttribute('data-ans') || '').split(',');
      $$('button.opt', card).forEach(function (b) {
        var k = b.getAttribute('data-k');
        b.classList.remove('sel', 'ok', 'no');
        b.disabled = false;
        if (st.sel) {
          b.disabled = true;
          if (k === st.sel) b.classList.add(st.hit ? 'ok' : 'no');
          if (ans.indexOf(k) > -1) b.classList.add('ok');
        }
      });
      card.classList.toggle('reveal', !!st.sel);
      card.classList.toggle('ok', !!st.sel && !!st.hit);
      card.classList.toggle('bad', !!st.sel && !st.hit);
    } else {
      card.classList.toggle('reveal', !!st.open);
      card.classList.toggle('ok', st.g === 1);
      card.classList.toggle('bad', st.g === 0);
      $$('.qz-self button', card).forEach(function (b) {
        b.classList.toggle('on', st.g !== undefined && String(st.g) === b.getAttribute('data-g'));
      });
      var show = $('[data-qz-show]', card);
      if (show) show.textContent = st.open ? '收起参考答案' : '查看参考答案';
    }
  }

  function paintPaper(paper) {
    var cards = $$('.qz', paper);
    var autoMax = 0, autoGot = 0, selfMax = 0, selfGot = 0;
    var done = 0;
    cards.forEach(function (c) {
      var sc = Number(c.getAttribute('data-score')) || 0;
      var st = qstate[c.getAttribute('data-qid')] || {};
      if (c.getAttribute('data-kind') === 'auto') {
        autoMax += sc;
        if (st.sel) { done++; if (st.hit) autoGot += sc; }
      } else {
        selfMax += sc;
        if (st.g === 1) { done++; selfGot += sc; }
        else if (st.g === 0) done++;
      }
    });
    var allMax = autoMax + selfMax;
    function set(sel, txt) { $$(sel, paper).forEach(function (el) { el.textContent = txt; }); }
    set('[data-sum="auto"]', autoGot + ' / ' + autoMax);
    set('[data-sum="self"]', selfGot + ' / ' + selfMax);
    set('[data-sum="all"]', (autoGot + selfGot) + ' / ' + allMax);
    set('[data-sum="done"]', done + ' / ' + cards.length);
  }

  function paintAllPapers() {
    $$('[data-qz-paper]').forEach(paintPaper);
  }

  $$('.qz[data-qid]').forEach(paintCard);
  paintAllPapers();

  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;

    /* 客观题选项 */
    var opt = t.closest('button.opt');
    if (opt) {
      var card = opt.closest('.qz');
      if (!card) return;
      var id = card.getAttribute('data-qid');
      var cur = qstate[id] || {};
      if (cur.sel) return;
      var k = opt.getAttribute('data-k');
      var ans = (card.getAttribute('data-ans') || '').split(',');
      qstate[id] = { sel: k, hit: ans.indexOf(k) > -1 ? 1 : 0 };
      saveQuiz();
      paintCard(card);
      var paper = card.closest('[data-qz-paper]');
      if (paper) paintPaper(paper);
      return;
    }

    /* 主观题：展开/收起参考答案 */
    var show = t.closest('[data-qz-show]');
    if (show) {
      var c2 = show.closest('.qz');
      if (!c2) return;
      var id2 = c2.getAttribute('data-qid');
      var s2 = qstate[id2] || {};
      s2.open = !s2.open;
      qstate[id2] = s2;
      saveQuiz();
      paintCard(c2);
      return;
    }

    /* 主观题：自评 */
    var gbtn = t.closest('.qz-self button');
    if (gbtn) {
      var c3 = gbtn.closest('.qz');
      if (!c3) return;
      var id3 = c3.getAttribute('data-qid');
      var s3 = qstate[id3] || {};
      var g = Number(gbtn.getAttribute('data-g'));
      if (s3.g === g) delete s3.g; else s3.g = g;
      s3.open = true;
      qstate[id3] = s3;
      saveQuiz();
      paintCard(c3);
      var p3 = c3.closest('[data-qz-paper]');
      if (p3) paintPaper(p3);
      return;
    }

    /* 重置一卷 */
    var reset = t.closest('[data-qz-reset]');
    if (reset) {
      var p4 = reset.closest('[data-qz-paper]');
      if (!p4) return;
      $$('.qz', p4).forEach(function (c) {
        var qid = c.getAttribute('data-qid');
        if (qid) delete qstate[qid];
      });
      saveQuiz();
      $$('.qz', p4).forEach(paintCard);
      paintPaper(p4);
      return;
    }
  });

  /* ========================================================== 2. 必背速查 */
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

  /* ========================================================== 3. 冲刺计划 */
  var PKEY = 'cw.mathfinal.plan';
  var plan = {};
  try { plan = JSON.parse(store.get(PKEY, '{}')) || {}; } catch (e) { plan = {}; }

  var checks = $$('input[data-plan]');
  var planCount = $('#mfPlanCount');
  var planBar = $('#mfPlanBar');

  function paintPlan() {
    if (!checks.length) return;
    var n = 0;
    checks.forEach(function (c) { if (plan[c.getAttribute('data-plan')]) n++; });
    if (planCount) planCount.textContent = n + ' / ' + checks.length;
    if (planBar) planBar.style.width = (n / checks.length * 100).toFixed(1) + '%';
  }
  checks.forEach(function (c) {
    var k = c.getAttribute('data-plan');
    c.checked = !!plan[k];
    c.addEventListener('change', function () {
      if (c.checked) plan[k] = 1; else delete plan[k];
      store.set(PKEY, JSON.stringify(plan));
      paintPlan();
    });
  });
  paintPlan();

  var planReset = $('#mfPlanReset');
  if (planReset) {
    planReset.addEventListener('click', function () {
      plan = {};
      store.set(PKEY, '{}');
      checks.forEach(function (c) { c.checked = false; });
      paintPlan();
    });
  }

  /* D-day */
  var DKEY = 'cw.mathfinal.exam';
  var dateInput = $('#mfExamDate');
  var cdNum = $('#mfCdNum');
  var cdTxt = $('#mfCdTxt');

  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function paintCd() {
    if (!dateInput || !cdNum || !cdTxt) return;
    var v = dateInput.value;
    if (!v) { cdNum.textContent = '—'; cdTxt.innerHTML = '还没填考试日期。选一个日期，这里会显示还剩几天，并按天给你排任务。'; return; }
    var p = v.split('-');
    var target = new Date(Number(p[0]), Number(p[1]) - 1, Number(p[2]));
    var now = new Date();
    var today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    var diff = Math.round((target - today) / 86400000);
    if (diff > 0) {
      cdNum.textContent = 'D-' + diff;
      cdTxt.innerHTML = '距 <b>' + v + '</b> 还有 <b>' + diff + '</b> 天。按下面的 7 天清单倒着排，每天 2–3 小时足够。';
    } else if (diff === 0) {
      cdNum.textContent = 'D-Day';
      cdTxt.innerHTML = '今天就是考试日。别刷新题了，只看<b>必背速查</b>和<b>易错清单</b>，提前到考场。';
    } else {
      cdNum.textContent = '已过 ' + (-diff) + ' 天';
      cdTxt.innerHTML = '这个日期已经过去了（' + v + '）。改一个未来的日期，倒计时会重新算。';
    }
  }
  if (dateInput) {
    /* 默认留空：不替用户假设考试日期 */
    dateInput.value = store.get(DKEY, '');
    dateInput.addEventListener('change', function () { store.set(DKEY, dateInput.value); paintCd(); });
    paintCd();
  }

  /* ================================================ 4. 锚点落在折叠块里 */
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
  window.addEventListener('hashchange', function () {
    openForHash();
  });
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a) return;
    setTimeout(openForHash, 0);
  });
  openForHash();
})();
