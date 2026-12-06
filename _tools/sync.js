/*!
 * _tools/sync.js
 * 발송배전기술사 141회 3대 기기(맥북·아이패드·아이폰) 통합 저장 및 Google Sheets 동기화 모듈
 * - 통합 키: pe141_sync_v2 ({ updatedAt, exam, ck, log, open, cards, notes, core, dailyDone })
 * - 기존 키(pe141plan-v1, pe141cards-v1, pe141-feyn::*, pe141T-core-v1) 최초 1회 자동 마이그레이션
 */
(function (global) {
  'use strict';

  var SYNC_KEY = 'pe141_sync_v2';
  var URL_KEY = 'pe141_sync_url_v2';
  var LEGACY_PLAN_KEY = 'pe141plan-v1';
  var LEGACY_CARDS_KEY = 'pe141cards-v1';
  var LEGACY_NOTES_PREFIX = 'pe141-feyn::';
  var LEGACY_CORE_KEY = 'pe141T-core-v1';

  var listeners = [];
  var statusListeners = [];
  var pushTimer = null;
  var syncInFlight = false;
  var currentStatus = { state: 'idle', message: '', lastSyncAt: 0 };

  function safeParse(str, fallback) {
    if (!str) return fallback;
    try {
      var v = JSON.parse(str);
      return v && typeof v === 'object' ? v : fallback;
    } catch (e) {
      return fallback;
    }
  }

  function safeGet(key) {
    try {
      return global.localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function safeSet(key, val) {
    try {
      global.localStorage.setItem(key, val);
      return true;
    } catch (e) {
      return false;
    }
  }

  function getTodayKey(dateObj) {
    var d = dateObj || new Date();
    var y = d.getFullYear();
    var m = String(d.getMonth() + 1).padStart(2, '0');
    var day = String(d.getDate()).padStart(2, '0');
    return y + '-' + m + '-' + day;
  }

  function emptyState() {
    return {
      updatedAt: 0,
      exam: '',
      ck: {},
      log: [],
      open: {},
      cards: {},
      notes: {},
      core: {},
      dailyDone: {}
    };
  }

  function normalizeState(raw) {
    var base = emptyState();
    if (!raw || typeof raw !== 'object') return base;
    base.updatedAt = typeof raw.updatedAt === 'number' && isFinite(raw.updatedAt) ? raw.updatedAt : 0;
    base.exam = typeof raw.exam === 'string' ? raw.exam : '';
    base.ck = raw.ck && typeof raw.ck === 'object' && !Array.isArray(raw.ck) ? raw.ck : {};
    base.log = Array.isArray(raw.log) ? raw.log : [];
    base.open = raw.open && typeof raw.open === 'object' && !Array.isArray(raw.open) ? raw.open : {};
    base.cards = raw.cards && typeof raw.cards === 'object' && !Array.isArray(raw.cards) ? raw.cards : {};
    base.notes = raw.notes && typeof raw.notes === 'object' && !Array.isArray(raw.notes) ? raw.notes : {};
    base.core = raw.core && typeof raw.core === 'object' && !Array.isArray(raw.core) ? raw.core : {};
    base.dailyDone = raw.dailyDone && typeof raw.dailyDone === 'object' && !Array.isArray(raw.dailyDone) ? raw.dailyDone : {};
    return base;
  }

  function readLegacyBundle() {
    var found = false;
    var state = emptyState();

    var plan = safeParse(safeGet(LEGACY_PLAN_KEY), null);
    if (plan) {
      if (plan.exam) { state.exam = String(plan.exam); found = true; }
      if (plan.ck && Object.keys(plan.ck).length) { state.ck = plan.ck; found = true; }
      if (Array.isArray(plan.log) && plan.log.length) { state.log = plan.log; found = true; }
      if (plan.open && Object.keys(plan.open).length) { state.open = plan.open; found = true; }
    }

    var cards = safeParse(safeGet(LEGACY_CARDS_KEY), null);
    if (cards && Object.keys(cards).length) {
      state.cards = cards;
      found = true;
    }

    var coreStore = safeParse(safeGet(LEGACY_CORE_KEY), null);
    if (coreStore && Object.keys(coreStore).length) {
      state.core = coreStore;
      found = true;
    }

    try {
      for (var i = 0; i < global.localStorage.length; i++) {
        var k = global.localStorage.key(i);
        if (k && k.indexOf(LEGACY_NOTES_PREFIX) === 0) {
          var val = global.localStorage.getItem(k);
          if (val !== null && val !== '') {
            state.notes[k.slice(LEGACY_NOTES_PREFIX.length)] = val;
            found = true;
          }
        }
      }
    } catch (e) {}

    if (found) {
      state.updatedAt = Date.now();
    }
    return { found: found, state: state };
  }

  function mirrorToLegacy(state) {
    // 기존 테마 HTML / 15_1교시_골격카드.html이 동기화된 최신 기록을 그대로 볼 수 있도록 미러링
    safeSet(LEGACY_PLAN_KEY, JSON.stringify({
      exam: state.exam || '',
      ck: state.ck || {},
      log: state.log || [],
      open: state.open || {}
    }));
    if (state.cards && Object.keys(state.cards).length) {
      safeSet(LEGACY_CARDS_KEY, JSON.stringify(state.cards));
    }
    if (state.core && Object.keys(state.core).length) {
      safeSet(LEGACY_CORE_KEY, JSON.stringify(state.core));
    }
    if (state.notes) {
      Object.keys(state.notes).forEach(function (k) {
        if (typeof state.notes[k] === 'string') {
          safeSet(LEGACY_NOTES_PREFIX + k, state.notes[k]);
        }
      });
    }
  }

  function absorbFreshLegacyAux(state) {
    // 15_1교시_골격카드나 개별 테마 HTML에서 새로 입력한 메모/카드/CORE 완료 상태를 통합 키로 흡수
    var changed = false;

    var cards = safeParse(safeGet(LEGACY_CARDS_KEY), null);
    if (cards && JSON.stringify(cards) !== JSON.stringify(state.cards)) {
      state.cards = Object.assign({}, state.cards, cards);
      changed = true;
    }

    var coreStore = safeParse(safeGet(LEGACY_CORE_KEY), null);
    if (coreStore && JSON.stringify(coreStore) !== JSON.stringify(state.core)) {
      state.core = coreStore;
      changed = true;
    }

    try {
      for (var i = 0; i < global.localStorage.length; i++) {
        var k = global.localStorage.key(i);
        if (k && k.indexOf(LEGACY_NOTES_PREFIX) === 0) {
          var sub = k.slice(LEGACY_NOTES_PREFIX.length);
          var val = global.localStorage.getItem(k);
          if (val !== null && val !== '' && state.notes[sub] !== val) {
            state.notes[sub] = val;
            changed = true;
          }
        }
      }
    } catch (e) {}

    return changed;
  }

  function ensureMigrated() {
    var existing = safeGet(SYNC_KEY);
    if (existing !== null) {
      var parsed = normalizeState(safeParse(existing, null));
      if (absorbFreshLegacyAux(parsed)) {
        parsed.updatedAt = Math.max(parsed.updatedAt, Date.now());
        safeSet(SYNC_KEY, JSON.stringify(parsed));
      }
      return parsed;
    }
    var mig = readLegacyBundle();
    safeSet(SYNC_KEY, JSON.stringify(mig.state));
    return mig.state;
  }

  function read() {
    return ensureMigrated();
  }

  function notifyData(state) {
    listeners.forEach(function (cb) {
      try { cb(state); } catch (e) {}
    });
  }

  function setStatus(state, message, lastSyncAt) {
    currentStatus = {
      state: state,
      message: message || '',
      lastSyncAt: lastSyncAt !== undefined ? lastSyncAt : currentStatus.lastSyncAt
    };
    statusListeners.forEach(function (cb) {
      try { cb(currentStatus); } catch (e) {}
    });
  }

  function save(nextState, opts) {
    opts = opts || {};
    var st = normalizeState(nextState);
    if (!opts.keepTimestamp) {
      st.updatedAt = Date.now();
    }
    safeSet(SYNC_KEY, JSON.stringify(st));
    mirrorToLegacy(st);
    if (!opts.silent) {
      notifyData(st);
    }
    if (!opts.skipPush && getUrl()) {
      schedulePush();
    }
    return st;
  }

  function mergeStates(localState, remoteState) {
    var loc = normalizeState(localState);
    var rem = normalizeState(remoteState);

    var winner, loser, source;
    if (rem.updatedAt > loc.updatedAt) {
      winner = JSON.parse(JSON.stringify(rem));
      loser = loc;
      source = 'remote';
    } else if (loc.updatedAt > rem.updatedAt) {
      winner = JSON.parse(JSON.stringify(loc));
      loser = rem;
      source = 'local';
    } else {
      winner = JSON.parse(JSON.stringify(loc));
      loser = rem;
      source = 'same';
    }

    // dailyDone은 어느 기기에서든 통과(passed===true)한 날짜 기록을 절대 유실하지 않도록 보존 병합
    var mergedDaily = Object.assign({}, loser.dailyDone || {}, winner.dailyDone || {});
    Object.keys(loser.dailyDone || {}).forEach(function (d) {
      var lv = loser.dailyDone[d];
      var wv = winner.dailyDone && winner.dailyDone[d];
      if (lv && lv.passed && (!wv || !wv.passed)) {
        mergedDaily[d] = lv;
      }
    });
    winner.dailyDone = mergedDaily;

    return { state: winner, source: source };
  }

  function getUrl() {
    return (safeGet(URL_KEY) || '').trim();
  }

  function setUrl(url) {
    var clean = String(url || '').trim();
    if (!clean) {
      try { global.localStorage.removeItem(URL_KEY); } catch (e) {}
      setStatus('idle', '동기화 URL이 해제되었습니다.');
      return '';
    }
    safeSet(URL_KEY, clean);
    setStatus('idle', '동기화 URL 저장됨');
    return clean;
  }

  function pullFromRemote() {
    var url = getUrl();
    if (!url) return Promise.resolve({ ok: false, reason: 'no-url' });
    var sep = url.indexOf('?') === -1 ? '?' : '&';
    var reqUrl = url + sep + 'action=get&_t=' + Date.now();
    return fetch(reqUrl, { method: 'GET', mode: 'cors', redirect: 'follow', credentials: 'omit' })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (json) {
        if (json && json.ok === false) throw new Error(json.error || 'server error');
        var remoteState = json && json.state ? json.state : json;
        return { ok: true, state: normalizeState(remoteState) };
      });
  }

  function pushToRemote(state, force) {
    var url = getUrl();
    if (!url) return Promise.resolve({ ok: false, reason: 'no-url' });
    var payload = {
      action: 'set',
      force: !!force,
      state: normalizeState(state)
    };
    return fetch(url, {
      method: 'POST',
      mode: 'cors',
      redirect: 'follow',
      credentials: 'omit',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify(payload)
    })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (json) {
        if (json && json.ok === false) throw new Error(json.error || 'server error');
        return { ok: true, response: json };
      });
  }

  function schedulePush() {
    if (pushTimer) clearTimeout(pushTimer);
    pushTimer = setTimeout(function () {
      pushTimer = null;
      syncNow({ preferPush: true });
    }, 800);
  }

  function syncNow(opts) {
    opts = opts || {};
    var url = getUrl();
    if (!url) {
      setStatus('unconfigured', 'Google Sheets 미연결 (로컬 저장 중)');
      return Promise.resolve({ ok: false, reason: 'no-url' });
    }
    if (syncInFlight && !opts.force) {
      return Promise.resolve({ ok: false, reason: 'busy' });
    }
    syncInFlight = true;
    setStatus('syncing', '동기화 중...');

    var localState = read();
    return pullFromRemote()
      .then(function (res) {
        if (!res.ok) throw new Error('pull failed');
        var merged = mergeStates(localState, res.state);
        if (merged.source === 'remote') {
          save(merged.state, { keepTimestamp: true, skipPush: true });
          // dailyDone 병합으로 원격보다 추가된 날짜가 있다면 재푸시
          var remDailyCount = Object.keys(res.state.dailyDone || {}).length;
          var newDailyCount = Object.keys(merged.state.dailyDone || {}).length;
          if (newDailyCount > remDailyCount) {
            return pushToRemote(merged.state, false).then(function () { return merged; });
          }
          return merged;
        } else if (merged.source === 'local' || opts.preferPush) {
          if (merged.state.updatedAt === 0) {
            return merged;
          }
          return pushToRemote(merged.state, !!opts.force).then(function () { return merged; });
        }
        return merged;
      })
      .then(function (merged) {
        var now = Date.now();
        var t = new Date(now).toTimeString().slice(0, 5);
        setStatus('ok', '동기화 완료 (' + t + ')', now);
        return { ok: true, state: merged.state, source: merged.source };
      })
      .catch(function (err) {
        setStatus('error', '동기화 실패 (로컬에 안전 저장됨)');
        return { ok: false, error: String(err && err.message || err) };
      })
      .finally(function () {
        syncInFlight = false;
      });
  }

  function isTodayPassed(state) {
    var st = state || read();
    var today = getTodayKey();
    return !!(st.dailyDone && st.dailyDone[today] && st.dailyDone[today].passed === true);
  }

  function getTodayRecord(state) {
    var st = state || read();
    var today = getTodayKey();
    return (st.dailyDone && st.dailyDone[today]) || null;
  }

  function markTodayPassed(info) {
    var st = read();
    var today = getTodayKey();
    st.dailyDone = st.dailyDone || {};
    st.dailyDone[today] = Object.assign(
      {
        passed: true,
        completedAt: new Date().toISOString()
      },
      info || {},
      { passed: true }
    );
    var saved = save(st);
    if (getUrl()) {
      syncNow({ preferPush: true });
    }
    return saved;
  }

  function exportJson() {
    return JSON.stringify(read());
  }

  function importJson(str) {
    var parsed = safeParse(str, null);
    if (!parsed) throw new Error('형식이 올바르지 않습니다.');
    var normalized = normalizeState(parsed);
    normalized.updatedAt = Date.now();
    return save(normalized);
  }

  function onUpdate(cb) {
    if (typeof cb === 'function') listeners.push(cb);
  }

  function onStatus(cb) {
    if (typeof cb === 'function') {
      statusListeners.push(cb);
      try { cb(currentStatus); } catch (e) {}
    }
  }

  // 앱으로 돌아올 때(아이폰/아이패드 탭 전환) 자동 Pull
  if (global.document && global.document.addEventListener) {
    global.document.addEventListener('visibilitychange', function () {
      if (global.document.visibilityState === 'visible' && getUrl()) {
        syncNow();
      }
    });
  }

  // 초기화: 최초 1회 자동 마이그레이션 실행
  ensureMigrated();
  if (getUrl()) {
    setStatus('idle', '연결됨 · 자동 동기화 대기');
  } else {
    setStatus('unconfigured', 'Google Sheets 미연결 (로컬 저장 중)');
  }

  global.PE141Sync = {
    SYNC_KEY: SYNC_KEY,
    URL_KEY: URL_KEY,
    read: read,
    save: save,
    getUrl: getUrl,
    setUrl: setUrl,
    syncNow: syncNow,
    pullFromRemote: pullFromRemote,
    pushToRemote: pushToRemote,
    getTodayKey: getTodayKey,
    isTodayPassed: isTodayPassed,
    getTodayRecord: getTodayRecord,
    markTodayPassed: markTodayPassed,
    exportJson: exportJson,
    importJson: importJson,
    onUpdate: onUpdate,
    onStatus: onStatus,
    getStatus: function () { return currentStatus; }
  };
})(window);
