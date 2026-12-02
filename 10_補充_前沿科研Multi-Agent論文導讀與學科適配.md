---
puppeteer:
  displayHeaderFooter: true
  headerTemplate: '<div style="font-size: 14px; margin: 0 auto;">第十章補充講義：前沿科研 Multi-Agent 論文導讀與學科適配</div>'
  footerTemplate: '<div style="font-size: 14px; margin: 0 auto;">第 <span class="pageNumber"></span> 頁 / 共 <span class="totalPages"></span> 頁</div>'
  margin:
    top: "1.5cm"
    bottom: "1.5cm"
    left: "1.5cm"
    right: "1.5cm"
---
<style>
  /* 全域字型與防溢出排版規範 */
  html, body, .mume, .markdown-preview {
    font-size: 21px !important;
    line-height: 1.65 !important;
    word-wrap: break-word !important;
    overflow-wrap: break-word !important;
  }
  /* 標題分頁控制 */
  h2 {
    page-break-before: always;
  }
  /* 圖片自適應頁面寬度 */
  img {
    max-width: 100% !important;
    height: auto !important;
    display: block;
    margin: 1.2em auto;
  }
  /* 表格寬度與防破版控制 */
  table {
    width: 100% !important;
    max-width: 100% !important;
    table-layout: auto !important;
    font-size: 0.72em !important;
    line-height: 1.45 !important;
    word-break: break-word !important;
    overflow-wrap: break-word !important;
    border-collapse: collapse !important;
    margin: 1.2em 0 !important;
  }
  th, td {
    padding: 6px 8px !important;
    word-break: break-word !important;
    overflow-wrap: break-word !important;
    vertical-align: top !important;
  }
  /* 程式區塊與行內代碼自動換行 */
  pre {
    white-space: pre-wrap !important;
    word-break: break-word !important;
    overflow-wrap: break-word !important;
    font-size: 0.80em !important;
    line-height: 1.45 !important;
    background-color: #f6f8fa !important;
    padding: 12px 14px !important;
    border-radius: 6px !important;
  }
  code {
    white-space: pre-wrap !important;
    word-break: break-word !important;
    overflow-wrap: break-word !important;
    font-size: 0.84em !important;
  }
  blockquote {
    word-break: break-word !important;
    overflow-wrap: break-word !important;
  }
</style>
---

# 第十章補充講義：前沿科研 Multi-Agent 論文導讀與學科適配

## 導讀說明與閱讀定位

本份補充講義為 [10_Multi-Agent多代理協作與學術團隊設計.md](10_Multi-Agent多代理協作與學術團隊設計.md) 第二節的**課前預習與深度文獻導讀手冊**。為了讓同學在三小時的實體課堂中能將寶貴時間聚焦於「設計個人研究團隊藍圖」與「Antigravity 2.0 隔離雙代理實戰」，我們將五套國際頂尖科研多代理系統與綜合評述論文的細部解剖獨立成篇。

在本課程工作區 `01_papers/raw_pdf/` 中，已經收錄了近年最具代表性的多篇科學研究多代理論文（如 *SciAgents*、*The AI Scientist*、*Agent Laboratory*、*AI Co-Scientist* 與 *PaperOrchestra*）。深入解剖這些系統的角色設計與協作邏輯，**並釐清它們各自的適用學科領域、研究性質與涵蓋研究階段**，能為我們設計個人學術團隊提供極為豐富的方法學養分，同時也能看清計算機工程系統與人文社科、跨領域研究生研究現場之間的關鍵界線。（註：以下各節凡標註「原文提及」與頁碼／章節者，皆直接引述自本機收錄之原始論文；凡涉及跨學科遷移或人文社科對照之延伸評估，則明確加註「**由Antigravity自行推斷**」。）

---

## 一、本體知識圖譜推理團隊：SciAgents（Ghafarollahi & Buehler, 2024）

在計算材料科學領域，麻省理工學院的研究團隊提出了 **SciAgents（Ghafarollahi & Buehler, 2024）**，旨在利用大型語言模型與大規模本體知識圖譜（Ontological Knowledge Graphs），自動化發掘跨領域的科學假說。與單純依賴單一模型自由聯想的做法不同，SciAgents 在設計上刻意組建了一個功能互補的群聊研究團隊：

