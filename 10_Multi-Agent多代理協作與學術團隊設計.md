---
puppeteer:
  displayHeaderFooter: true
  headerTemplate: '<div style="font-size: 14px; margin: 0 auto;">第十章：Multi-Agent 多代理協作與學術團隊設計</div>'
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

# 第十章：Multi-Agent 多代理協作與學術團隊設計

## 課程導讀

在前九章的學習歷程中，我們已經為碩士論文或專題研究建立起一套相當嚴密的數位知識工程管線。我們從上下文工程與研究規格書（`PROJECT.md`）出發，接續完成了 OpenAlex 系統性檢索、CrossRef 書目元數據治理、學術 Markdown 純淨轉譯、本機 768 維檢索增強生成（Retrieval-Augmented Generation，RAG）向量錨定、七維原子閱讀卡片，乃至於 BERTopic 主題建模、雙層次文獻比較矩陣，以及結合問題化理論與 CARS 四步修辭的學術空白立論防禦（`02_notes/research_gap_statement.md`）。

然而，當研究者準備跨越前期的資料整理，正式邁入 `03_drafts/` 撰寫數千字乃至上萬字的學位論文第一章「緒論」與第二章「文獻探討」，並同時進行高強度的引文查核與理論品質把關時，許多同學會驚訝地發現：過去一直表現良好的「單一對話代理（Single-Agent）」突然開始力不從心。原本在對話開頭約定好的「嚴禁無中生有」與「必須標註頁碼錨點」，寫到第三個小節時便悄悄被模型遺忘；更棘手的是，當你請剛剛替你寫完初稿的同一個代理「用最嚴格的審稿標準幫我檢查這段有沒有錯」，它往往只會客氣地順著自己的論述潤飾文字，對顯而易見的邏輯漏洞視而不見。

這種現象並非提示詞寫得不夠禮貌，而是單一代理架構在長程複雜學術任務下的先天物理瓶頸。貫穿本章（第十講）教學實作的核心法則為：

> **多代理協作（Multi-Agent Collaboration）的真正價值，不在於「找一群 AI 互相聊天」，而在於透過「角色專責化、脈絡隔離（Context Isolation）與結構化工件交接（Structured Artifact Handoff）」，讓檢索、撰稿與事實稽核彼此制衡，而人類研究者始終握有研究團隊總主持人（Principal Investigator，PI）的最終裁決權。**

在本章的課程中，我們將先解剖單一代理在高階學術寫作中的三重天花板，並建立多代理系統（Multi-Agent System，MAS）的四種經典協作拓撲模式；接著，我們將提煉 *SciAgents*、*The AI Scientist*、*Agent Laboratory*、*AI Co-Scientist* 與 *PaperOrchestra* 等前沿科研多代理系統的核心設計智慧（五篇論文的逐篇細部剖析與適用學科對照，已獨立收錄於課前導讀講義 [10_補充_前沿科研Multi-Agent論文導讀與學科適配.pdf](10_補充_前沿科研Multi-Agent論文導讀與學科適配.pdf)），釐清全自動科研與 PI 人機共駕之間的倫理界線；最後，我們將部署專案專屬的 `research_team_orchestrator` Skill 模組，學習如何在 Antigravity 2.0 中運用「團隊規格藍圖 ＋ **對話內動態派工**（`define_subagent` / `invoke_subagent`）」建構屬於自己的四人學術研究團隊，完成單節「大綱規劃 $\rightarrow$ 實證檢索與補證 $\rightarrow$ 撰稿與人審調整 $\rightarrow$ 隔離事實稽核」四代理全流程動態派工試跑，為下一章的持久化部署（**宣告設定**與**程式管理**）、原生模式選型與多代理對抗式同儕審查奠定穩固的組織基礎。

---

## 課前準備：部署多代理團隊協調模組與盤點前置資產

在著手設計個人的學術研究多代理團隊之前，請先確認工作區已擴充第十章專屬的能力模組，並透過本模組附帶的本機工具 `team_blueprint_tool.py` 盤點前九章所累積的研究資產，以及初始化個人團隊藍圖起始檔。

### 1. 工作區目錄結構擴充（新增 `.agents/skills/research_team_orchestrator/`）

請在個人工作區 `my_thesis_workspace` 的 `.agents/skills/` 目錄下建立 **`research_team_orchestrator`** 模組，延續第六至第九章的標準化資料夾配置：

- **核心流程入口：** `.agents/skills/research_team_orchestrator/SKILL.md`
- **靜態規範與藍圖範本：**
  - `.agents/skills/research_team_orchestrator/resources/team_blueprint_template.md`
  - `.agents/skills/research_team_orchestrator/resources/orchestration_criteria.md`
- **少樣本學習示範：** `.agents/skills/research_team_orchestrator/examples/sample_team_blueprint.md`
- **本機自動化輔助工具：** `.agents/skills/research_team_orchestrator/scripts/team_blueprint_tool.py`

完成配置後，工作區與本章協作相關之目錄關聯如下（行寬已依閱讀版面精簡標註）：

```text
my_thesis_workspace/
│
├── AGENTS.md                         # 【課前預置】全域代理鐵律
├── PROJECT.md                        # v1.0 開題定錨版研究規格書
├── 01_papers/
│   └── vector_index.json             # 第五章：本機 RAG 向量索引
├── 02_notes/
│   ├── cards/                        # 第六章：原子閱讀卡片庫
│   ├── literature_matrix.md          # 第八章：跨篇文獻比較矩陣
│   ├── research_gap_statement.md     # 第九章：學術空白與防禦報告
│   └── research_team_blueprint.md    # 【本章產出】多代理團隊設計藍圖
├── 03_drafts/                        # 交接工件與正式章節草稿目錄
└── .agents/                          # Antigravity 客製化目錄
    ├── rules/                        # 【課前預置】全域與團隊治理規則 (*.md)
    ├── agents/                       # （預留：第十一章將展開宣告式 Subagent 設定）
    └── skills/
        └── research_team_orchestrator/   # 【本章新增】團隊協調與設計模組
            ├── SKILL.md
            ├── resources/
            ├── examples/
            └── scripts/
                └── team_blueprint_tool.py

```

### 2. 本機前置盤點、藍圖建置與合規驗證（`team_blueprint_tool.py`）

在展開多代理架構設計與派工之前，建議先透過 `.agents/skills/research_team_orchestrator/` 模組配備的輕量化本機工具 **`team_blueprint_tool.py`**，完成前置資產盤點與藍圖起始架構的建立：

