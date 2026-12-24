---
name: web-survey-builder

description: >
  當學生或研究者提供問卷、心理量表或實驗問卷的文字檔（.txt / .md / .docx 轉出文字），
  希望將其轉換為可部署於 GitHub Pages 的響應式線上填答網頁（index.html），
  並自動串接 Google 試算表收件（Code.gs）與產出部署分析手冊（SETUP_GUIDE.md），
  特別包含需要在問卷或選項中嵌入圖片、圖表、YouTube/MP4 影片、反向題、NA 選項、
  跳題邏輯或實驗隨機分組時，請使用本 Skill。

version: "1.0"

author: "AI Agent 課程"

tags:
  - Web Survey
  - 線上問卷
  - 量表建置
  - GitHub Pages
  - Google Sheets
  - Apps Script
  - 多媒體問卷
---

# 學術問卷與量表線上網頁建置 Skill (web-survey-builder)

## Skill 目的

本 Skill 協助研究生與研究者，將手邊的純文字或 Markdown 問卷／量表規格，快速轉化為**零費用、免第三方付費表單平台、資料完全自主掌控**的線上收件系統（**GitHub Pages 靜態網頁 × Google 試算表 Apps Script 後端**）：

1. **完整支援學術量表與多媒體刺激物：** 涵蓋人口統計、Likert 多點量表（含 `NA` 與隱藏式反向題編碼）、語意差異量表、矩陣題、Top-K 排序題、條件跳題、實驗隨機分派，以及**題幹／選項插圖（含點擊放大燈箱）**與**YouTube／本機短片嵌入**。
2. **前後端 100% 欄位對齊與研究倫理防呆：** 強制將前端 `index.html` 的每個題項變數名與後端 `Code.gs` 的 `COLUMNS` 精準對齊，自動生成試算表「原始資料」與「欄位對照表（Codebook）」雙分頁，並內建 `LockService` 併發鎖定、試算表公式注入防護與 `localStorage` 草稿自動暫存。
3. **自動化驗證閘門：** 透過 `@Script(scripts/validate_survey.py)` 自動檢核欄位一致性、CORS 安全設定、JavaScript 語法、本機圖片／影片路徑存在性與 GitHub 檔案大小上限，避免學生 push 後出現破圖或送出失敗。

---

## 支援資源與檔案結構

```text
skills/web_survey_builder/
│
├── SKILL.md                                # 核心六步 SOP 與驗收規範
├── resources/
│   ├── design_and_media_guidelines.md      # 題型轉換規則、量表編碼、圖片/影片嵌入與防呆準則
│   ├── gas_backend_template.gs             # 可複用 Google Apps Script 後端範本（LockService / NA / 防注入）
│   └── setup_guide_template.md             # 可複用 GitHub Pages × Google Sheets 部署與分析手冊範本
├── examples/
│   └── sample_survey_spec.md               # 學生輸入問卷範例（含量表、反向題、圖片刺激物與影片嵌入）
└── scripts/
    └── validate_survey.py                  # 自動化欄位對齊、多媒體路徑／大小、CORS 與語法驗證腳本
```

---

## 何時應使用本 Skill？

當使用者提出下列需求時，Agent 應主動啟用本 Skill：
- 「這是我寫好的問卷 Markdown／文字檔，幫我做成可以放上 GitHub Pages 的線上問卷」
- 「幫我把這個心理量表做成網頁，資料存到 Google 試算表，還要附教學手冊」
- 「我的實驗問卷裡有圖片圖表和 YouTube 影片，想讓受試者看完後填答量表」
- 「幫我檢查剛剛產生的 `index.html` 和 `Code.gs` 欄位有沒有對齊、圖片路徑正不正確」

---

## 嚴格執行工作流程（六步 SOP）

### 第一步：讀取問卷來源檔與專案脈絡（Input Ingestion）
1. 詢問或讀取學生提供的問卷／量表檔案（`.md`、`.txt` 或對話貼上的題目清單），以及欲納入問卷的圖片、圖表或影片清單（本機檔案路徑或 YouTube / Vimeo 網址）。
2. 若專案根目錄存在 `PROJECT.md`，依 `AGENTS.md` 規則先唯讀確認研究主題與研究對象，確保知情同意書與欄位命名契合研究情境；嚴禁修改 `01_papers/` 內任何原件。
3. 參考 `@Example(examples/sample_survey_spec.md)` 辨識問卷中的所有區塊、題型、量表點數、反向題標記、跳題條件與多媒體掛載點。

### 第二步：確認關鍵設計參數（HITL 規格對齊）
在開始寫程式前，先向學生快速確認以下 5 項關鍵參數（若學生來源檔已寫明則直接摘要確認，勿過度冗長發問）：
1. **匿名或追蹤模式：** 全程匿名（預設推薦，不收姓名學號）或需收集配對代碼／學號？是否需要研究倫理知情同意書（選「不同意」即溫和結束不收資料）？
2. **量表細節：** 是否需要「不清楚／不適用（`NA`）」選項？是否有反向題（`[R]`）、注意力檢核題或隨機分組（如 A/B 影片組）？
3. **多媒體處理方式：**
   - **圖片／圖表：** 確認圖片存放於輸出目錄的 `media/`（建議單張 `< 2 MB`，純英數底線檔名）或外部穩定 URL；是否需要點擊放大檢視（Lightbox）？
   - **影片：** 超過 `15 MB` 之影片**強烈建議上傳 YouTube（設為「不公開 Unlisted」）**改以響應式 `<iframe>` 嵌入，避免超過 GitHub 檔案限制或載入過慢；`<= 15 MB` 之短片可置於 `media/` 使用 HTML5 `<video>`。是否需要記錄觀看秒數或確認看完才作答？
