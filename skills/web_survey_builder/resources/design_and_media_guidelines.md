# 線上問卷題型設計、心理計量編碼與多媒體嵌入規範

本文件供 `web-survey-builder` Skill 在生成 `index.html` 與 `Code.gs` 時參照，確保學術嚴謹性、跨裝置體驗與 GitHub Pages 靜態託管穩定度。

---

## 一、常見學術問卷與量表題型對照

| 題型 | 前端元件設計 | 試算表資料型別 | 關鍵防呆與計量注意事項 |
| :--- | :--- | :--- | :--- |
| **單選題 / 下拉選單** | Radio 卡片或 `<select>` | `Text` 或 `Number` | 建議用簡短代碼（如 `agree`、`1_none`）或清楚標籤，於 `欄位對照表` 記錄完整中文。 |
| **複選題（含「其他」）** | Checkbox 卡片 + 選填文字欄 | `Text` | 以 ` \| ` 串接勾選項（避免使用逗號 `,`，以免匯出 CSV 或選項本身含逗號時解析錯誤）。 |
| **Likert 多點量表（4/5/6/7 點）** | 膠囊分段按鈕（`likert-pills`） | `Number`（或 `Number / NA`） | 桌面採單列對齊、手機自動換行；頁首或題組上方提供清楚錨點圖例。 |
| **NA（不清楚／不適用）** | 量表最右側虛線膠囊按鈕 | 文字 `"NA"` | **嚴禁存成 `0` 或 `6`**；`Code.gs` 設 `allowNa: true` 原樣保留 `"NA"`，避免污染均分。 |
| **反向題（Reverse-Coded）** | 與正向題完全相同外觀 | `Number`（原始分數） | **前端嚴禁顯示「(反向題)」字樣**；欄位代碼建議加 `_r`（如 `trust_03_r`），由 `Codebook` 註明反向計分公式（如 `6 - x` 或 `8 - x`）。 |
| **語意差異量表** | 左極詞 + 1~7 按鈕 + 右極詞 | `Number` | 左右兩端形容詞必須明顯對齊，手機版置於按鈕上方左右兩側。 |
| **矩陣題 / 雙向評估 / 前後自評** | 卡片式雙欄對照（`dual-scale-grid`） | 多欄 `Number` | 手機寬度下由雙欄自動折疊為單欄，避免水平捲動困難。 |
| **Top-K 排序題（含理由）** | 第 1～K 名下拉選單 + 簡述框 | `top_1_item`, `top_1_reason`… | 前端自動禁用已選項目（防重複選取，但允許「其他」多次自填）；可彈性設定前 M 名必填、其餘選填（選了項目則理由必填）。 |
| **條件跳題（Skip Logic）** | 隱藏/顯示區塊並動態切換 `data-required` | 對應原欄位（未觸發留空） | 跳過之題目隱藏時**必須清除其填答值並暫時移除必填驗證**，避免被隱藏題卡住無法送出。 |
| **注意力檢核題（IMC）** | 與一般量表題外觀完全一致 | `Number` | 例如「為確保填答品質，本題請點選『非常同意 (5)』」，於 `Codebook` 標註正確值供分析剔除無效樣本。 |
| **實驗隨機分派（A/B Group）** | 頁面載入時隨機決定組別並鎖存於 `localStorage` | `condition_group` (`Text`) | 必須將分組結果存入草稿，防止受試者重新整理頁面後切換到另一組刺激物。 |
| **填答耗時追蹤（選配）** | 記錄頁面載入時間至送出秒數 | `duration_seconds` (`Number`) | 可協助研究者辨識極短時間亂填之無效問卷。 |

---

## 二、研究倫理與知情同意書分流（IRB / Ethics）

1. **匿名 vs. 具名原則：**
   - 若無縱貫追蹤或發放禮券需求，**預設採全程匿名**（不收姓名、學號、Email）。
   - 若需抽獎或發放受試者費，**強烈建議**在送出成功畫面另附一個獨立的聯絡表單連結，將「研究作答資料」與「個人聯絡資料」實體分離，保障受試者隱私。
2. **知情同意分流：**
   - 若受試者點選「不同意參與本研究」，立即隱藏後續問卷內容並呈現友善致謝訊息，**不向後端送出任何資料**。

---

## 三、圖片與圖表嵌入規範（GitHub Pages 專規）

學生常需在題幹加入統計圖表、情境漫畫、介面截圖、設計稿比較或「圖片型選項（四選一圖片）」。

### 1. 檔案存放與路徑鐵律
- **目錄結構：** 統一放於與 `index.html` 同層之 `media/` 資料夾（例：`docs/media/fig_01_chart.png`）。
- **相對路徑鐵律：** HTML 中**一律使用 `./media/檔名`**，**嚴禁**使用 `/media/檔名`（GitHub Pages 專案網站網址為 `https://<user>.github.io/<repo>/`，斜線開頭會指向網域根目錄而 404 破圖！）。
- **檔名規範：** 強烈建議純英文、數字與底線（如 `stim_a_chart.webp`），避免中文或空格造成跨系統編碼問題。
- **檔案大小建議：** 單張圖片建議壓縮至 **`< 1 MB`**（上限警戒值 `2 MB`），格式優先使用 WebP / JPG（照片）或 PNG / SVG（線條圖表）。