- **Human（人類提問者）：** 提出初始研究目標或關鍵詞，並可在解決問題的各階段介入引導。
- **Planner（規劃代理）：** 負責拆解並擬定解決任務的詳細步驟藍圖。
- **Assistant（工具輔助代理）：** 專責執行外部函數調用，包含從關鍵字生成知識圖譜路徑，以及呼叫評分工具評估假說的新穎度與可行性。
- **Ontologist（本體論專家代理）：** 專注於界定知識圖譜中各科學概念的定義與結構化關聯，確保後續推理立足於嚴謹的概念底座。
- **Scientist 1 與 Scientist 2（雙科學家代理）：** 由 `Scientist 1` 依據本體論專家提供的概念關聯起草包含七個結構化項目的假說初稿（涵蓋假說、結果、機制、設計原則等），再由 `Scientist 2` 從不同面向進行深度擴展。
- **Critic（批判審稿代理）：** 對研究構想進行摘要、嚴格的科學批判審查、提出改進建議，並指認最有潛力的科學問題。

- **適用範疇與研究定位剖析：**
  - **適用學科領域：** 原文明確定位於**自然科學與工程**交叉之**生物啟發材料設計與力學（bio-inspired materials and mechanics / materials discovery）**（pp. 1–2, 4, 16），並於案例中涵蓋**分子模擬（molecular modeling）**與**生物醫學應用（biomedical applications）**（pp. 17, 20），同時指出該架構具備推廣至其他學科探索的潛力（across various fields of study, p. 18；Zheng et al., 2025 亦將其歸為通用型 General）。**由Antigravity自行推斷：** 若將底層本體知識圖譜替換為**社會科學或教育學**的概念網絡，此機制亦可支援理論概念的跨派別連結與命題發想，但目前尚未見諸實證。
  - **研究性質：** 原文屬於**多代理架構建構與計算案例研究（framework development & case studies）**（pp. 1, 16），核心為**知識圖譜驅動的計算假說生成與概念推理**；其並未親自執行實體材料實驗（作者於 p. 18 展望未來可增設實驗或模擬代理）。**由Antigravity自行推斷：** 對照一般研究分類，其性質偏向**理論構念挖掘與探索性假說建構**，不含問卷調查、田野觀察或質性內容分析程序。
  - **涵蓋研究階段：** 原文聚焦於**知識圖譜檢索、科學概念關聯探索、研究假說生成與提案擴展（hypothesis generation & proposal expansion）、批判審查與新穎度／可行性評估**（pp. 1, 15, Figure 9），尚未涵蓋資料蒐集或實驗驗證階段。

SciAgents 帶給本課程最大的啟發在於 **`Ontologist` 與 `Critic` 的分離設計**：先將知識關係結構化（這正呼應了我們第七週的 BERTopic 語意網路與第八週的概念矩陣），再讓生成代理與批判代理接力演進，大幅降低了自由發散帶來的幻覺率。

---

## 二、全自動端到端 vs. 實驗室人機共駕：The AI Scientist 與 Agent Laboratory

當多代理系統的野心從「提出假說」擴張到「完成整篇論文」時，近年學術界出現了兩種截然不同的設計哲學——**「全自動無人值守路線」**與**「人機共駕實驗室路線」**。

以 **The AI Scientist（Lu et al., 2024, 2026）** 及其續作 **The AI Scientist-v2（Yamada et al., 2025）** 為代表的全自動路線，致力於實現從研究構想生成、撰寫程式、執行實驗、視覺化繪圖到撰寫完整學術論文與模擬同儕審查的「端到端自動化（End-to-End Automation）」。在第二代架構中，作者群更進一步擺脫人類預寫的程式碼範本，導入由專屬 **實驗管理代理（Experiment Manager Agent）** 協調的漸進式代理樹狀搜尋（Agentic Tree Search），並結合多模態視覺語言模型增強的 AI 審稿人來把關圖表與排版品質。