- **存放相對路徑：** `.agents/skills/research_team_orchestrator/scripts/team_blueprint_tool.py`
- **課前準備核心指令：**
  1. **`check-inputs`（課前前置資產盤點）：** 自動掃描工作區根目錄與 `02_notes/`、`01_papers/` 及 `03_drafts/` 目錄，檢查 `PROJECT.md`、`02_notes/literature_matrix.md`、`02_notes/research_gap_statement.md` 與本機向量索引是否存在，並在終端機以純文字標籤（`[就緒]`、`[缺失]`、`[尚未建立]`）回報各項前置檔案的完整性，避免團隊在缺乏基底資料時空轉。
  2. **`init`（標準藍圖初始化）：** 從 `resources/team_blueprint_template.md` 複製並生成個人專屬的 `02_notes/research_team_blueprint.md` 起始架構（內建防覆蓋保護，需傳入 `--force` 才會覆寫既有藍圖），方便依 `PROJECT.md` 與 `examples/sample_team_blueprint.md` 客製化填寫。
  3. **`validate`（藍圖 Schema 與治理合規驗證）：** 檢查 `02_notes/research_team_blueprint.md` 是否具備 YAML Frontmatter（7 項必備中繼資料）、四大標準章節標題、`禁止`、`唯讀`、`HITL`、`隔離` 等治理關鍵字，以及是否已清除所有「請填入」佔位字；若缺漏則依錯誤訊息補齊並覆檢至回傳 `[PASS]`（亦可透過 `research-team-orchestrator` Skill 依 `SKILL.md` 第 1–6 步引導 Agent 協助完成）。

請於課前先在終端機依序執行前置盤點、藍圖初始化，並在客製化填寫後完成合規驗證：

```bash
# 1. 課前盤點工作區前置研究資產是否齊備
python .agents/skills/research_team_orchestrator/scripts/team_blueprint_tool.py \
  check-inputs

# 2. 初始化個人研究團隊藍圖起始檔（產生 02_notes/research_team_blueprint.md）
python .agents/skills/research_team_orchestrator/scripts/team_blueprint_tool.py \
  init

# 3. 依 PROJECT.md 填寫完畢後，驗證藍圖格式與治理規則是否通過 [PASS]
python skills/research_team_orchestrator/scripts/team_blueprint_tool.py \
  validate 02_notes/research_team_blueprint.md

```

---

## 第一節：從單兵作戰到研究團隊——單代理極限與多代理協作拓撲

### 1.1 為什麼不能只靠一個對話框寫完論文？單代理的三重天花板

在討論多代理系統之前，我們必須先回答一個務實的問題：既然現代大型語言模型已具備數十萬 Token 的長上下文視窗，為什麼我們不能直接把所有閱讀卡片、文獻矩陣與論文原文通通放進同一個對話框，請單一 AI 代理從頭到尾一手包辦？

在真實的長程學術寫作與自動化文獻分析實驗中（Zheng et al., 2025; Song et al., 2026），單一對話代理一旦同時承擔「檢索、規劃、撰稿與審查」四重任務，便會迅速撞上三個相互加劇的結構性瓶頸：

1. **上下文稀釋與中段遺忘（Context Dilution & Lost in the Middle）：** 當單一視窗不斷累積指令、檢索回傳的英文段落、修訂歷史與草稿全文時，模型對最早輸入的 `PROJECT.md` 研究邊界與 APA 引註紀律的注意力權重會逐漸被稀釋，導致寫作後半段開始偏離核心研究問題（RQs），甚至遺忘頁碼標註規則。
2. **工具注意力競爭與偷懶跳步（Tool Attention Competition）：** 當同一個代理必須在「構思流暢的學術中文敘事」與「繁瑣地多次呼叫 `search_paper_chunks` 反覆核對英文數據」之間切換時，語言模型基於生成流暢度的偏好，極容易在記憶模糊處直接以預訓練常識腦補數字或年份，跳過實際查證步驟。
3. **同源確認偏誤（Self-Confirmation Bias）：** 這對論文品質而言最為致命。當同一個代理剛費盡心思寫出一段論證，對話歷史中已充滿它選擇該論點的理由；此時若要求它立刻轉換口吻自我審查，模型會高度傾向維護既有立場（Sycophancy / Self-Bias），只能挑出幾處標點或用詞微調，無法像外部審稿人那樣拆穿核心推論漏洞。

### 1.2 多代理系統的核心工程機制：角色專責、脈絡隔離與最小權限

為了解決單代理在同一個長視窗中「既當球員又當裁判」的結構缺陷， **多代理系統（Multi-Agent System，MAS）** 將原本單體式的大型任務，拆解為多個各司其職的專責代理（Specialized Agents）。為了讓同學直覺對照單兵作戰與團隊協作在底層資訊流上的根本差異，圖 10-1 整理了「單一代理模式」與「多代理隔離協作模式」的架構對比。請在觀察時特別留意右側架構中「獨立視窗」與「交接工件」如何切斷偏誤傳遞鏈。

![圖 10-1：單代理上下文污染與多代理隔離協作架構對比](figures/10_single_vs_multi_agent.png "圖 10-1：單代理上下文污染與多代理隔離協作架構對比")

從圖 10-1 可以清楚歸納出多代理學術團隊之所以比單代理更可靠的三大工程支柱：

1. **角色專責化（Role Specialization）：** 每個代理只專注於單一性質的心智作業。檢索代理的目標函數是「精準召回原文與頁碼」，撰稿代理的目標函數是「依據證據寫出概念連貫的段落」，而稽核代理的目標函數則是「揪出草稿中未受原文支持的句子」，三者目標明確且互不干擾。
2. **上下文隔離（Context Isolation）：** 這是多代理設計最關鍵的技術核心。所謂隔離，是指撰稿代理在撰寫時的自我推論與內心戲， **不會進入稽核代理的對話歷史**。稽核代理是在一個全新的空白上下文中啟動，它眼裡只有「草稿文本」與「本機原文檢索結果」，因此能保持冷靜客觀的審稿視角。
3. **最小權限工具綁定（Least-Privilege Tool Binding）：** 並非每個代理都該擁有所有工具與所有資料夾的寫入權。舉例而言，僅賦予實證檢索員讀取卡片與呼叫 `search_paper_chunks` 的權限，卻禁止它修改 `03_drafts/` 正式草稿；同時嚴格限制所有代理對 `01_papers/` 原始文獻庫僅具備唯讀權限，從制度上防堵錯誤覆寫。

### 1.3 學術研究常見的四大 Multi-Agent 協作拓撲模式

確立了角色隔離的原則後，接下來必須決定「這些代理之間要如何溝通與排班？」在多代理系統設計中，成員之間的連結結構與任務調度順序稱為**協作拓撲（Collaboration Topology）**。針對文獻探討與論文寫作的實務需求，圖 10-2 繪製了四種最核心的學術多代理協作拓撲架構，請觀察各模式中任務流向與反饋迴圈的設計差異。

![圖 10-2：學術研究四大 Multi-Agent 協作拓撲架構](figures/10_multi_agent_topologies.png "圖 10-2：學術研究四大 Multi-Agent 協作拓撲架構")

如圖 10-2 所示，四種拓撲各自對應不同的研究情境，在實務設計時必須依照任務特性擇一或混合搭配。為了協助同學掌握選型準則，下表從結構特徵、適用研究任務與主要工程風險三個面向，比較這四種拓撲模式：