### 2. 題幹圖表與點擊放大燈箱（Lightbox）
針對資訊密度高的圖表（統計圖、對話截圖、設計原型），手機螢幕較小，**必須提供點擊放大檢視功能**：

```html
<figure class="media-figure">
  <img
    src="./media/fig_01_chart.png"
    alt="圖一：AI 輔助前後之平均分數比較圖"
    loading="lazy"
    class="zoomable-img"
    onclick="openLightbox(this)"
  />
  <figcaption>圖一：實驗情境圖表（點擊圖片可放大檢視）</figcaption>
</figure>
```

### 3. 圖片型選項卡片（Image Choice Cards）
當受試者需從多張圖片中選擇其一時，採用響應式 2 欄網格卡片，將圖片與 Radio/Checkbox 整合在同一點擊區內，並清楚標示選項代碼（如 `option_a`）：

```html
<div class="image-choice-grid">
  <label class="image-choice-card">
    <input type="radio" name="q_preferred_ui" value="design_a" required />
    <img src="./media/ui_design_a.png" alt="設計方案 A" loading="lazy" />
    <span class="image-choice-caption">方案 A：卡片式摘要介面</span>
  </label>
  <label class="image-choice-card">
    <input type="radio" name="q_preferred_ui" value="design_b" required />
    <img src="./media/ui_design_b.png" alt="設計方案 B" loading="lazy" />
    <span class="image-choice-caption">方案 B：條列式對照介面</span>
  </label>
</div>
```

---

## 四、影片嵌入規範（避開 GitHub 檔案大小地雷）

GitHub 單檔硬上限為 100 MB，且超過 20 MB 的二進位檔會讓 `git push` 極慢、受試者手機載入卡頓。因此影片分為兩條標準路徑：

### 路徑 A（最推薦，> 15 MB 或一般教學／實驗影片）：YouTube 不公開影片嵌入
- 請學生將影片上傳至 YouTube，隱私設為 **「不公開（Unlisted）」**（知道連結才能看，不會被公開搜尋）。
- 前端使用 **`youtube-nocookie.com`** 與 16:9 響應式容器（避免追蹤 cookie 且完美適配手機）：

```html
<div class="video-wrapper">
  <iframe
    src="https://www.youtube-nocookie.com/embed/YOUR_VIDEO_ID?rel=0&modestbranding=1"
    title="實驗刺激影片"
    loading="lazy"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
    allowfullscreen
  ></iframe>
</div>
```

### 路徑 B（短片 <= 15 MB 或內網純自託管需求）：本機 MP4 / WebM 置於 `media/`
- 建議編碼為 H.264 MP4（相容 iOS Safari 與 Android Chrome），並加上 `playsinline` 避免 iPhone 自動強制全螢幕打斷問卷填答：

```html
<figure class="media-figure">
  <video
    id="stim_video_1"
    controls
    playsinline
    preload="metadata"
    poster="./media/video_01_poster.jpg"
    style="width:100%; border-radius:10px; background:#000;"
  >
    <source src="./media/stim_video_01.mp4" type="video/mp4" />
    您的瀏覽器不支援內嵌影片播放。
  </video>
  <figcaption>影片一：請完整觀看後再回答下方題目</figcaption>
</figure>
```

### 進階實驗控制（選配）
- 若學生希望確認受試者有觀看影片再作答，可：
  1. 針對 `<video>` 監聽 `timeupdate` / `ended` 事件，將實際累計播放秒數寫入隱藏欄位 `video_01_watched_sec`（不建議硬性鎖死無法送出，以免瀏覽器異常卡住受試者；可改為溫和提示＋紀錄秒數供後續資料清理）。
  2. 針對 YouTube `<iframe>`，可搭配「請先觀看影片再勾選確認」或以頁面停留秒數搭配影片內容理解檢核題（Manipulation Check）把關。

---

## 五、前後端通訊與安全鐵律

1. **CORS-Safe POST：** 前端 `fetch(CONFIG.GAS_WEB_APP_URL, ...)` 一律使用：
   - `method: "POST"`
   - `mode: "cors"`
   - `redirect: "follow"`
   - `headers: { "Content-Type": "text/plain;charset=utf-8" }`
   - `body: JSON.stringify(payload)`
   > 原因：Google Apps Script 不支援自訂 `OPTIONS` CORS preflight；使用 `text/plain` 屬 CORS Simple Request，可直接繞開 preflight 並正確讀取 JSON 回應。
2. **併發安全：** `Code.gs` 必須使用 `LockService.getScriptLock()`（`waitLock(15000)`），確保多人同時提交不互覆寫列。
3. **公式注入防護：** 任何文字欄位開頭若為 `=`、`+`、`-`、`@`，寫入 Google 試算表前必須加上單引號 `'`。
4. **預覽測試模式：** 若 `CONFIG.GAS_WEB_APP_URL` 仍為佔位字串（尚未填入正式部署網址），網頁上方自動顯示黃色預覽提示條，且送出時模擬成功並提供 JSON / Markdown 備份下載，方便學生本機測試所有互動邏輯與多媒體顯示。