- **The AI Scientist（v1 / v2）適用範疇與研究定位剖析：**
  - **適用學科領域：** 兩代原文的實證測試皆明確集中於**工程／資訊科學中的機器學習（Machine Learning）研究**——v1 驗證於擴散模型、Transformer 語言模型與學習動態（grokking）三個子領域（Lu et al., pp. 1, 14–16）；v2 亦標榜跨多元**機器學習領域（diverse machine learning domains）**的泛化能力並投稿至 ICLR 工作坊（Yamada et al., pp. 1, 13）。在未來展望中，Lu et al.（p. 21）提出若整合雲端機器人與實體實驗室自動化，可望擴展至**生物學、化學與材料科學**；Yamada et al.（p. 15）亦提及未來助益疾病治療或自然物理規律探索的願景。**由Antigravity自行推斷：** 因該系統重度依賴「撰寫 Python 腳本訓練模型並以自動化數值指標篩選樹狀搜尋節點」，現階段極難直接套用於需真人受試者、問卷調查、田野訪談或質性詮釋的**社會科學、教育學、人文學科或臨床醫學實驗**。
  - **研究性質：** 原文屬於**自動化計算實驗研究（computational experimentation）與模擬審稿評測**（Lu et al., pp. 1, 3），v2 更將生成的完整文稿提交至 ICLR 工作坊進行**受控真實同儕審查測試（controlled peer-review evaluation）**（Yamada et al., pp. 1–2, 13）。
  - **涵蓋研究階段：** 原文涵蓋**端到端研究生命週期（end-to-end）**，依序囊括**研究構想發想、文獻新穎度檢索（Semantic Scholar）、實驗設計與程式碼執行、數據分析與圖表視覺化、完整 LaTeX 論文撰寫，以及自動化同儕審查**（Lu et al., pp. 1, 3；Yamada et al., pp. 1, 3）。

相較之下， **Agent Laboratory（Schmidgall et al., 2025）** 則將真實大學研究實驗室的社會分工搬進多代理架構中，並明確為人類留出協作介面。該系統將研究流程拆分為文獻回顧、實驗執行與報告撰寫三大階段，並配置了模擬學術職級的專責代理：

- **PhD Agent 與 Postdoc Agent：** 透過對話協作執行文獻回顧、擬定詳細實驗計畫、進行資料準備與解讀實驗結果。
- **ML Engineer 與 SW Engineer Agent：** 負責編寫、測試、編譯並提交無誤的實驗程式碼（搭配 `mle-solver` 工具）。
- **Professor Agent：** 在報告撰寫階段與 `PhD` 代理共同將研究發現綜整為結構化論文報告（搭配 `paper-solver` 工具）。
- **三位 Reviewer Agents：** 模擬頂級會議（如 NeurIPS）的同儕審查標準，對報告的原創性、品質與清晰度進行評估，決定接受或退回修改。

- **Agent Laboratory 適用範疇與研究定位剖析：**
  - **適用學科領域：** 原文明確界定其設計目標為加速**工程／資訊科學中的機器學習研究（machine learning research）**（pp. 1–3, 21），並透過 Kaggle 機器學習基準測試集（MLE-Bench）進行評測（pp. 18–19）；在倫理風險討論中亦提及若誤用於**網路安全（cybersecurity）**或**環境研究（environmental studies）**可能衍生的偏誤與安全疑慮（p. 21）。**由Antigravity自行推斷：** 雖然其「人機共駕」的實驗室分工概念深具跨學科通用性，但因實驗模組（`mle-solver`）綁定機器學習程式實作，若要應用於**社會科學調查、教育實踐或質性內容分析**，必須將實驗求解器替換為統計推論或質性編碼流程。
  - **研究性質：** 原文結合**系統研發、計算基準實驗（MLE-Bench）**，以及**以人為本的使用者實證與問卷調查（human-centered user study & survey）**，同時比較人類共駕與全自主模式在自評與外部專家審查上的差異（pp. 1, 15–16, 18–19）。
  - **涵蓋研究階段：** 原文明確劃分為三大階段——**(1) 文獻回顧（Literature Review）**、**(2) 實驗規劃與執行（Experimentation，含資料準備與程式實作）**、**(3) 報告撰寫（Report Writing，含模擬 NeurIPS 審查回饋）**；且明確設定研究起點必須由**人類提供初始研究構想（human-provided research idea）**（pp. 1–2, 18）。

