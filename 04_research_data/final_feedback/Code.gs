/**
 * =============================================================================
 * AI Agent 學術研究與文獻探討實務（115-2 人工智慧協同文獻分析）
 * 期末學習回饋與教學實踐問卷 — Google Apps Script 後端接收器 (v2)
 * =============================================================================
 * 使用方式：
 * 1. 開啟你事先建立的 Google 試算表。
 * 2. 點選上方選單「擴充功能」→「Apps Script」。
 * 3. 將本檔案全部程式碼貼入 Code.gs 並儲存。
 * 4. （建議）先手動執行一次 `setupSheets` 函式，自動建立資料表頭與欄位對照表。
 *    ※ 若先前已執行過舊版 setupSheets，請先清空「期末回饋原始資料」再重新執行。
 * 5. 點選右上角「部署」→「新增部署作業」→ 類型選「網頁應用程式」：
 *    - 執行身分：我（你的 Google 帳號）
 *    - 誰可以存取：所有人
 * 6. 複製產生的「網頁應用程式網址」，貼入 docs/index.html 的 CONFIG.GAS_WEB_APP_URL。
 * =============================================================================
 */

const SHEET_DATA_NAME = "期末回饋原始資料";
const SHEET_CODEBOOK_NAME = "欄位對照表";

/**
 * 選配防呆驗證碼：
 * - 若留空 ""，則不檢查驗證碼（學生直接開啟網頁即可填寫送出）。
 * - 若填入字串（例如 "AI1152"），請同步在 docs/index.html 將 CONFIG.REQUIRE_PASSCODE 設為 true。
 */
const EXPECTED_PASSCODE = "";

/**
 * 完整欄位規格（順序即為試算表第 1 列之欄位順序，與 docs/index.html 100% 對應）
 * - 第一列採用英文標準變數名，方便直接匯出 CSV 供 Python (pandas) / R / SPSS 分析。
 * - Part 2 (2.1 與 2.2) 之「尚未操作／不適用」與「不清楚／無法判斷」皆統一儲存為文字 "NA"。
 */