| 拓撲模式名稱 | 運作與資訊流特徵 | 最適合的學術研究任務 | 主要風險與防範策略 |
| :--- | :--- | :--- | :--- |
| **順序流水線**<br>(Sequential Pipeline) | 前代理產出標準化工件後，依固定順序交棒給下一位代理 | 單一小節之「大綱規劃 $\rightarrow$ 實證檢索 $\rightarrow$ 起草 $\rightarrow$ 稽核」 | **錯誤累積：** 任一環節出錯將傳遞至下游；須於交接點設人類檢查閘門 |
| **協調者派工**<br>(Orchestrator-Worker) | 由中央協調代理讀取全局規格，動態拆解任務派發給子代理並彙整 | 跨章節寫作調度、依 `PROJECT.md` 動態指派不同專責分析代理 | **協調者過載：** 協調者應只控管大綱與進度，不可親自吞入大篇幅全文 |
| **平行分片綜整**<br>(Parallel Fan-Out) | 將大任務切分為互不重疊的切片，同步派出多個子代理作業後收斂 | 針對 RQ1–RQ3 平行檢索證據、批次核對多張閱讀卡片與原文 | **配額耗損與重複：** 須事先切清各分片負責的構面或文獻清單，避免撞車 |
| **對抗辯論與演化**<br>(Adversarial Debate) | 生成代理與批判代理在隔離脈絡下多輪交鋒、修訂或競逐排序 | 學術空白壓力測試、模擬同儕審查、高難度理論張力段精修 | **無限迴圈與空轉：** 須設定最大交鋒回合數（如 2 至 3 輪）並由 PI 終局裁決 |

綜合上表比較可知，沒有任何一種拓撲是萬能的。優秀的學術研究系統往往採取「混合拓撲」：例如以「協調者派工」作為主幹架構，在單節撰稿流程採「順序流水線」，遇跨研究問題取證時切換為「平行分片」，最後在品質把關階段啟動「對抗辯論」並收斂至人類審查。

```text
老師的提醒：
初學 Multi-Agent 設計時，最容易掉進的誤區是「過度拆分」。
有些同學看到多代理很酷，就在筆記裡一口氣設計了十個角色：
英文潤飾員、標點檢查員、標題命名員、摘要員……
請記住：每多切分一個代理，就會增加一次跨代理的上下文交接
成本與資訊損耗風險。在學術研究中，只有當兩個任務「需要截
然不同的工具權限」，或者「彼此存在立場衝突與監督制衡需求」
（例如撰稿與稽核必須隔離）時，才值得拆分為獨立代理！

```

---

## 第二節：前沿科研 Multi-Agent 系統核心啟發與跨學科適配反思

理解了多代理的基本工程原理與拓撲模式後，我們接著將視角放大至國際頂尖科學研究機構的實踐成果，從本課程 `01_papers/raw_pdf/` 收錄的五套前沿科研多代理系統與綜述文獻（*Zheng et al., 2025*）中，提煉可直接遷移到碩士論文團隊的設計智慧。

> **課前深入導讀連結：** 有關五套系統（*SciAgents*、*The AI Scientist v1/v2*、*Agent Laboratory*、*AI Co-Scientist*、*PaperOrchestra*）之完整角色拆解、適用學科領域、研究性質與涵蓋研究階段（含原文頁碼錨點與推斷標註），請參閱獨立預習講義 [10_補充_前沿科研Multi-Agent論文導讀與學科適配.md](10_補充_前沿科研Multi-Agent論文導讀與學科適配.md)。

### 2.1 五套前沿科研系統的核心設計智慧與人機共駕光譜

在 *From Automation to Autonomy*（**Zheng et al., 2025**）的分類光譜中，科學代理人正從「單點工具（Level 1）」與「分析型代理（Level 2）」邁向「高階研究自主化（Level 3）」。下表濃縮了五套最具代表性科研系統的角色配置、協作機制，以及最值得本課程借鏡的設計亮點：

| 系統名稱與文獻來源 | 核心代理角色配置 | 主要協作拓撲機制 | 人類研究者的定位 | 本課程最核心的設計借鏡 |
| :--- | :--- | :--- | :--- | :--- |
| **SciAgents**<br>(Ghafarollahi & Buehler, 2024) | Planner, Assistant, Ontologist, Scientist 1/2, Critic | 群聊協調＋知識圖譜本體推理＋批判審查 | 初始任務發起者與階段性人工干預者 | **`Ontologist` 與 `Critic` 分離：** 先結構化概念關聯再審查，降低發散幻覺 |
| **The AI Scientist-v2**<br>(Yamada et al., 2025) | 構想生成、Experiment Manager、論文撰寫、VLM 審稿人 | 樹狀搜尋管理＋端到端自動化迴圈 | 僅設定高層次方向（追求無人值守產出） | **警示反例：** 端到端無人值守模式不適用於需真人研究與能力養成的學位論文 |
| **Agent Laboratory**<br>(Schmidgall et al., 2025) | PhD, Postdoc, ML/SW Engineer, Professor, 3 Reviewers | 階段流水線＋角色對話＋模擬會議審查 | 支援自主模式或「階段性人類回饋共駕」 | **Co-pilot 實證：** 階段節點納入人類回饋，產出品質顯著高於全放任自主 |
| **AI Co-Scientist**<br>(Gottweis et al., 2026) | Supervisor + Generation, Reflection, Ranking, Evolution, Proximity, Meta-review | 非同步排程＋科學辯論＋Elo 錦標賽演化 | 設定研究目標、提供專業引導與濕實驗驗證 | **Reflection ＋ 辯論排序：** 以外部檢索防幻覺，並透過多代理辯論優化論點 |
| **PaperOrchestra**<br>(Song et al., 2026) | Outline, Literature Review, Plot/Draft, Content Refinement | 大綱驅動＋部分平行處理＋審稿反饋精修 | 提供前置研究材料與設計理念的作者 | **寫作解耦管線：** 將大綱規劃、文獻檢索、撰稿與審查修訂拆給專責代理 |

### 2.2 跨學科方法學適配：計算機系統與人文社科／跨領域研究的關鍵界線

對照 *Zheng et al.（2025）* 的綜合評述與上表系統的實證範疇可以發現：現有前沿科研多代理系統多半聚焦於**機器學習、生物醫學或材料計算**等具備「可程式化驗證基準」或「明確濕實驗指標」的領域，且常以「AI 獨立產出論文」為工程目標。

然而，當我們把這類架構帶進**人文學、社會科學與跨領域研究生**的論文寫作與研究訓練現場——面對**問卷調查、深度訪談、田野觀察、文本與檔案分析、政策評估或跨領域實證設計**等研究方法時——就必須進行關鍵的**跨領域方法學適配（Cross-Disciplinary Adaptation）**：
1. **不可外包的實證場域與詮釋主體性：** 研究者無法也不應要求 AI 偽造田野或調查資料、代替進行富含情境脈絡的質性或歷史詮釋，或越權做出核心理論立場的取捨。
2. **精準借鏡兩大長處：** 在守住研究倫理與主體性的前提下，人文社科與跨領域研究者最應借重多代理在**「文獻綜述與事實檢索精準度」**（如 *PaperOrchestra* 的檢索與撰稿分離、*SciAgents* 的概念定義錨定）與**「對抗審查與理論辯證深度」**（如 *AI Co-Scientist* 的反思檢索與多方辯論、*Agent Laboratory* 的階段人機共駕）上的優勢，把多代理團隊設計成**照亮論證盲點的聚光燈**，而不是替你交作業的代工廠。

### 2.3 課堂探索小活動：科研團隊角色移花接木與倫理紅線診斷