特別值得研究生注意的是，Agent Laboratory 在實驗中對比了「完全自主模式」與「人類回饋共駕模式（Co-pilot Mode）」。實證結果顯示，當人類研究者在各階段節點適時提供回饋與方向指引時，整體研究產出的品質顯著高於完全放任 AI 自主運作的結果。

---

## 三、錦標賽演化與專業論文編排：AI Co-Scientist 與 PaperOrchestra

除了模擬傳統實驗室職稱外，近期研究更進一步把「計算資源擴展」與「專業寫作解耦」推向新高度：

- **AI Co-Scientist（Gottweis et al., 2026）：** 採用**非同步任務執行與假說演化錦標賽（Tournament Evolution）**架構。由一位 **Supervisor（督導代理）** 解析研究者的自然語言目標並動態調度資源，旗下配置六位高度專門化的代理： **Generation**（生成初始假說）、**Reflection**（結合外部檢索工具自我反思以防範不切實際的幻覺）、**Ranking**（以科學辯論提示進行成對比較並計算 Elo 評分）、**Evolution**（演化改良高分假說）、**Proximity**（評估假說關聯性與去重）以及 **Meta-review**（彙整跨輪次的審查模式與高層次洞察）。這種架構把多代理的功用從「流水線代工」提升為「在測試階段不斷透過競爭與反思提升研究假說品質的思考引擎」。
  - **適用學科領域：** 原文聲明該系統設計為**跨科學領域通用（general purpose and applicable across scientific disciplines）**（pp. 2–3），而文中實證驗證則集中於**醫學與生命科學（biomedicine）**三大應用：**腫瘤學藥物再利用（急性骨髓性白血病）、肝纖維化新治療靶點發現，以及微生物學抗藥性基因轉移機制解釋**（pp. 2–3, 6, 24）；未來發展亦鎖定**生物資訊學與資料科學**（p. 25）。**由Antigravity自行推斷：** 由於該系統不依賴特定程式執行沙盒，而是透過自然語言科學辯論與檢索驗證演化假說，因此極具潛力遷移至**社會科學、教育學或政策研究**，用於競爭性理論假說推演與研究設計優化。
  - **研究性質：** 原文屬於**多代理思考引擎建構與假說驅動型探索研究**，並結合**領域專家盲測評比與真實體外濕實驗驗證（in vitro laboratory validation）**（pp. 2, 9–10, 15, 24）。
  - **涵蓋研究階段：** 原文專注於**研究前期至假說定錨階段**——涵蓋**文獻檢索與綜合、原創研究假說與實驗方案生成、代理間辯論審查與錦標賽排序演化**，並由人類專家接續執行**篩選與體外實驗驗證**（pp. 2–3, 15, 24）；並不包含端到端撰寫完整論文，而與實體實驗室自動化平台的整合則列為長期展望（p. 25）。

- **PaperOrchestra（Song et al., 2026）：** 針對現有端到端科學代理普遍「文獻探討品質薄弱、過度綁定特定實驗框架」的痛點，PaperOrchestra 設計為獨立解耦的多代理論文撰寫框架，專門將非結構化的研究筆記、圖表與程式碼轉化為投稿級文稿。其五步驟管線包含： **Outline Agent**（規劃視覺化藍圖、宏觀與微觀文獻檢索策略及段落寫作計畫）、平行運作的 **Literature Review Agent** 與圖表繪製模組、全文撰寫階段，以及調用模擬審查機制（AgentReview）進行反覆優化的 **Content Refinement Agent**。人工評測與自動化基準（PaperWritingBench）結果均顯示，拆解出專責的檢索、大綱與修訂代理後，其在文獻探討品質上顯著超越了單一代理基線與全自動科研系統。
  - **適用學科領域：** 原文明確針對**工程／資訊科學中的人工智慧研究論文寫作（AI research paper writing）**，其評測基準 PaperWritingBench 取樣自頂級 AI 會議 **ICLR** 與 **CVPR** 之 200 篇論文（pp. 1, 3–4）。**由Antigravity自行推斷：** 正因為其與實驗管線完全解耦，只要將輸入的構想摘要與實驗日誌替換為**社會科學統計分析報表、問卷調查結果或質性內容分析編碼矩陣**，並更換文獻庫與引用格式（例如 APA 第七版），其寫作管線設計對**人文社會科學、教育學與醫學研究之撰稿階段**均具高度遷移價值。
  - **研究性質：** 原文屬於**獨立自動化寫作框架研發與基準評測（benchmark evaluation）**，透過逆向萃取既有論文建構測試集，結合**自動化成對比較（automated SxS）、模擬審查（AgentReview）與人工並排評估（side-by-side human evaluations）**檢驗成稿品質（pp. 1, 4, 10–11），本身不執行任何科學實驗。
  - **涵蓋研究階段：** 原文刻意剝離構想發想與實驗執行，完全聚焦於**研究後期的「論文組織、文獻綜述與撰寫精修階段」**——具體包含**大綱與視覺化規劃、圖表繪製、目標導向文獻檢索與引用真實性查核（Semantic Scholar API）、核心章節撰稿與模擬審稿回饋精修**（pp. 1, 4–5）。