const COLUMNS = [
  // 系統後設資料
  { key: "server_received_at", label: "伺服器收件時間 (Asia/Taipei)", rq: "Meta", numeric: false },
  { key: "submission_id", label: "收執編號", rq: "Meta", numeric: false },
  { key: "course_code", label: "課程代碼", rq: "Meta", numeric: false },
  { key: "client_submitted_at", label: "前端送出時間 (ISO)", rq: "Meta", numeric: false },

  // Part 1：身分、研究同意與投入概況
  { key: "student_id", label: "學號", rq: "Part1", numeric: false },
  { key: "student_name", label: "姓名", rq: "Part1", numeric: false },
  { key: "research_consent", label: "研究資料知情同意 (agree / course_only)", rq: "Ethics", numeric: false },
  { key: "prior_ai_exp", label: "修課前 AI 研究經驗", rq: "Part1", numeric: false },
  { key: "weekly_total_hours", label: "包含課內與課外平均每週投入時數（小時）", rq: "Part1", numeric: true },

  // Part 2：七大課程階段評估（Ch 00 - Ch 10）與鷹架機制（RQ1；支援 NA）
  { key: "mod_s0_help", label: "階段零 (Ch00-01 環境與PROJECT.md) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s0_diff", label: "階段零 (Ch00-01 環境與PROJECT.md) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s1_help", label: "階段一 (Ch02-03 OpenAlex/MCP/CrossRef) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s1_diff", label: "階段一 (Ch02-03 OpenAlex/MCP/CrossRef) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s2_help", label: "階段二 (Ch04-05 文字工程與本機RAG) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s2_diff", label: "階段二 (Ch04-05 文字工程與本機RAG) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s3_help", label: "階段三 (Ch06 批判精讀與閱讀卡片/CardHub) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s3_diff", label: "階段三 (Ch06 批判精讀與閱讀卡片/CardHub) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s4_help", label: "階段四 (Ch07-08 BERTopic與概念文獻矩陣) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s4_diff", label: "階段四 (Ch07-08 BERTopic與概念文獻矩陣) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s5_help", label: "階段五 (Ch09 CARS空白與口試壓力測試) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s5_diff", label: "階段五 (Ch09 CARS空白與口試壓力測試) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s6_help", label: "階段六 (Ch10 Multi-Agent團隊設計與動態派工) - 幫助度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "mod_s6_diff", label: "階段六 (Ch10 Multi-Agent團隊設計與動態派工) - 難度 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "scaf_pacing", label: "鷹架：漸進式節奏設計有助學習 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "scaf_project_md", label: "鷹架：PROJECT.md/AGENTS.md 上下文規格對齊效果 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "scaf_skills_mcp", label: "鷹架：Skills/MCP 工具鏈降低工程門檻 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },
  { key: "scaf_topic_fit", label: "鷹架：工作流適配個人研究領域與題目 (1-5 或 NA)", rq: "RQ1", numeric: true, allowNa: true },

  // Part 3：認知負荷、回顧式前後自我效能與角色轉變（RQ2）
  { key: "cl_mental_effort", label: "認知負荷：心智投入度 (1-5)", rq: "RQ2", numeric: true },
  { key: "cl_frustration", label: "認知負荷：挫折與焦慮感 (1-5)", rq: "RQ2", numeric: true },
  { key: "cl_task_complexity", label: "認知負荷：任務難度認知 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_topic_pre", label: "自我效能（修課前）：題目與文獻邊界清晰度 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_topic_post", label: "自我效能（修課後）：題目與文獻邊界清晰度 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_agent_pre", label: "自我效能（修課前）：與 AI Agent 協作信心 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_agent_post", label: "自我效能（修課後）：與 AI Agent 協作信心 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_rq_pre", label: "自我效能（修課前）：RQ 與學術空白掌握信心 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_rq_post", label: "自我效能（修課後）：RQ 與學術空白掌握信心 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_search_pre", label: "自我效能（修課前）：系統檢索與概念綜整能力 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_search_post", label: "自我效能（修課後）：系統檢索與概念綜整能力 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_motiv_pre", label: "研究動機（修課前）：論文深化與寫作掌控感 (1-5)", rq: "RQ2", numeric: true },
  { key: "eff_motiv_post", label: "研究動機（修課後）：論文深化與寫作掌控感 (1-5)", rq: "RQ2", numeric: true },
  { key: "shift_paradigm", label: "認知轉變：從 Chatbot 使用者轉為 Agent 研究指揮者 (1-5)", rq: "RQ2", numeric: true },
  { key: "shift_critical", label: "認知轉變：提升批判驗證與事實核對意識 (1-5)", rq: "RQ2", numeric: true },
  { key: "shift_continue", label: "持續使用意願：未來論文／研究持續沿用工作區 (1-5)", rq: "RQ2", numeric: true },

  // Part 4：人機協作瓶頸（RQ3）
  { key: "tech_barriers", label: "遭遇之技術與環境障礙（複選，以 | 分隔）", rq: "RQ3", numeric: false },
  { key: "tech_barriers_other", label: "技術障礙補充說明", rq: "RQ3", numeric: false },
  { key: "collab_barriers", label: "遭遇之認知與協作瓶頸（複選，以 | 分隔）", rq: "RQ3", numeric: false },
  { key: "collab_barriers_other", label: "協作瓶頸補充說明", rq: "RQ3", numeric: false },
  { key: "hallucination_freq", label: "發現 Agent 幻覺或事實偏誤頻率", rq: "RQ3", numeric: false },

  // Part 5：關鍵單元排序（Top 3）與質性反思
  { key: "top_val_1_item", label: "最有收穫 Top 1：項目", rq: "RQ1/Qual", numeric: false },
  { key: "top_val_1_reason", label: "最有收穫 Top 1：理由", rq: "RQ1/Qual", numeric: false },
  { key: "top_val_2_item", label: "最有收穫 Top 2：項目", rq: "RQ1/Qual", numeric: false },
  { key: "top_val_2_reason", label: "最有收穫 Top 2：理由", rq: "RQ1/Qual", numeric: false },
  { key: "top_val_3_item", label: "最有收穫 Top 3：項目", rq: "RQ1/Qual", numeric: false },
  { key: "top_val_3_reason", label: "最有收穫 Top 3：理由", rq: "RQ1/Qual", numeric: false },
  { key: "top_chal_1_item", label: "最卡關／最需改進 Top 1：項目（必填）", rq: "RQ3/Qual", numeric: false },
  { key: "top_chal_1_reason", label: "最卡關／最需改進 Top 1：說明與建議（必填）", rq: "RQ3/Qual", numeric: false },
  { key: "top_chal_2_item", label: "最卡關／最需改進 Top 2：項目（選填）", rq: "RQ3/Qual", numeric: false },
  { key: "top_chal_2_reason", label: "最卡關／最需改進 Top 2：說明與建議（選填）", rq: "RQ3/Qual", numeric: false },
  { key: "top_chal_3_item", label: "最卡關／最需改進 Top 3：項目（選填）", rq: "RQ3/Qual", numeric: false },
  { key: "top_chal_3_reason", label: "最卡關／最需改進 Top 3：說明與建議（選填）", rq: "RQ3/Qual", numeric: false },
  { key: "open_role_reflection", label: "開放題（選填）：人機協作心態轉變反思", rq: "RQ2/Qual", numeric: false }
];

/**
 * 手動初始化工具：在 Apps Script 編輯器中點選執行 `setupSheets`
 * 可預先建立「期末回饋原始資料」與「欄位對照表」兩個工作表。
 */
function setupSheets() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  ensureDataSheet_(ss);
  ensureCodebookSheet_(ss);
}