> **活動時間：** 15 分鐘
> **活動目標：** 將前沿系統的 Multi-Agent 機制轉化為個人研究需求，並劃出清楚的學術倫理邊界。
>
> 1. 請對照 2.1 節對照表（與課前導讀講義）中五套科研系統的角色設計，與鄰近同學討論並挑出 **2 個你最想引進自己論文工作流的角色機制**（例如：*SciAgents* 的概念定義把關、*AI Co-Scientist* 的 Reflection 代理結合搜尋防幻覺、或 *PaperOrchestra* 的 Outline 與 Literature Review 分離）。
> 2. **倫理與主體性檢核：** 接著思考，如果把 *The AI Scientist* 的全自動撰稿與無暫停點迴圈直接搬到你的碩士論文寫作中，會違反哪些學術誠信或能力養成原則？寫下一條你在設計個人團隊時絕對不會放手給 AI 的「紅線任務」。

```text
老師的真心話：
讀完 The AI Scientist 或 PaperOrchestra 這類頂尖論文時，同學
常會驚嘆：「原來 AI 團隊已經強到可以自動生出一整篇論文了！」
但請大家冷靜思考一個問題：期刊之所以接受這些研究，是因為該
研究本身是在驗證「AI 系統的能力極限」；而你寫碩士論文的目標，
是透過研究訓練證明「你具備獨立發現問題、查證證據與建構論述
的學者資格」。如果一個多代理系統幫你跑完了檢索、寫完了初稿、
甚至自己給了自己 Accept 的模擬審查分數，而你連原文都沒核對過
一次，那這套團隊不是你的研究助手，而是替你製造學術風險的隱形
炸彈。永遠要把多代理團隊設計成「照亮盲點的聚光燈」，而不是
「替你交作業的代工廠」。

```

---

## 第三節：設計你的 PI 主導學術研究團隊——藍圖契約與動態派工實戰

在吸收了多代理隔離原理與國際前沿系統的架構精髓後，**本節的核心目的，是帶領研究者將前兩節的方法論原則，落地為一套在個人電腦 `my_thesis_workspace` 與 Antigravity 2.0 Desktop 中即可穩健運轉的實戰工作流。** 為了兼顧人文社科與跨領域研究生的學習友善度，我們不採取複雜的非同步程式框架開發，而是依循**「概念與設計 $\rightarrow$ 藍圖建檔 $\rightarrow$ 動態派工實作」**的三步節奏展開：先確立**人類總主持人（PI）主導的四代理分工與工件契約**（3.1–3.2 節），接著剖析 **`02_notes/research_team_blueprint.md` 團隊藍圖**的結構規範（3.3 節），最後在 Antigravity 2.0 中認識**對話內動態派工**原理，並透過課堂實作活動完成藍圖格式驗證與單節四代理全流程隔離試跑（3.4–3.5 節）。

### 3.1 PI 主導之四代理學術寫作與稽核架構

在研究專案進入 `03_drafts/` 撰寫與精修階段時，過度龐雜的角色編制只會增加管理負擔；經過實務驗證，最精簡卻又具備完整制衡力量的配置為 **「人類 PI ＋ 四位專責 AI 代理」**。圖 10-3 展示了這個團隊如何連結前九章累積的知識資產庫與本機 RAG 檢索工具，並透過兩道人類審查閘門（HITL Gates）產出高可信度的論文草稿。請在閱讀時順著箭頭觀察各代理只能存取哪些資料，以及他們透過哪些中介檔案交棒。

![圖 10-3：PI 主導之四代理學術寫作與稽核交接工作流](figures/10_pi_led_team_workflow.png "圖 10-3：PI 主導之四代理學術寫作與稽核交接工作流")

如圖 10-3 所示，四位代理與人類總主持人之間存在嚴格的職責劃分與目錄讀寫權限邊界（Least-Privilege Boundaries）。下表詳細定義了每一位成員的任務邊界、授權工具與防越權紅線：

| 角色定位 | 核心任務職責 | 授權工具與可讀路徑 | 允許寫入路徑 | 明確禁止事項（紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **人類總主持人 (PI)** | 決定論文主張、核定寫作大綱與實證證據清單、裁決稽核衝突與最終定稿 | 全工作區完整控制權 | `PROJECT.md` 與所有正式定稿 | 不將研究價值判斷與理論取捨完全外包給模型 |
| **角色 A：協調與大綱總監** | 解析 `PROJECT.md`、`literature_matrix.md` 與空白報告，拆解小節主題句 | 唯讀 `PROJECT.md` 與 `02_notes/` | `03_drafts/_outline_plan.md` | 禁止自行撰寫正式章節正文；不得跳過 HITL 閘門 |
| **角色 B：實證檢索員** | 中轉英精準查詢，按「論點／對比軸線」分組組裝帶錨點之實證證據清單 | `search_paper_chunks`；唯讀 `02_notes/cards/` | `03_drafts/_evidence_list.md` | 禁止更動 `01_papers/`；禁止輸出未附原文出處的推論 |
| **角色 C：學術撰稿員** | 嚴格依大綱、分組清單與概念中心對映矩陣，落實「反逐條列舉」規則（同句群組引註＋轉折語比較差異）與 APA 第七版引註 | 唯讀 `_outline_plan.md`、`_evidence_list.md` 與 `02_notes/literature_matrix.md`（第二層概念矩陣） | `03_drafts/02_literature_review_draft.md` | 禁止憑預訓練常識補寫清單以外的數據或年份；禁止照 `[EV-XX]` 順序逐條列舉 |
| **角色 D：事實稽核員** | 於隔離上下文中逐句反查草稿與原文，標示無錨點、過度外推或 `[流水帳風險]` | `search_paper_chunks`；唯讀 `03_drafts/` 與 `02_notes/` | `03_drafts/_audit_report.md` | 禁止讀取撰稿過程對話紀錄；禁止擅自覆寫正文 |

仔細觀察上表最後一欄可以發現，這套團隊的精妙之處在於「角色 C（撰稿員）無法直接查詢開放記憶或改寫證據」，而「角色 D（稽核員）看不到撰稿員在想什麼，卻擁有獨立呼叫 `search_paper_chunks` 反查原文的武器」。這樣的權限錯位設計，正是遏止學術幻覺與自寫自審偏誤的關鍵防線。

### 3.2 結構化交接契約與雙重人類審查閘門

在沒有明確規範的情況下，讓多個代理協作最常發生的災難是「口頭傳話失真」：第一位代理寫了一千字的建議，第二位代理摘要成三百字，等到第三位代理撰稿時，原始文獻的年份與統計顯著水準早就面目全非。為了解決資訊遞減問題，我們不讓代理靠聊天氣泡互相傳話，而是規定所有跨代理交接必須寫入實體的**工作區共享 Markdown 工件（Shared Workspace Artifacts）**：