---

## 四、跨系統典範對照與跨學科適配反思（Zheng et al., 2025）

在綜合評述論文 *From Automation to Autonomy*（**Zheng et al., 2025**）中，研究者系統性地梳理了科學代理人從「單點工具自動化（Level 1: LLM as Tool）」經「分析型代理（Level 2: LLM as Analyst）」走向「高階研究自主化（Level 3: LLM as Scientist）」的演進光譜。從研究定位來看，**Zheng et al.（2025）本身即是一篇系統性文獻回顧與分類學綜合評述（Survey & Taxonomy，pp. 1–2）**：其盤點的**學科領域**涵蓋**人工智慧／機器學習、資料科學、統計學**，以及**自然科學與醫學（化學、生物、生物醫學、物理、天文學）**與**通用型系統（General）**（pp. 3, 7, 17–18, Tables A1–A3），僅於討論因果圖基準 Auto-Bench 時短暫提及**社會科學（social science）**（p. 7）；其歸納的**研究階段**則完整橫跨科學方法六大環節——「文獻回顧與資訊蒐集、構想生成與假說建構、實驗規劃與執行、數據分析與組織、結論與假說驗證、策略迭代與精修」（pp. 3, 17–18）。**由Antigravity自行推斷：** 該綜述的分類表（Tables A1–A3）恰恰揭示了一個重要現況——當前科研 Multi-Agent 系統高度集中於「可程式化執行」或「具明確自然科學實驗指標」的領域，而針對**質性研究、問卷調查、教育行動研究或歷史文本內容分析等社會與人文科學方法**的專屬代理仍十分稀缺。

為了協助同學從上述五套前沿系統與這篇綜合評述中提煉出適合自己碩士論文研究的設計智慧，下表先比較各系統的核心角色配置、協作拓撲與人類介入定位，再進一步橫向對照它們的適用學科領域、研究性質與涵蓋研究階段：

| 系統名稱與文獻來源 | 核心代理角色配置 | 主要協作拓撲機制 | 人類研究者的定位 |
| :--- | :--- | :--- | :--- |
| **SciAgents**<br>(Ghafarollahi & Buehler, 2024) | Planner, Assistant, Ontologist, Scientist 1/2, Critic | 群聊協調＋知識圖譜本體推理＋批判審查 | 初始任務發起者與階段性人工干預者 |
| **The AI Scientist-v2**<br>(Yamada et al., 2025) | 構想生成、Experiment Manager、論文撰寫、VLM 審稿人 | 樹狀搜尋管理＋端到端自動化迴圈 | 僅設定高層次方向（追求無人值守產出） |
| **Agent Laboratory**<br>(Schmidgall et al., 2025) | PhD, Postdoc, ML/SW Engineer, Professor, 3 Reviewers | 階段流水線＋角色對話＋模擬會議審查 | 支援自主模式或「階段性人類回饋共駕」 |
| **AI Co-Scientist**<br>(Gottweis et al., 2026) | Supervisor + Generation, Reflection, Ranking, Evolution, Proximity, Meta-review | 非同步排程＋科學辯論＋Elo 錦標賽演化 | 設定研究目標、提供專業引導與濕實驗驗證 |
| **PaperOrchestra**<br>(Song et al., 2026) | Outline, Literature Review, Plot/Draft, Content Refinement | 大綱驅動＋部分平行處理＋審稿反饋精修 | 提供前置研究材料與設計理念的作者 |

