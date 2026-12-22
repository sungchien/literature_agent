# 期末回饋單部署與資料收件指南（GitHub Pages × Google Sheets）

本指南說明如何將課程期末回饋網頁上線至 GitHub Pages，並透過 Google Apps Script 將學生填答結果即時寫入你事先建立的 Google 試算表。

## 檔案位置一覽

| 檔案 | 用途 |
| :--- | :--- |
| [docs/index.html](../../docs/index.html) | 單檔響應式期末回饋網頁（涵蓋 Ch 00–10，可直接由 GitHub Pages 託管） |
| [Code.gs](Code.gs) | Google Apps Script 後端程式（貼入 Google 試算表使用） |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | 本部署手冊與欄位編碼對照說明 |

---

## 步驟一：建立 Google 試算表並部署 Apps Script（約 3 分鐘）

1. 開啟 [Google 試算表](https://sheets.google.com/)，建立一份新試算表（例如命名為 `115-2_AI_Agent_期末回饋資料`）。
2. 點選上方選單：**擴充功能 → Apps Script**。
3. 刪除編輯器中預設的 `function myFunction() {}`，將本資料夾中的 `Code.gs` **完整複製貼上**，按下 `Ctrl + S` 儲存專案。
4. **初始化工作表（建議先執行一次）：**
   - 在上方工具列的函式下拉選單中選擇 `setupSheets`，點選 **執行**。
   - 第一次執行會跳出 Google 權限授權視窗：點選 **審查權限 → 選擇你的 Google 帳號 → 左下角「進階」→「前往……（不安全）」→「允許」**（因為這是你自己剛建立的個人腳本，尚未送 Google 商店審核，屬正常現象）。
   - 回到 Google 試算表，即可看到系統已自動建立 **`期末回饋原始資料`**（含凍結表頭）與 **`欄位對照表`** 兩個工作表。
5. **部署為網頁應用程式（Web App）：**
   - 點選 Apps Script 右上角 **部署 → 新增部署作業**。
   - 點選左側齒輪圖示，類型選擇 **網頁應用程式**。
   - 設定以下兩項關鍵權限：
     - **執行身分**：`我`（你的 Google 帳號）
     - **誰可以存取**：`所有人`（讓同學無須登入 Google 帳號即可由 GitHub Pages 送出）
   - 點選 **部署**，複製畫面上產生的 **網頁應用程式網址**（格式為 `https://script.google.com/macros/s/AKfycb.../exec`）。
6. **快速健康檢查：** 直接用瀏覽器開啟剛複製的網址，若看到以下 JSON 即代表後端部署成功：
   ```json
   {"status":"ok","service":"AI Agent Course Final Feedback Collector","sheet":"期末回饋原始資料","passcode_required":false}
   ```

> **重要提醒**：日後若曾修改 `Code.gs` 程式碼，請點選「部署 → 管理部署作業 → 編輯（鉛筆圖示）→ 版本選『建立新版本』→ 部署」，新修改才會生效。

---

## 步驟二：將 Apps Script 網址填入網頁

1. 開啟 [docs/index.html](../../docs/index.html)，搜尋 `GAS_WEB_APP_URL`。
2. 將 `PASTE_YOUR_GOOGLE_APPS_SCRIPT_WEB_APP_URL_HERE` 替換為步驟一複製的網址：
   ```javascript
   const CONFIG = {
     GAS_WEB_APP_URL: "https://script.google.com/macros/s/你的部署ID/exec",
     REQUIRE_PASSCODE: false,
     COURSE_CODE: "115-2_literature_agent",
     STORAGE_KEY: "literature_agent_final_feedback_v1"
   };
   ```
3. **（選配）開啟課程驗證碼防誤填**：
   - 若擔心公開網址被外部陌生人誤填，可在 `Code.gs` 設定 `const EXPECTED_PASSCODE = "AI1152";`（重新建立新版本部署），並將 `docs/index.html` 的 `REQUIRE_PASSCODE` 改為 `true`，課堂上口頭公布驗證碼即可。

---

## 步驟三：Push 上 GitHub 並開啟 GitHub Pages

### 方式 A：直接使用現有課程儲存庫（最省事）

本網頁已放置在 `docs/index.html`，GitHub Pages 原生支援直接從 `main` 分支的 `/docs` 目錄發佈：

```powershell
git add docs/index.html 04_research_data/final_feedback/
git commit -m "Add end-of-semester course feedback webpage (Ch 00-10)"
git push origin main
```

接着前往 GitHub 儲存庫網頁：
1. 點選 **Settings → Pages**。
2. 在 **Build and deployment → Source** 選擇 **Deploy from a branch**。
3. **Branch** 選擇 `main`，資料夾選擇 **`/docs`**，按下 **Save**。
4. 等待約 1–2 分鐘，頁面會顯示正式網址（例如 `https://sungchien.github.io/literature_agent/`），即可直接分享給修課同學填寫！

### 方式 B：獨立建立一個專門放問卷的新儲存庫

若不希望問卷與課程講義共用同一個 repo，只需將 `docs/index.html` 複製到新儲存庫根目錄，推送後於該 repo 的 **Settings → Pages** 選擇 `main` / `/ (root)` 即可。

---

## 步驟四：試填驗證與後續 SoTL 資料分析建議

1. **上線前先自行試填 1 筆**：用電腦與手機各開一次網址試填一筆測試資料（例如學號填 `TEST001`），確認 Google 試算表 **`期末回饋原始資料`** 有即時新增一列，測試完畢後將該測試列刪除即可。
2. **匯出與 Python 縱貫分析（搭配每週研究日誌）**：
   - 從 Google 試算表下載為 `final_feedback_raw.csv`（存入 `04_research_data/final_feedback/`，注意個人資料檔案請勿公開 push 至公開儲存庫）。
   - 欄位名稱皆為英文標準變數（可對照試算表中的 `欄位對照表` 分頁），可直接以 `pandas` 進行前後測配對檢定與知情同意篩選：

```python
import pandas as pd

df = pd.read_csv("04_research_data/final_feedback/final_feedback_raw.csv")

# 1. 進行對外學術研究分析前，務必僅篩選同意納入研究的樣本
sotl_df = df[df["research_consent"] == "agree"].copy()

# 2. 計算回顧式前後自我效能淨增益（Post - Pre）
for dim in ["topic", "agent", "rq", "search", "motiv"]:
    sotl_df[f"eff_{dim}_gain"] = sotl_df[f"eff_{dim}_post"] - sotl_df[f"eff_{dim}_pre"]

print(sotl_df[[c for c in sotl_df.columns if c.endswith("_gain")]].describe())
```

---

## 附錄：問卷架構與研究問題（RQ1–RQ3）對照摘要

| 問卷區塊 | 涵蓋題項數 | 對應研究問題 | 核心分析指標 |
| :--- | :---: | :--- | :--- |
| **Part 1：背景與知情同意** | 6 題 | 倫理與基本變項 | 學號配對、`research_consent`、先備 AI 經驗、每週投入時數、計畫書進度 |
| **Part 2：課程模組與鷹架** | 7 模組（雙向）+ 4 題 | **RQ1 教學設計與鷹架** | Ch 00–10 各階段幫助度 vs. 難度象限分析（找出高難度／高價值單元）、鷹架效度 |
| **Part 3：認知與自我效能** | 3 認知負荷 + 5 組前後自評 + 3 轉變 | **RQ2 認知轉變與歷程** | 與週日誌對齊之認知負荷指標、回顧式前後自評 Wilcoxon / Paired t-test 增益、角色轉變 |
| **Part 4：人機協作瓶頸** | 2 複選 + 1 幻覺頻率 | **RQ3 人機協作瓶頸** | 技術環境障礙 vs. 認知協作障礙次數分配、RAG 事實錨定下之幻覺發生率 |
| **Part 5：滿意度與開放題** | 2 量化 + 4 開放題 | 綜合評估＋質性編碼 | 課程滿意度、NPS、主題分析（Thematic Analysis）佐證質性脈絡 |