1. **寫作大綱計畫（`03_drafts/_outline_plan.md`）：** 記載每一小節欲回應的研究問題、概念中心主題句（Topic Sentence）、預期編排的共識／爭端／微差軸線，以及要交給檢索員的英文查詢關鍵詞組。
2. **依論點／對比軸線分組之實證證據清單（`03_drafts/_evidence_list.md`，Evidence List）：** 依小節論點下的「**學術共識群組／跨篇爭端對比軸線／情境微差邊界**」分組編排，每筆條目保留 `[EV-01]`、`[EV-02]` 編號，強制要求附帶 APA 文內引註與書目、來源檔案名、頁碼或區塊（Chunk）標籤、英文原文關鍵句，以及繁體中文摘要。
3. **標註錨點之章節草稿（`03_drafts/02_literature_review_draft.md`）：** 撰稿員須參照第二層概念中心對映矩陣落實「反逐條列舉」規則——將支持同一論點的文獻整合於同句內進行群組引註，並運用轉折語比較差異；每項實證主張句尾須同時標註 **APA 文內引註與對應 `[EV-XX]` 編號**，方便下游稽核與人類回溯（待全部審查與定稿後，再以 `scripts/remove_ev_tags.py` 批次移除 `[EV-XX]`，僅保留純 APA 引註）。
4. **獨立事實稽核報告（`03_drafts/_audit_report.md`）：** 稽核員必須針對草稿逐段產出四態事實判定標籤——`[通過]`、`[證據不足]`、`[疑似錯引]` 與 `[推論過度]`，並寫明原文比對依據；若草稿仍有依 `[EV-XX]` 編號逐條列舉的情形，則額外標記 **`[流水帳風險]`**。

在這四份工件之間，我們刻意安插了兩道**強制人類暫停點（HITL Gates）**：第一道閘門位於寫作大綱與實證證據清單產出之後，確保撰稿方向與納入文獻群完全符合 PI 意圖；第二道閘門位於事實稽核報告產出之後，由 PI 親自決定哪些段落需要補檢索、哪些過度推論必須刪除，藉此確保人類始終掌握論文論證的主導權。

### 3.3 團隊設計藍圖（`02_notes/research_team_blueprint.md`）的結構剖析

確立了 3.1 節的角色邊界與 3.2 節的交接契約後，下一步便是將這些口頭共識固化為一份可供人類 PI 與 AI 主代理共同參照的規格文件——**`02_notes/research_team_blueprint.md`**。在本章採行的**動態派工**模式中，所有 Subagent 的角色職責、讀寫禁區與暫停閘門，**全部集中定義在這份藍圖契約裡**；不同於第十一章才登場、由系統底層自動掃描的 `.agents/agents/*.md` 原生設定檔，這份藍圖的角色是作為**主協調代理在對話中讀取並動態轉譯為子代理指令的「單一事實來源（Single Source of Truth）」**。

為了兼顧人類可讀性與自動化腳本檢查，標準藍圖（範本見 `.agents/skills/research_team_orchestrator/resources/team_blueprint_template.md`，示範見 `examples/sample_team_blueprint.md`）採用 **「YAML Frontmatter ＋ 四大標準章節」** 的雙層結構：

1. **上半部：YAML Frontmatter（7 項必備中繼資料）**
   位於檔案最頂端兩條 `---` 分隔線之間，用來宣告藍圖的機器可讀身分與治理參數：
   - `type` 與 `blueprint_version`：固定標記為 `research_team_blueprint` 與版本號（如 `"1.0"`）。
   - `project_title`：對齊根目錄 `PROJECT.md` 的論文工作題目，確保團隊不偏離研究範圍。
   - `topology_pattern`：宣告採行的混合拓撲組合（例如 `"Orchestrator-Worker + Sequential Pipeline + Adversarial Audit"`）。
   - `agent_count`：設定團隊中的 **AI 代理數量**（本課程標準配置為 `4`；**注意：人類 PI 為最高決策者，不計入此數字**）。
   - `hitl_gates` 與 `created_date`：宣告強制人類暫停點數量（至少 `2` 道）與建檔日期。

2. **下半部：四大標準章節（藍圖核心規格）**

| 藍圖章節標題（須與驗證格式對應） | 核心設計內容與撰寫重點 | 對應的工程與治理目的 |
| :--- | :--- | :--- |
| **`## 1. 團隊總覽與協作拓撲選型`** | 說明本團隊要克服哪幾項單代理極限、採行何種混合拓撲，並明確列出唯讀前置資產（`PROJECT.md`、`literature_matrix.md`、`research_gap_statement.md`、`vector_index.json`） | 讓主代理在派工前先對齊研究目標與知識庫輸入源，避免無根據發散 |
| **`## 2. 角色名冊與最小權限邊界表`** | 以表格逐一定義四位 AI 角色的「核心職責」、「授權工具與可讀目錄」、「允許寫入路徑」與「明確禁止事項（紅線）」 | **動態派工的指令來源：** 主代理會直接把這一欄的「可讀寫路徑」與「禁止事項」編譯進每個 Subagent 的任務提示詞中 |
| **`## 3. 結構化交接契約與人類審查閘門`** | 規範 `_outline_plan.md`、`_evidence_list.md`（`[EV-XX]`）、章節草稿與 `_audit_report.md` 的格式，並寫明 `HITL Gate 1` 與 `HITL Gate 2` 的暫停觸發點 | 切斷代理間口頭傳話失真，強制主代理在進入高風險階段前停下來等 PI 核定 |
| **`## 4. Antigravity 2.0 派工與隔離驗證試跑計畫`** | 指定採行「動態派工」及規則配合方式，鎖定第二章單一小節作為最小可行試跑範圍（Pilot Scope），並訂定可查證的驗收指標 | 將藍圖轉化為可立刻執行的單節試跑測試案例，檢驗隔離稽核是否真正生效 |

- **設計 `research_team_blueprint.md` 的四個實戰要訣：**
  1. **表格化勝過長篇散文：** 第二節的角色權限邊界務必維持清楚的 Markdown 表格，讓主代理在動態派發單一 Subagent 時能乾淨切出對應欄位。
  2. **寫入路徑嚴格互斥：** 確保四位代理各自只寫入自己負責的中介工件或草稿，**絕不可讓兩位代理同時擁有同一份檔案的寫入權**，且所有代理對 `01_papers/` 一律維持**唯讀**。
  3. **不可遺漏治理關鍵字：** 在藍圖內文中必須明確寫出「**`唯讀`**」、「**`禁止`**」、「**`HITL`**」與上下文「**`隔離`**」的具體機制（這也是下游驗證腳本檢查是否合規的核心依據）。
  4. **清乾淨範本佔位字：** 改寫完畢後確認文中不再殘留 `「請填入...」` 佔位提示，避免主代理在派工時把提示文字誤讀為研究主題。

### 3.4 在 Antigravity 2.0 啟動動態派工（`define_subagent` / `invoke_subagent`）

當 `02_notes/research_team_blueprint.md` 通過 `[PASS]` 驗證後，接下來便能直接在 Antigravity 2.0 中將這份靜態藍圖轉化為實際運作的多代理團隊。同學常會好奇：**「沒有另外撰寫程式或系統設定檔，Antigravity 主代理真的能依照這份 Markdown 藍圖派出彼此隔離的子代理嗎？」**

答案是**肯定的——這正是 Antigravity 原生支援的「對話內動態派工（Dynamic Delegation）」機制。** Antigravity 的主代理（Main Agent）內建 `define_subagent` 與 `invoke_subagent` 工具（以及內建的 `self`、`research`、`browser` 等子代理）。當你在對話框透過 `@` 引用藍圖並指定任務時，主代理就會擔任協調總監，依藍圖中的角色表在**當次對話**現場定義並啟動彼此上下文隔離的子代理：