**前沿科研 Multi-Agent 系統與綜述文獻之適用學科、研究性質與研究階段對照：**

| 文獻／系統 | 適用學科領域 | 研究性質 | 涵蓋研究階段 |
| :--- | :--- | :--- | :--- |
| **SciAgents**<br>(Ghafarollahi & Buehler, 2024) | **原文提及：** 自然科學／材料工程（生物啟發材料、分子模擬、生醫應用；pp. 1, 16–20）；可拓展至一般科學領域（p. 18）。<br>**由Antigravity自行推斷：** 替換圖譜後可輔助社科／教育理論概念連結。 | **原文提及：** 系統架構建構與計算案例研究（圖譜推理與假說生成；pp. 1, 16），不含實體實驗。 | **原文提及：** 文獻／圖譜檢索 $\rightarrow$ 假說生成與擴展 $\rightarrow$ 批判審查與可行性評分（pp. 1, 15）。 |
| **The AI Scientist (v1/v2)**<br>(Lu et al., 2024, 2026; Yamada et al., 2025) | **原文提及：** 工程／資訊科學（機器學習子領域；Lu et al., p. 1；Yamada et al., p. 1）；未來展望提及生醫、化學、材料與物理（Lu et al., p. 21；Yamada et al., p. 15）。<br>**由Antigravity自行推斷：** 難直接套用於需真人調查或質性詮釋之人文社科研究。 | **原文提及：** 端到端自動化計算實驗研究；v2 並含 ICLR 工作坊真實同儕審查測試（Yamada et al., pp. 1–2）。 | **原文提及：** 端到端全流程（構想 $\rightarrow$ 檢索 $\rightarrow$ 寫碼實驗 $\rightarrow$ 繪圖 $\rightarrow$ 撰稿 $\rightarrow$ 模擬審稿）。 |
| **Agent Laboratory**<br>(Schmidgall et al., 2025) | **原文提及：** 工程／資訊科學（機器學習研究，MLE-Bench 驗證；pp. 1–3, 18–19）；倫理討論提及網安與環境研究風險（p. 21）。<br>**由Antigravity自行推斷：** 替換求解器後其共駕結構可借鏡於社科／教育研究。 | **原文提及：** 系統研發與計算基準實驗，結合人類共駕使用者實證與問卷調查（pp. 1, 15–16）。 | **原文提及：** 人類定題後執行三階段——文獻回顧 $\rightarrow$ 實驗執行 $\rightarrow$ 報告撰寫與模擬審查（pp. 1, 18）。 |
| **AI Co-Scientist**<br>(Gottweis et al., 2026) | **原文提及：** 跨科學領域通用（pp. 2–3），實證驗證聚焦醫學與生命科學（腫瘤藥物再利用、肝纖維化靶點、微生物抗藥性；pp. 2, 6, 24）。<br>**由Antigravity自行推斷：** 辯論演化架構高度適配社科／教育之理論假說辯證。 | **原文提及：** 假說驅動型探索系統，結合專家盲測評比與真實體外濕實驗驗證（pp. 2, 9–10, 24）。 | **原文提及：** 文獻綜合 $\rightarrow$ 假說與實驗方案生成 $\rightarrow$ 辯論錦標賽演化；人類接手濕實驗驗證（pp. 2–3, 24）。 |
| **PaperOrchestra**<br>(Song et al., 2026) | **原文提及：** 工程／資訊科學（AI 研究論文，ICLR/CVPR 基準；pp. 1, 3–4）。<br>**由Antigravity自行推斷：** 解耦架構經格式與語料調整後，高度適用於社科、醫學、教育等各領域論文寫作。 | **原文提及：** 獨立寫作框架研發與基準評測（自動化 SxS、AgentReview 與人工並排評估；pp. 1, 4, 10–11），不執行實驗。 | **原文提及：** 研究後期寫作階段（大綱與視覺化規劃 $\rightarrow$ 繪圖與目標文獻綜述 $\rightarrow$ 分節撰稿 $\rightarrow$ 審稿精修；pp. 4–5）。 |
| **From Automation to Autonomy**<br>(Zheng et al., 2025) | **原文提及：** 橫跨 AI/ML、資料科學、統計、自然科學與生醫（化/生/醫/物/天文）與通用領域，僅於 Auto-Bench 短暫提及社會科學（pp. 3, 7, 17–18）。<br>**由Antigravity自行推斷：** 凸顯人文社科專用多代理工具目前仍為學術空白。 | **原文提及：** 系統性文獻回顧與三層自主度分類學綜合評述（Survey & Taxonomy；pp. 1–2）。 | **原文提及：** 盤點科學方法六階段（文獻、構想、實驗、分析、驗證、迭代精修；pp. 3, 17–18）。 |

