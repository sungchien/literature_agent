# 期末回饋單部署與資料收件指南（GitHub Pages × Google Sheets · v3 匿名版）

本指南說明如何將課程期末回饋網頁上線至 GitHub Pages，並透過 Google Apps Script 將學生匿名填答結果即時寫入你事先建立的 Google 試算表。

## 檔案位置一覽

| 檔案 | 用途 |
| :--- | :--- |
| [docs/index.html](../../docs/index.html) | 單檔響應式匿名期末回饋網頁（涵蓋 Ch 00–10，可直接由 GitHub Pages 託管） |
| [Code.gs](Code.gs) | Google Apps Script 後端程式（v3 匿名版，共 59 欄，支援 `NA` 與 Top-3 排序欄位） |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | 本部署手冊與欄位編碼對照說明 |

---

## 步驟一：建立 Google 試算表並部署 Apps Script（約 3 分鐘）

1. 開啟 [Google 試算表](https://sheets.google.com/)，建立一份新試算表（例如命名為 `115-2_AI_Agent_期末回饋資料`）。
2. 點選上方選單：**擴充功能 → Apps Script**。
3. 刪除編輯器中預設的 `function myFunction() {}`，將本資料夾中的 [Code.gs](Code.gs) **完整複製貼上**，按下 `Ctrl + S` 儲存專案。
4. **初始化工作表（建議先執行一次）：**
   - 在上方工具列的函式下拉選單中選擇 `setupSheets`，點選 **執行**。
   - 若先前已測試過舊版（v1）表頭，請先刪除或清空試算表中的 `期末回饋原始資料` 分頁再執行 `setupSheets`。
   - 第一次執行會跳出 Google 權限授權視窗：點選 **審查權限 → 選擇你的 Google 帳號 → 左下角「進階」→「前往……（不安全）」→「允許」**（個人自建腳本尚未送商店審核屬正常現象）。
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
   {"status":"ok","version":"v3-anonymous","service":"AI Agent Course Final Feedback Collector","sheet":"期末回饋原始資料","column_count":59,"passcode_required":false}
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
     STORAGE_KEY: "literature_agent_final_feedback_v3"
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
git commit -m "Add end-of-semester course feedback webpage v2 (Ch 00-10)"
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

## 步驟四：試填驗證與後續 SoTL 資料分析範例

1. **上線前先自行試填 1 筆**：用電腦與手機各開一次網址試填一筆測試資料（例如在開放欄標註 `TEST`，並測試 2.1 與 2.2 勾選 `NA`），確認 Google 試算表 **`期末回饋原始資料`** 即時寫入且 `NA` 保持為文字 `NA`；測試完畢後刪除該測試列即可。
2. **匯出與 Python 統計分析（含 `NA` 遺漏值處理與 Top-3 Borda 加權計分）**：
   - 從 Google 試算表下載為 `final_feedback_raw.csv`（存入 `04_research_data/final_feedback/`）。

```python
import pandas as pd
from collections import Counter

# pandas 預設會將文字 "NA" 自動識別為 NaN，不計入平均數計算
df = pd.read_csv("04_research_data/final_feedback/final_feedback_raw.csv", na_values=["NA"])

# 1. 對外 SoTL 研究分析前，僅篩選同意納入研究者
sotl_df = df[df["research_consent"] == "agree"].copy()

# 2. 檢視 2.1 與 2.2 的有效均分與「尚未操作 / 無法判斷 (NA)」比例
rq1_cols = [c for c in sotl_df.columns if c.startswith(("mod_", "scaf_"))]
rq1_summary = pd.DataFrame({
    "valid_n": sotl_df[rq1_cols].notna().sum(),
    "na_count": sotl_df[rq1_cols].isna().sum(),
    "mean": sotl_df[rq1_cols].mean().round(2),
    "sd": sotl_df[rq1_cols].std().round(2),
})
print(rq1_summary)

# 3. 計算回顧式前後自我效能淨增益（Post - Pre）
for dim in ["topic", "agent", "rq", "search", "motiv"]:
    sotl_df[f"eff_{dim}_gain"] = sotl_df[f"eff_{dim}_post"] - sotl_df[f"eff_{dim}_pre"]
print(sotl_df[[c for c in sotl_df.columns if c.endswith("_gain")]].describe().round(2))

# 4. 計算「最有收穫 Top 3」Borda 加權排名（第1名=3分、第2名=2分、第3名=1分）
def borda_ranking(frame, prefix):
    scores = Counter()
    weights = {1: 3, 2: 2, 3: 1}
    for rank, w in weights.items():
        for item in frame[f"{prefix}_{rank}_item"].dropna():
            if str(item).strip():
                scores[item] += w
    return pd.Series(scores).sort_values(ascending=False)

print("\n最有收穫 Top 3 加權排行：\n", borda_ranking(sotl_df, "top_val"))
print("\n最卡關／最需改進 Top 3 加權排行：\n", borda_ranking(sotl_df, "top_chal"))
```

---

## 附錄：問卷架構與研究問題（RQ1–RQ3）對照摘要（v3 匿名版）

| 問卷區塊 | 涵蓋題項 | 對應研究問題 | 核心分析指標 |
| :--- | :--- | :--- | :--- |
| **Part 1：背景與知情同意** | 3 題（知情同意、先備 AI 經驗、課內＋課外總時數；全程匿名） | 倫理與基本變項 | `research_consent`、`prior_ai_exp`、`weekly_total_hours` |
| **Part 2：課程模組與鷹架** | 7 模組（雙向 1–5 + `NA`）+ 4 鷹架題（1–5 + `NA`） | **RQ1 教學設計與鷹架** | Ch 00–10 幫助度 vs. 難度象限分析、各題 `NA` 未操作／無法判斷比例 |
| **Part 3：認知與自我效能** | 3 認知負荷 + 5 組回顧式前後自評 + 3 轉變題 | **RQ2 認知轉變與歷程** | 認知負荷總評、回顧式前後 Wilcoxon / Paired t-test 增益、角色轉變 |
| **Part 4：人機協作瓶頸** | 2 複選題 + 1 幻覺頻率題 | **RQ3 人機協作瓶頸** | 技術環境障礙 vs. 認知協作障礙次數分配、本機 RAG 下幻覺發生率 |
| **Part 5：關鍵排序與反思** | 最有收穫 Top 3（必填）＋最卡關 Top 3（第 1 名必填、2–3 名選填）＋心態反思（選填） | **RQ1–RQ3 整合與質性編碼** | Borda 加權排行、按單元／工具歸類之質性理由編碼 |