/**
 * GET 健康檢查：直接以瀏覽器開啟 Web App 網址時，確認端點已正常部署。
 */
function doGet() {
  return jsonResponse_({
    status: "ok",
    version: "v2",
    service: "AI Agent Course Final Feedback Collector",
    sheet: SHEET_DATA_NAME,
    column_count: COLUMNS.length,
    passcode_required: EXPECTED_PASSCODE !== ""
  });
}

/**
 * POST 接收器：接收 GitHub Pages 網頁送來的 JSON 問卷資料並寫入試算表。
 */
function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    // 防止課堂上多位同學同秒送出造成寫入衝突
    lock.waitLock(15000);

    if (!e || !e.postData || !e.postData.contents) {
      return jsonResponse_({ status: "error", message: "未收到有效資料內容。" });
    }

    const payload = JSON.parse(e.postData.contents);

    // 選配課程驗證碼檢查
    if (EXPECTED_PASSCODE && String(payload.course_passcode || "").trim() !== EXPECTED_PASSCODE) {
      return jsonResponse_({ status: "error", message: "課程驗證碼錯誤，請向授課教師確認。" });
    }

    // 基本必填欄位檢查
    if (!String(payload.student_id || "").trim() || !String(payload.student_name || "").trim()) {
      return jsonResponse_({ status: "error", message: "缺少必要欄位：學號或姓名。" });
    }

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ensureDataSheet_(ss);

    const serverTime = Utilities.formatDate(new Date(), "Asia/Taipei", "yyyy-MM-dd HH:mm:ss");
    payload.server_received_at = serverTime;

    const row = COLUMNS.map(col => formatCellValue_(payload[col.key], col.numeric, Boolean(col.allowNa)));
    sheet.appendRow(row);
    const rowNumber = sheet.getLastRow();

    return jsonResponse_({
      status: "ok",
      submission_id: payload.submission_id || "",
      received_at: serverTime,
      row_number: rowNumber
    });
  } catch (err) {
    return jsonResponse_({
      status: "error",
      message: "寫入失敗：" + (err && err.message ? err.message : String(err))
    });
  } finally {
    lock.releaseLock();
  }
}

/**
 * 建立或取得原始資料表，若為空表則自動填入表頭並凍結首列。
 */
function ensureDataSheet_(ss) {
  let sheet = ss.getSheetByName(SHEET_DATA_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_DATA_NAME);
  }
  if (sheet.getLastRow() === 0) {
    const headers = COLUMNS.map(c => c.key);
    sheet.appendRow(headers);
    const headerRange = sheet.getRange(1, 1, 1, headers.length);
    headerRange.setFontWeight("bold");
    headerRange.setBackground("#1e3a8a");
    headerRange.setFontColor("#ffffff");
    sheet.setFrozenRows(1);
  }
  return sheet;
}

/**
 * 建立欄位對照表（Codebook），方便對照英文欄位與中文題意／RQ。
 */
function ensureCodebookSheet_(ss) {
  let sheet = ss.getSheetByName(SHEET_CODEBOOK_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_CODEBOOK_NAME);
  }
  sheet.clear();
  const rows = [["欄位代碼 (Column Key)", "中文題目與說明", "對應研究問題 / 類別", "數值型別"]];
  COLUMNS.forEach(c => {
    const typeLabel = c.numeric ? (c.allowNa ? "Number / NA" : "Number") : "Text";
    rows.push([c.key, c.label, c.rq, typeLabel]);
  });
  sheet.getRange(1, 1, rows.length, 4).setValues(rows);
  const headerRange = sheet.getRange(1, 1, 1, 4);
  headerRange.setFontWeight("bold");
  headerRange.setBackground("#0f766e");
  headerRange.setFontColor("#ffffff");
  sheet.setFrozenRows(1);
  sheet.autoResizeColumns(1, 4);
}

/**
 * 格式化並防止 Google Sheets 公式注入 (CSV/Formula Injection)。
 * 若允許 NA 且收到的值為 "NA"，保留為文字 "NA" 以供統計軟體自動識別為遺漏值。
 */
function formatCellValue_(raw, isNumeric, allowNa) {
  if (raw === null || raw === undefined || raw === "") {
    return "";
  }
  const trimmed = String(raw).trim();
  if (allowNa && trimmed.toUpperCase() === "NA") {
    return "NA";
  }
  if (isNumeric) {
    const num = Number(trimmed);
    return isNaN(num) ? "" : num;
  }
  if (/^[=+\-@\t\r]/.test(trimmed)) {
    return "'" + trimmed;
  }
  return trimmed;
}

function jsonResponse_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