審視上述兩張對照表可以發現一個極具方法學意涵的現象：計算機科學家所打造的科研多代理系統，多半假設研究任務具備「可程式化驗證的基準」或「明確的濕實驗室指標」，且假設使用者已經具備極強的領域知識與驗收能力，甚至追求「由 AI 代理獨立產出論文」。然而，當我們把這類架構帶進**人文學、社會科學與跨領域研究生**的論文寫作現場——特別是面對**問卷調查、深度訪談、田野觀察、文本與檔案分析、政策評估或跨領域實證設計**時——就必須進行關鍵的**跨領域方法學適配（Cross-Disciplinary Adaptation）**：研究者無法也不應要求 AI 替自己偽造田野與調查資料、代替詮釋情境脈絡或取代人類價值判斷，而是需要借重多代理在「文獻綜述與事實檢索精準度（如 *PaperOrchestra*、*SciAgents*）」與「對抗審查與理論／假說辯證深度（如 *AI Co-Scientist*、*Agent Laboratory*）」上的長處，來鍛鍊自己的批判思考，而不是讓一群 AI 在背景替自己把整篇文獻探討靜悄悄地寫完。

---

## 課前預習檢核與延伸思考

在閱讀完上述系統剖析後，建議於進入 [第十章主講義](10_Multi-Agent多代理協作與學術團隊設計.md) 課堂實作前先思考兩個問題：
1. 從這五套系統中選出 **2 個你最想引進個人論文團隊的角色機制**（例如 *SciAgents* 的概念定義把關、*AI Co-Scientist* 的 Reflection 反查幻覺，或 *PaperOrchestra* 的大綱與檢索分離）。
2. 思考若將 *The AI Scientist* 的「無人類暫停點全自動迴圈」直接用於你的碩士論文，會觸犯哪些學術誠信與能力養成紅線？

---

## 參考文獻（References）

本補充導讀所剖析之科研多代理系統與綜合評述，其原始學術出處如下（均採 APA 第七版格式編排，對應檔案收錄於本專案 `01_papers/raw_pdf/`）：

- **Ghafarollahi, A., & Buehler, M. J. (2024).** SciAgents: Automating scientific discovery through bioinspired multi-agent intelligent graph reasoning. *Advanced Materials*, *36*(50), 2413523.
- **Gottweis, J., Weng, W.-H., Daryin, A., Tu, T., Palepu, A., Sirkovic, P., Myaskovsky, A., Weissenberger, F., Rong, K., Tanno, R., Saab, K., ... & Natarajan, V. (2026).** *Accelerating scientific discovery with Co-Scientist*. Google Cloud AI Research & Google DeepMind.
- **Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2026).** Towards end-to-end automation of AI research (The AI Scientist). *Nature*. https://doi.org/10.1038/s41586-026-10265-5
- **Schmidgall, S., Su, Y., Wang, Z., Sun, X., Wu, J., Yu, X., Liu, J., Moor, M., Liu, Z., & Barsoum, E. (2025).** Agent Laboratory: Using LLM agents as research assistants. *arXiv preprint arXiv:2501.04227*.
- **Song, Y., Song, Y., Pfister, T., & Yoon, J. (2026).** PaperOrchestra: A multi-agent framework for automated AI research paper writing. *Google Research*.
- **Yamada, Y., Lange, R. T., Lu, C., Hu, S., Lu, C., Foerster, J., Clune, J., & Ha, D. (2025).** *The AI Scientist-v2: Workshop-level automated scientific discovery via agentic tree search*. Sakana AI.
- **Zheng, T., Deng, Z., Tsang, H. T., Wang, W., Bai, J., Wang, Z., & Song, Y. (2025).** From automation to autonomy: A survey on large language models in scientific discovery. In *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)* (pp. 17733–17750). Association for Computational Linguistics.