1. **讀取藍圖與定錨目標：** 主代理讀取 `@02_notes/research_team_blueprint.md` 與 `PROJECT.md`，確認本次寫作小節與權限紅線。
2. **動態定義與隔離派發：** 主代理呼叫 `define_subagent` 與 `invoke_subagent`，依序派出「實證檢索員」、「學術撰稿員」與「事實稽核員」。每個子代理都在**全新空白的上下文視窗**中啟動，只看得到主代理指派給它的目標路徑與規則，**完全看不到其他子代理的內部推論過程**。
3. **工件交接與 HITL 暫停：** 各代理依序將成果寫入 `03_drafts/_outline_plan.md`、`_evidence_list.md`、`02_literature_review_draft.md` 與 `_audit_report.md` 後回報主代理，主代理隨即依藍圖設定於人類審查節點暫停呈報，等待人類 PI 審查、補證或調整後再推進下一步。

- **動態派工的實戰優勢與適用邊界：**
  - **優勢（為何適合第十章入門）：** 只要一份驗證通過的 Markdown 藍圖即可立即運作，**零額外設定檔門檻**就能體驗真正的「上下文隔離」與「角色制衡」，最適合課堂快速試跑單一小節。
  - **邊界限制：** 透過 `define_subagent` 建立的子代理定義**僅在當次對話有效**（開新視窗後須重新引用藍圖指示），且工具權限屬於**軟性提示約束**——若未在定義時明確限制，系統底層並不會強制鎖死寫檔或終端工具的呼叫能力。

> **進階預告（銜接第十一章）：** 當團隊在第十一章正式投入跨章節初稿合成與多輪對抗式同儕審查時，僅靠「當次對話有效」的動態派工容易出現重開視窗後遺漏規則、或審稿員越權改稿的風險。因此，第十一章將系統比較**動態派工、宣告設定（`.agents/agents/*.md` 硬性白名單設定）與程式管理（`run_workflow` 腳本化管線）**三種部署方式的優缺點，並介紹 Antigravity 原生多代理模式（`/swarm`、`/teamwork`、`/boost`）的選型決策。

### 3.5 課堂實作小活動：PI 主導四代理單節寫作及隔離稽核實戰

