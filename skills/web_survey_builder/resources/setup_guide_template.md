# {{SURVEY_TITLE}} — 線上問卷部署與資料分析手冊（SETUP_GUIDE.md）

本手冊說明如何將本問卷網頁部署到 **GitHub Pages**，並透過 **Google Apps Script** 將受試者作答結果免費、即時寫入你自己的 **Google 試算表**。

## 產出檔案一覽

| 檔案 / 目錄 | 說明 |
| :--- | :--- |
| `{{HTML_PATH}}` | 響應式單檔線上問卷網頁（支援手機與電腦填答、草稿自動暫存） |
| `{{MEDIA_DIR}}` | （若有本機素材）問卷圖片、圖表與短片資料夾，網頁皆以 `./media/` 相對路徑引用 |
| `{{GAS_PATH}}` | Google Apps Script 後端接收器（貼入 Google 試算表使用，共 `{{COLUMN_COUNT}}` 欄） |
| `{{GUIDE_PATH}}` | 本部署指南與資料分析起始腳本 |

---

## 步驟一：建立 Google 試算表並部署 Apps Script（約 3 分鐘）

1. 前往 [Google 試算表](https://sheets.google.com/) 建立一份新試算表（例如命名為 `{{SURVEY_CODE}}_原始資料`）。
2. 點選上方選單：**擴充功能 → Apps Script**。
3. 刪除編輯器預設程式碼，將 `Code.gs` **完整複製貼上**，按 `Ctrl + S` 儲存。
4. **建立表頭與欄位對照表：**
   - 上方函式選單選擇 **`setupSheets`**，點選 **執行**。
   - 首次執行會出現 Google 權限確認：點選 **審查權限 → 選擇你的帳號 → 左下角「進階」→「前往……（不安全）」→「允許」**（因屬個人自建腳本未上架商店，此為正常提示）。
   - 回到 Google 試算表即可看到自動建立好的 **`問卷原始資料`** 與 **`欄位對照表`** 兩個分頁。
5. **部署為網頁應用程式（Web App）：**
   - 點選右上角 **部署 → 新增部署作業** → 類型選 **網頁應用程式**。
   - **執行身分**：`我`（你的 Google 帳號）
   - **誰可以存取**：`所有人`（讓受試者無需登入 Google 即可送出問卷）
   - 點選 **部署**，複製產生的 **網頁應用程式網址**（結尾為 `/exec`）。
6. **健康檢查：** 直接用瀏覽器打開剛複製的 `/exec` 網址，看到 `{"status":"ok", ...}` 即代表後端就緒！

> **日後修改 `Code.gs` 注意事項：** 修改程式碼後，請到「部署 → 管理部署作業 → 編輯（鉛筆圖示）→ 版本選『**建立新版本**』→ 部署」才會生效；若曾更動欄位數量，請先清空空白或測試中的 `問卷原始資料` 分頁再重新執行一次 `setupSheets`。

---

## 步驟二：將 Apps Script 網址填入 `index.html`

1. 開啟 `{{HTML_PATH}}`，搜尋 `GAS_WEB_APP_URL`。
2. 將佔位字串替換為步驟一複製的 `/exec` 網址：
   ```javascript
   const CONFIG = {
     GAS_WEB_APP_URL: "https://script.google.com/macros/s/你的部署ID/exec",
     REQUIRE_PASSCODE: false
   };
   ```
3. （選配）若需防外部人員誤填，可在 `Code.gs` 設定 `EXPECTED_PASSCODE`（重發新版本）並將 `REQUIRE_PASSCODE` 設為 `true`。

---

## 步驟三：檢查圖片／影片素材並 Push 上 GitHub Pages

1. **多媒體檢查（若有圖片或影片）：**
   - 確認所有本機圖片與短片已放在 `{{MEDIA_DIR}}`，且檔名與網頁中的 `./media/...` 大小寫完全一致（**GitHub Pages 伺服器區分大小寫**！例如 `Fig1.PNG` 與 `fig1.png` 會視為不同檔案）。
   - 超過 `15 MB` 的影片建議上傳至 YouTube 設為「不公開（Unlisted）」後以嵌入式連結播放，避免 Git 推送緩慢或失敗。
2. **推送至 GitHub：**
   ```bash
   git add {{HTML_PATH}} {{MEDIA_DIR}}
   git commit -m "Deploy online survey webpage"
   git push origin main
   ```
3. **開啟 GitHub Pages：**
   - 進入你的 GitHub 儲存庫網頁 → **Settings → Pages**。
   - **Source** 選擇 **Deploy from a branch** → Branch 選 `main`，資料夾選 **`/docs`**（若將 `index.html` 放於根目錄則選 `/ (root)`）→ 點擊 **Save**。
   - 等待約 1–2 分鐘，頁面會顯示正式問卷網址（`https://<你的帳號>.github.io/<儲存庫名稱>/`）。

---

## 步驟四：正式收件前試填與資料分析範本

1. **雙裝置試填測試：** 正式發放前，請務必用**電腦與手機**各開啟網址檢查圖表放大、影片播放與送出功能，確認 Google 試算表有收到測試列後再將測試列刪除。
2. **Python (`pandas`) 匯入與資料清理起始範例：**
   - 從 Google 試算表選擇「檔案 → 下載 → 逗號分隔值 (.csv)」，存為 `survey_raw.csv`：

```python
import pandas as pd

# 自動將 "NA" 視為遺漏值 NaN，不計入平均數
df = pd.read_csv("survey_raw.csv", na_values=["NA"])

# 1. 篩選同意參與研究，並可依填答耗時剔除極速亂填（例如低於 60 秒）
valid_df = df[df["research_consent"] == "agree"].copy()
if "duration_seconds" in valid_df.columns:
    print("填答耗時分布（秒）：\n", valid_df["duration_seconds"].describe())

# 2. 反向題轉換範例（以 5 點量表為例：reversed = 6 - original；7 點量表則為 8 - original）
# {{INSERT_REVERSE_SCORING_AND_SUBSCALE_CODE_HERE}}

print("有效樣本數：", len(valid_df))
```

---

## 附錄：問卷構面與欄位摘要

{{INSERT_CODEBOOK_SUMMARY_TABLE_HERE}}