4. **防誤填機制：** 是否啟用選配課程／研究驗證碼（`REQUIRE_PASSCODE`）？是否記錄填答耗時（`duration_seconds`，協助剔除極速亂填無效樣本）？
5. **輸出目錄規劃：** 預設輸出結構如下（可依學生指定調整）：
   - 網頁與媒體：`docs/index.html`（及 `docs/media/`）— 方便直接啟用 GitHub Pages `/docs`
   - 後端與手冊：`survey_backend/Code.gs` 與 `survey_backend/SETUP_GUIDE.md`（或置於 `04_research_data/<survey_name>/`）

### 第三步：設計標準化變數結構與多媒體資產整理（Schema & Media Prep）
1. 詳讀 `@Resource(resources/design_and_media_guidelines.md)`，為每一題建立簡潔、具語意、全小寫蛇形命名（`snake_case`）的英文欄位代碼（如 `q1_age`, `scale_a_01`, `scale_a_02_r`, `top_1_item`）。
2. 若學生有提供本機圖片或短片，將檔案複製或整理至 `<web_dir>/media/`，確保檔名不含空格與特殊符號（建議英數字與底線），並在網頁中一律使用相對路徑 `./media/<filename>`（確保在 GitHub Pages 子路徑 `https://<user>.github.io/<repo>/` 下不會破圖，**嚴禁使用 `/media/...` 根路徑**）。

### 第四步：生成三大核心產出檔案（Artifact Generation）
嚴格確保三份檔案之間 100% 同步：

1. **生成響應式單檔網頁（`index.html`）：**
   - 手機與電腦自適應版面、頂部即時必填進度條、區塊導覽、`localStorage` 自動暫存草稿、防重複送出與未設定網址時的「預覽測試模式」。
   - **CORS 鐵律：** 呼叫 Google Apps Script 時，**必須**使用 `method: "POST"`, `mode: "cors"`, `redirect: "follow"`, `headers: { "Content-Type": "text/plain;charset=utf-8" }` 送出 JSON 字串（**嚴禁**設為 `application/json`，否則瀏覽器會觸發 CORS `OPTIONS` preflight 導致送出失敗）。
   - **多媒體鐵律：** 圖片使用 `loading="lazy"` 與響應式最大寬度，重要圖表提供點擊放大 Lightbox；YouTube 影片使用 16:9 響應式容器與 `youtube-nocookie.com`；本機 `<video>` 加上 `controls playsinline preload="metadata"`。
   - 反向題在前端**嚴禁顯示「反向題」字樣**，僅於 `Codebook` 與分析腳本中標註。
   - 若問卷啟用「不參與研究」知情同意分流，選擇不同意時應隱藏後續題目並顯示友善致謝頁，不送出資料。
2. **生成 Google 試算表後端（`Code.gs`）：**
   - 基於 `@Resource(resources/gas_backend_template.gs)` 客製化 `COLUMNS` 陣列，包含 `key`、`label`、`group`、`numeric`、`allowNa`、`reverse` 等完整中繼資料。
   - 保留 `setupSheets()`（自動建立「問卷原始資料」與「欄位對照表」雙分頁）、`doGet()` 健康檢查、`doPost()`（含 `LockService.getScriptLock()`、`EXPECTED_PASSCODE` 檢查、`formatCellValue_` 保留 `"NA"` 與防止 `= + - @` 公式注入）。
3. **生成部署與分析手冊（`SETUP_GUIDE.md`）：**
   - 基於 `@Resource(resources/setup_guide_template.md)` 客製化，包含 Google 試算表授權與 Web App 部署步驟（含 Google 未驗證提示處置與「建立新版本」提醒）、GitHub Pages 上線教學、多媒體檔案檢查清單，以及對應本問卷欄位的 Python `pandas` 分析起始碼（含 `NA` 處理、反向題轉換公式、分組／量表構面計分範例）。

### 第五步：執行自動化合規與多媒體驗證（Mandatory Validation Gate）
產出檔案後，**必須**執行 `@Script(scripts/validate_survey.py)` 進行自動化稽核：

```bash
python .agents/skills/web_survey_builder/scripts/validate_survey.py \
  --html <path/to/index.html> \
  --gas <path/to/Code.gs> \
  --guide <path/to/SETUP_GUIDE.md>
```
（若本 Skill 存放於 `skills/web_survey_builder/`，請將腳本路徑改為 `skills/web_survey_builder/scripts/validate_survey.py`。）

- 驗證項目包含：前後端欄位 100% 一致性、CORS `text/plain` 安全設定、`LockService` 與公式注入防護檢查、JS 語法驗證（若本機有 Node.js），以及所有本機 `./media/` 圖片與影片的存在性、命名與檔案大小檢查。
- 若回傳 `[FAIL]`，必須立即修正錯誤並重新驗證，直到終端機回傳 **`[PASS]`**。

### 第六步：交付與上線前檢查簡報（Handoff）
向學生簡潔回報：
1. 三個核心產出檔（及 `media/` 素材）的點擊連結與欄位總數摘要。
2. `validate_survey.py` 的驗證結果（若有 `[WARN]` 如圖片偏大或影片建議改傳 YouTube，須明確提醒）。
3. 提醒學生先雙擊本機開啟 `index.html` 預覽版面與多媒體顯示效果，再依 `SETUP_GUIDE.md` 填入 `GAS_WEB_APP_URL` 並 push 上 GitHub Pages。