<<<<<<< Updated upstream
> **活動時間：** 35 分鐘
> **活動目標：** 依序演練 3.1–3.4 節的完整人機協作機制——在本章開頭已完成 `02_notes/research_team_blueprint.md` 前置建置與驗證的前提下，由人類總主持人（PI）輸入論文第二章的某一小節標題，在 Antigravity 2.0 中透過**動態派工**（`define_subagent`／`invoke_subagent`）依序串接**「協調與大綱總監規劃 $\rightarrow$ 人類審查 $\rightarrow$ 實證檢索員查證（證據薄弱時提示人類增補文獻） $\rightarrow$ 學術撰稿員起草 $\rightarrow$ 人類審查調整 $\rightarrow$ 隔離事實稽核員查驗引用」**，完成單一小節從大綱到事實驗證的閉環演練。
>
> 1. **輸入第二章小節標題，由「協調與大綱總監」規劃大綱並經人類審查：**
>    請挑選你論文第二章的 **1 個小節標題** 填入下方括號中，指派主代理依據已就緒之 `02_notes/research_team_blueprint.md` 擔任「協調與大綱總監」產出結構化大綱。大綱寫入檔案後**必須暫停**，由你（PI）開啟 `03_drafts/_outline_plan.md` 審查主題句、論證軸線與研究問題對應是否妥適，確認定案後才可往下交付：
>    > 請依 `02_notes/research_team_blueprint.md` 與 `PROJECT.md` 的規範擔任「協調與大綱總監」，針對我論文第二章的小節標題「【請填入你的第二章小節標題】」，完成以下規劃：
>    > 1. **規劃小節大綱：** 唯讀 `PROJECT.md` 與 `02_notes/` 既有筆記資產（如 `literature_matrix.md`、`research_gap_statement.md`、`topic_landscape.md`），規劃本小節之核心定位、概念中心段落主題句、共識／張力／微差論證軸線與英文檢索查詢關鍵詞組，寫入 `03_drafts/_outline_plan.md`。
>    > 2. **暫停等待人類審查：** 寫入完成後立即暫停並向我簡報大綱重點，待我審查核可或提出修訂意見後再進入下一階段。
>
> 2. **交付「實證檢索員」查證相關證據（若證據薄弱則提示人類增補文獻）：**
>    大綱經你審查確認後，發送以下提示詞派出獨立上下文的「實證檢索員 Subagent」進行區塊級實證查證。**請特別注意其中的「證據薄弱警示與補證迴圈」：** 若檢索員發現某些關鍵論點缺乏直接實證文獻或數據支持，必須暫停並明確提示你缺口構面與建議增補的關鍵詞；此時你可運用第二、三章所學管道（透過 OpenAlex 檢索下載，或將外部搜尋之 PDF 放入 `01_papers/inbox/` 匯入、轉譯並更新本機 RAG 向量索引 `vector_index.json`）增補文獻後再重跑檢索，直到證據充分並由你確認放行：
>    > 我已完成 `03_drafts/_outline_plan.md` 的大綱審查，請依藍圖規範進行動態派工：
>    > 1. **派出實證檢索員 Subagent：** 建立一個獨立上下文的「實證檢索員」，僅讀取核定大綱與 `02_notes/cards/`，並呼叫 `search_paper_chunks` 查證撰寫本小節所需之相關證據，依「**論點／對比軸線**」（區分為共識群組、張力對比組與情境微差／邊界）分組編排，每筆條目保留 `[EV-01]`、`[EV-02]` 編號（含 APA 文內引註、完整 APA 書目、檔名、頁碼／區塊錨點與英文原文關鍵句）寫入 `03_drafts/_evidence_list.md`。
>    > 2. **證據充分度診斷與補證提示：** 請檢索員逐項比對大綱論點之證據覆蓋度；若發現任何論點證據薄弱、命中段落不足或僅餘純觀點文獻，**請務必暫停並向我明確列出證據缺口與建議增補的文獻方向或英文關鍵詞，提示我增補相關文獻**，待我補齊文獻庫並更新索引後重新查證。
>    > 3. **回報審查：** 證據清單完成後先暫停向我簡報各論點證據充分度，等我確認證據充分後再進入撰稿。
>
> 3. **證據充分後，由「學術撰稿員」撰寫小節內容，並經人類審查調整：**
>    確認 `_evidence_list.md` 證據充分後，發送以下提示詞派出「學術撰稿員 Subagent」起草正文。草稿產出後**再次暫停**，請你親自打開 `03_drafts/02_literature_review_draft.md` 逐段審閱並動手調整（例如：修正論述轉折、強化研究者的學術聲音與問題脈絡、精簡冗詞），完成人為調整後再交付最終稽核：
>    > 我已確認 `03_drafts/_evidence_list.md` 的證據充分無誤，請依藍圖規範繼續動態派工：
>    > 1. **派出學術撰稿員 Subagent：** 建立一個獨立上下文的「學術撰稿員」，限定僅唯讀 `03_drafts/_outline_plan.md`、`03_drafts/_evidence_list.md` 與 `02_notes/literature_matrix.md`（第二層概念中心與研究問題對映矩陣），嚴格依概念中心綜整法與 APA 第七版格式撰寫本小節正文，寫入 `03_drafts/02_literature_review_draft.md`：
>    >    - **反逐條列舉寫作規則：** 嚴禁照 `_evidence_list.md` 的 `[EV-01]` $\rightarrow$ `[EV-02]` 順序逐條交代（一篇一句流水帳）。請依概念中心對映矩陣之邏輯，**將支持同一論點的複數文獻整合在同一句內進行群組引註**（如 `(Author A, 2024; Author B, 2025)[EV-01][EV-02]`），並**使用轉折語**（如「然而」、「相較之下」、「進一步而言」等）直接比較不同文獻的樣本、方法或結論差異。
>    >    - **雙重標註紀律：** 每項實證主張句尾須**同時標註 APA 第七版文內引註與 `[EV-XX]` 證據編號**（並於文末列出 APA References），嚴禁補寫清單以外之數據或文獻（定稿後再以程式統一移除 `[EV-XX]`）。
>    > 2. **暫停供人類審查調整：** 撰寫完成後立即暫停，待我親自審查並調整草稿內容後，再通知你交付事實稽核。
>
> 4. **調整完後，交付「事實稽核員」查看論文草稿證據與結構，並於定稿後移除 `[EV-XX]`：**
>    當你完成草稿的審查與人工調整並存檔後，發送以下提示詞，要求主代理在**完全隔離的全新上下文**中派出「事實稽核員 Subagent」，檢查調整後的草稿是否每項主張皆引用恰當且忠於原文（特別留意人工調整後是否意外出現無錨點句子、推論過度，或仍退回逐條列舉）：
>    > 我已完成 `03_drafts/02_literature_review_draft.md` 的審查與調整，請依藍圖規範進行隔離事實稽核：
>    > 1. **派出隔離事實稽核員 Subagent：** 建立一個**完全隔離上下文**的「事實稽核員」（不得繼承大綱、檢索或撰稿過程的對話紀錄），直接讀取我調整後的 `03_drafts/02_literature_review_draft.md` 與 `03_drafts/_evidence_list.md`。
>    > 2. **獨立反查原文與檢驗引用／流水帳風險：** 呼叫 `search_paper_chunks` 獨立反查原始論文分塊，逐句查核草稿中的統計數值、樣本範圍、一手／二手引文主體與推論邊界是否引用恰當；同時檢查草稿是否仍有按 `[EV-XX]` 順序逐條列舉的情形。
>    > 3. **輸出稽核報告：** 將 `[通過]`、`[證據不足]`、`[疑似錯引]` 與 `[推論過度]` 之逐句比對結果（若發現仍有逐條列舉情形，請一併標記 **`[流水帳風險]`** 並建議如何合併群組引註與轉折比較）寫入 `03_drafts/_audit_report.md` 後向我回報。
>    （待你依稽核報告完成修訂與定稿裁決後，即可於終端機執行 `python scripts/remove_ev_tags.py 03_drafts/02_literature_review_draft.md` 批次移除所有暫時性 `[EV-XX]` 標記，產出純 APA 格式之潔淨定稿版。）
>
> 5. **檢視稽核結果與部署反思：**
>    閱讀 `03_drafts/_audit_report.md` 檢視是否有被揪出的過度推論或引用瑕疵（例如是否把前人轉引的調查誤植為當篇作者實測），將本次四代理協作與人機審查紀錄寫入 `04_research_data/diaries/`；同時思考若將這套流程擴大到整章跨日撰寫，「僅在當次對話靠提示詞動態約束」會遇到哪些重開視窗忘記規則或權限無法強制鎖死的痛點？（這些痛點正是第十一章引入「宣告設定」與「程式管理」的原因。）
=======
> **活動時間：** 25 分鐘
> **活動目標：** 依序演練 3.3–3.4 節完整流程——透過 `.agents/skills/research_team_orchestrator/SKILL.md` 定義的 **Skill 機制**（讓 Antigravity 主代理自動載入標準化七步 SOP、範本資源與治理守則，而無須手動重打冗長規則），由同學以 PI 身分複製以下各步驟提示詞，引導 Agent 完成 `02_notes/research_team_blueprint.md` 建置填寫、執行 `validate` 體檢，並在 Antigravity 2.0 中以**動態派工**完成一次最小可行的「實證檢索員 $\rightarrow$ 隔離稽核員」雙代理交接試跑。
>
> 1. **盤點、初始化與填寫藍圖（觸發 `SKILL.md` 第 1–5 步）：**
>    本步驟利用 `.agents/skills/research_team_orchestrator/SKILL.md` 的標準工作流程機制，讓 Agent 自動依序執行資產盤點（`check-inputs`）、產生起始架構（`init`，若課前尚未執行），並讀取 `PROJECT.md` 與參照 `resources/team_blueprint_template.md`、`examples/sample_team_blueprint.md` 協助你客製化填寫四位角色邊界與交接契約。請在 Antigravity 2.0 對話框複製貼上以下提示詞，產出後由你依 3.3 節原則審閱確認：
>    > 請啟用 `research-team-orchestrator` Skill（依 `.agents/skills/research_team_orchestrator/SKILL.md` 第 1–5 步與 `examples/sample_team_blueprint.md` 示範），依序幫我完成以下步驟：
>    > 1. **盤點前置資產：** 執行 `team_blueprint_tool.py check-inputs`，確認工作區研究檔案是否齊備。
>    > 2. **建立藍圖起始檔：** 若 `02_notes/research_team_blueprint.md` 尚未建立，執行 `team_blueprint_tool.py init` 產生起始架構。
>    > 3. **客製化填寫藍圖：** 讀取 `PROJECT.md`，填寫四位角色的權限分工、檔案交接規則、兩道人類審查閘門（HITL）與第 4 節試跑計畫（每位角色寫入的檔案不能重疊，並清除所有「請填入」提示字）。
>    > 4. **簡報待我核可：** 完成後先向我說明設計重點，等我確認後再進行驗證。
> 2. **執行 Schema 與治理驗證（觸發 `SKILL.md` 第 6 步）：**
>    同樣透過 `SKILL.md` 第六步規範，交由 Agent 呼叫 `team_blueprint_tool.py validate` 檢查 YAML Frontmatter（7 個必備欄位）、四大標準章節標題，以及 `禁止`、`唯讀`、`HITL`、`隔離` 等治理關鍵字；若發現缺漏，Agent 可直接協助補齊並覆檢至通過 `[PASS]`（同學亦可自行在終端機執行該指令複驗）。請複製貼上以下提示詞：
>    > 我已確認 `02_notes/research_team_blueprint.md` 的團隊設計，請依 `.agents/skills/research_team_orchestrator/SKILL.md` 第 6 步幫我完成驗證：
>    > 1. **執行合規檢查：** 執行 `python .agents/skills/research_team_orchestrator/scripts/team_blueprint_tool.py validate 02_notes/research_team_blueprint.md`。
>    > 2. **修正缺漏項目：** 若檢查未通過，依據錯誤訊息補齊缺漏欄位、治理關鍵字或清除殘留的「請填入」佔位字。
>    > 3. **重新驗證通過：** 修正後再次執行 `validate`，直到終端機回傳 `[PASS]` 並向我回報結果。
> 3. **啟動動態派工雙代理隔離測試（觸發 `SKILL.md` 第 7 步）：**
>    依循 `SKILL.md` 第七步的最小可行雙代理試跑機制，並以通過驗證的 `02_notes/research_team_blueprint.md` 作為主協調代理動態派工（`define_subagent`／`invoke_subagent`）的單一事實來源。請將下方題目替換為你論文第二章的 **1 個小節主題**，複製貼上以下提示詞：
>    > 請依 `.agents/skills/research_team_orchestrator/SKILL.md` 第 7 步與 `02_notes/research_team_blueprint.md`、`PROJECT.md` 的規範擔任協調總監，針對我論文第二章的小節主題「【請填入你的小節主題】」，依序完成以下隔離雙代理試跑：
>    > 1. **派出實證檢索員：** 建立並派出一個獨立上下文的「實證檢索員 Subagent」，呼叫 `search_paper_chunks` 整理 3 筆帶頁碼錨點的證據，寫入 `03_drafts/_evidence_list.md`。
>    > 2. **人類審查暫停（HITL Gate 1）：** 檢索完成後先暫停並向我簡報，等我確認證據清單後再繼續。
>    > 3. **派出隔離稽核員：** 取得我核可後，再派出另一個完全隔離上下文的「事實稽核員 Subagent」，獨立反查該份實證證據清單是否與原文完全一致，並將查核結果寫入 `03_drafts/_audit_report.md`。
> 4. **觀察與部署反思：** 觀察兩位子代理在獨立視窗中的回報內容並記錄於 `04_research_data/diaries/`；思考如果把這套試跑直接拿來進行整章論文的跨日寫作與審查，「只在當次對話用提示詞約束」會遇到哪些不夠安全或重複下指令的不便？（這些痛點正是第十一章引入「宣告設定」與「程式管理」的原因。）
>>>>>>> Stashed changes

