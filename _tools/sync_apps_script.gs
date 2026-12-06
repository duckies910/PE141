/**
 * _tools/sync_apps_script.gs
 * 발송배전기술사 141회 3대 기기(맥북·아이패드·아이폰) Google Sheets 동기화 웹앱 + 밤 21:00 생존 퀴즈 알림
 *
 * [초간단 설치 방법]
 * 1. Google Sheets 새 스프레드시트 생성 → 상단 메뉴 [확장 프로그램] → [Apps Script] 클릭
 * 2. 기존 코드를 모두 지우고 이 파일 전체를 복사해서 붙여넣기 → 저장(Ctrl+S / Cmd+S)
 * 3. 아래 NTFY_TOPIC을 본인만의 비밀 토픽 이름으로 변경 (예: 'pe141-seongkeun-alert')
 * 4. 오른쪽 위 [배포] → [새 배포] → 유형: [웹 앱]
 *    - 다음 사용자 권한으로 실행: 나
 *    - 액세스 권한이 있는 사용자: 모든 사용자
 *    → [배포] 클릭 후 권한 승인 → 나오는 웹 앱 URL을 복사해 학습앱 [☁ 동기화 설정]에 붙여넣기!
 * 5. (선택) 밤 21시 자동 알림 설정:
 *    - Apps Script 상단 실행 함수 선택에서 `installDaily21hTrigger` 선택 후 [실행] 1회 클릭
 *    - 아이폰 App Store에서 무료 `ntfy` 앱 설치 → 위에서 정한 NTFY_TOPIC 구독!
 */

var SHEET_NAME = 'PE141_SYNC';
var NTFY_TOPIC = 'pe141-my-secret-topic'; // ★ 본인만의 영문+숫자 토픽명으로 바꿔주세요
var APP_QUIZ_URL = 'https://duckies910.github.io/PE141/quiz.html?gate=1';

function getOrCreateSheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
    sheet.getRange('A1:B1').setValues([['STATE_JSON', 'UPDATED_AT_KST']]);
    sheet.getRange('A2:B2').setValues(['{"updatedAt":0}', '']);
    sheet.getRange('A4:B8').setValues([
      ['항목', '현재 상태'],
      ['시험일', '-'],
      ['오늘 생존 퀴즈 통과', '미완료'],
      ['누적 손답안 편수', 0],
      ['체크된 학습 항목 수', 0]
    ]);
    sheet.setColumnWidth(1, 240);
    sheet.setColumnWidth(2, 260);
  }
  return sheet;
}

function readState_() {
  var sheet = getOrCreateSheet_();
  var raw = String(sheet.getRange('A2').getValue() || '').trim();
  if (!raw) return { updatedAt: 0 };
  try {
    var parsed = JSON.parse(raw);
    return parsed && typeof parsed === 'object' ? parsed : { updatedAt: 0 };
  } catch (e) {
    return { updatedAt: 0 };
  }
}

function writeState_(state) {
  var sheet = getOrCreateSheet_();
  var nowKst = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss');
  var todayKst = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd');

  sheet.getRange('A2').setValue(JSON.stringify(state));
  sheet.getRange('B2').setValue(nowKst);

  var dailyDone = state.dailyDone || {};
  var todayPassed = !!(dailyDone[todayKst] && dailyDone[todayKst].passed === true);
  var logCount = Array.isArray(state.log) ? state.log.length : 0;
  var ckCount = 0;
  if (state.ck && typeof state.ck === 'object') {
    Object.keys(state.ck).forEach(function (k) {
      if (state.ck[k]) ckCount++;
    });
  }

  sheet.getRange('B5:B8').setValues([
    [state.exam || '미설정'],
    [todayPassed ? '통과 완료 (' + todayKst + ')' : '미완료 (' + todayKst + ')'],
    [logCount],
    [ckCount]
  ]);
}

function mergeStatesServer_(current, incoming, force) {
  var curTs = Number(current && current.updatedAt) || 0;
  var incTs = Number(incoming && incoming.updatedAt) || 0;

  var winner = (force || incTs >= curTs) ? incoming : current;
  var loser = (winner === incoming) ? current : incoming;

  var merged = JSON.parse(JSON.stringify(winner || { updatedAt: 0 }));
  merged.dailyDone = merged.dailyDone || {};
  var loserDaily = (loser && loser.dailyDone) || {};

  // 어느 기기에서든 통과(passed===true)한 날짜는 유실되지 않게 보존
  Object.keys(loserDaily).forEach(function (d) {
    if (loserDaily[d] && loserDaily[d].passed && (!merged.dailyDone[d] || !merged.dailyDone[d].passed)) {
      merged.dailyDone[d] = loserDaily[d];
    }
  });
  return merged;
}

function jsonOut_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function doGet(e) {
  var action = (e && e.parameter && e.parameter.action) || 'get';
  if (action === 'ping') {
    return jsonOut_({
      ok: true,
      service: 'PE141_SYNC',
      timeKst: Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss')
    });
  }
  var state = readState_();
  return jsonOut_({ ok: true, state: state });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var body = (e && e.postData && e.postData.contents) || '{}';
    var req = JSON.parse(body);
    var incoming = (req && req.state) ? req.state : req;
    var force = !!(req && req.force);

    var current = readState_();
    var merged = mergeStatesServer_(current, incoming, force);
    writeState_(merged);

    return jsonOut_({ ok: true, state: merged });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

/**
 * 매일 밤 21:00 시간 트리거로 실행:
 * 당일 생존 퀴즈(dailyDone[today].passed)가 미완료면 ntfy.sh로 푸시 알림 발송
 */
function checkDailyQuotaAndNotify() {
  var state = readState_();
  var todayKst = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd');
  var done = state.dailyDone && state.dailyDone[todayKst] && state.dailyDone[todayKst].passed === true;

  if (done) {
    Logger.log('[' + todayKst + '] 오늘 생존 퀴즈 이미 완료됨. 알림 생략.');
    return;
  }

  if (!NTFY_TOPIC || NTFY_TOPIC === 'pe141-my-secret-topic') {
    Logger.log('NTFY_TOPIC을 본인 토픽명으로 설정해 주세요.');
    return;
  }

  var url = 'https://ntfy.sh/' + encodeURIComponent(NTFY_TOPIC);
  var message = '⚡ 오늘(' + todayKst + ') 1일 생존 퀴즈가 아직 미완료입니다!\n잠들기 전 5분만 투자해 생존 기록을 남기세요.';

  UrlFetchApp.fetch(url, {
    method: 'post',
    contentType: 'text/plain; charset=utf-8',
    headers: {
      'Title': 'PE141 1일 생존 퀴즈 미완료 알림',
      'Priority': 'high',
      'Tags': 'zap,books',
      'Click': APP_QUIZ_URL
    },
    payload: message,
    muteHttpExceptions: true
  });
  Logger.log('[' + todayKst + '] ntfy.sh 푸시 알림 전송 완료.');
}

/**
 * 1회만 실행하면 매일 밤 21:00(KST) 자동 알림 트리거가 등록됩니다.
 */
function installDaily21hTrigger() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'checkDailyQuotaAndNotify') {
      ScriptApp.deleteTrigger(t);
    }
  });
  ScriptApp.newTrigger('checkDailyQuotaAndNotify')
    .timeBased()
    .atHour(21)
    .everyDays(1)
    .inTimezone('Asia/Seoul')
    .create();
  Logger.log('매일 밤 21:00(Asia/Seoul) checkDailyQuotaAndNotify 트리거 등록 완료');
}