```text
老師的提醒：
在操作 Antigravity 2.0 進行多代理協作時，請務必盯緊一個原則：
「角色隔離」永遠比「語氣扮演」重要一百倍！
如果你只是在同一個對話框裡寫：「請先幫我寫好這一小節草稿，然
後在同一段對話裡自己檢查證據有沒有引錯」，模型極容易順著上文
的推論語氣幫自己圓場。只有當你明確要求主對話派出「獨立上下
文的 Subagent」（或開立一個全新的乾淨視窗貼入草稿請它重新呼
叫 search_paper_chunks），讓事實稽核員完全看不到撰稿員的思考
過程與辯解藉口時，多代理架構的防錯威力才會真正爆發出來！

```

---

## 本週小結與後續章節展望

在本章（第十講）中，我們正式跨越了單一對話視窗的能力邊界，進入了 **Multi-Agent 多代理協作與學術團隊設計** 的全新視野。我們從實務寫作痛點出發，剖析了單代理在長程任務中遭遇上下文稀釋、工具注意力競爭與同源確認偏誤的三重天花板；接著掌握了順序流水線、協調者派工、平行分片綜整與對抗辯論四大協作拓撲，並從 *SciAgents*、*The AI Scientist*、*Agent Laboratory*、*AI Co-Scientist* 與 *PaperOrchestra* 五套前沿科研系統提煉核心設計智慧，釐清「全自動代勞」與「PI 主導人機共駕」的跨學科適配界線。

在實作層面，我們部署了專屬的 `research_team_orchestrator` Skill 與 `team_blueprint_tool.py` 驗證工具，為個人論文工作區設計出包含協調大綱總監、實證檢索員、學術撰稿員與事實稽核員的四代理團隊藍圖（`02_notes/research_team_blueprint.md`），並運用 Antigravity 2.0 最易上手的**動態派工（`define_subagent` / `invoke_subagent`）**搭配結構化 Markdown 工件交接與多道人類審查閘門，完成單節「大綱規劃 $\rightarrow$ 實證檢索與補證 $\rightarrow$ 初稿撰寫與人審調整 $\rightarrow$ 隔離事實稽核」完整動態派工演練。

在下一章（第十一章《多代理對抗式同儕審查與研究初稿合成》）中，我們將把這支團隊從「單次入門試跑」升級至「生產級多輪審查與初稿合成」：我們將系統比較 **Subagent 三種部署方式（動態派工、`.agents/agents/*.md` 宣告設定、`run_workflow` 程式管理）的優缺點**，掌握 Antigravity 原生模式（`/swarm`、`/teamwork`、`/boost`）的任務選型準則，驅動三路對抗審查委員會進行有界收斂修訂，並建立嚴格的 AI 協作揭露規範，最終合成具備嚴謹事實錨定、準備好迎接指導教授與口試委員檢驗的學位論文正式草稿章節。

---

## 附錄：本章學理基礎與參考文獻（References）

本章所介紹之科研多代理架構、角色分工拓撲、自動化論文撰寫框架與科學發現自主光譜，其原始學術出處與研究論文如下（均採 APA 第七版格式編排，對應檔案已收錄於本專案 `01_papers/raw_pdf/`）：

- **Baek, J., Jauhar, S. K., Cucerzan, S., & Hwang, S. J. (2025).** ResearchAgent: Iterative research idea generation over scientific literature with large language models. In *Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 6709–6738). Association for Computational Linguistics.
- **Ghafarollahi, A., & Buehler, M. J. (2024).** SciAgents: Automating scientific discovery through bioinspired multi-agent intelligent graph reasoning. *Advanced Materials*, *36*(50), 2413523.
- **Gottweis, J., Weng, W.-H., Daryin, A., Tu, T., Palepu, A., Sirkovic, P., Myaskovsky, A., Weissenberger, F., Rong, K., Tanno, R., Saab, K., ... & Natarajan, V. (2026).** *Accelerating scientific discovery with Co-Scientist*. Google Cloud AI Research & Google DeepMind.
- **Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2026).** Towards end-to-end automation of AI research (The AI Scientist). *Nature*. https://doi.org/10.1038/s41586-026-10265-5
- **Schmidgall, S., Su, Y., Wang, Z., Sun, X., Wu, J., Yu, X., Liu, J., Moor, M., Liu, Z., & Barsoum, E. (2025).** Agent Laboratory: Using LLM agents as research assistants. *arXiv preprint arXiv:2501.04227*.
- **Song, Y., Song, Y., Pfister, T., & Yoon, J. (2026).** PaperOrchestra: A multi-agent framework for automated AI research paper writing. *Google Research*.
- **Yamada, Y., Lange, R. T., Lu, C., Hu, S., Lu, C., Foerster, J., Clune, J., & Ha, D. (2025).** *The AI Scientist-v2: Workshop-level automated scientific discovery via agentic tree search*. Sakana AI.
- **Zheng, T., Deng, Z., Tsang, H. T., Wang, W., Bai, J., Wang, Z., & Song, Y. (2025).** From automation to autonomy: A survey on large language models in scientific discovery. In *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025)* (pp. 17733–17750). Association for Computational Linguistics.
