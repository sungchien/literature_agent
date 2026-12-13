---
name: research-team-orchestrator

description: >
  當研究者已完成前期的文獻梳理與研究空白定位，準備進入 03_drafts/ 章節寫作階段，
  需要盤點工作區前置資產、設計「人類 PI＋四位專責 AI 代理」團隊藍圖
  （02_notes/research_team_blueprint.md）、執行 Schema 與治理驗證，並在 Antigravity 2.0 中
  透過對話內動態派工（define_subagent / invoke_subagent）進行單節全流程寫作與隔離稽核演練時，
  請使用本 Skill。

version: "1.0"

author: "AI Agent 課程"

tags:
  - Multi-Agent
  - 多代理協作
  - 團隊藍圖
  - 動態派工
  - 上下文隔離
  - HITL
---

# 學術研究多代理團隊協調與動態派工 Skill (research-team-orchestrator)

## Skill 目的

本 Skill 為第十章〈Multi-Agent 多代理協作與學術團隊設計〉的核心作業模組，旨在協助研究者將單一對話代理升級為「**人類總主持人（Principal Investigator，PI）＋ 四位專責 AI 代理**」的制衡式研究團隊：

1. **角色專責化與最小權限：** 將高風險的文獻寫作拆解為「協調與大綱總監」、「實證檢索員」、「學術撰稿員」與「事實稽核員」，各自具備互斥的寫入路徑，且對 `01_papers/` 原始文獻維持絕對**唯讀**。
2. **上下文隔離（Context Isolation）：** 嚴格切斷撰稿與稽核之間的心智推論共享，使事實稽核員能在全新空白上下文中冷靜反查原文。
3. **結構化工件交接與人機閘門（HITL）：** 透過 `_outline_plan.md`、`_evidence_list.md`（`[EV-XX]`）、`02_literature_review_draft.md` 與 `_audit_report.md` 進行實體檔案交棒，並在關鍵節點強制暫停交由人類 PI 審查、補證與親筆調整。

---

## 支援資源與檔案結構

```text
skills/research_team_orchestrator/
│
├── SKILL.md                              # 核心七步 SOP 與動態派工規範
├── resources/
│   ├── team_blueprint_template.md        # 團隊藍圖空白 Schema 範本
│   └── orchestration_criteria.md         # 拓撲選型、權限互斥與隔離設計準則
├── examples/
│   └── sample_team_blueprint.md          # 通過驗證的四代理研究團隊藍圖示範
└── scripts/
    └── team_blueprint_tool.py            # 前置資產盤點、初始化與合規驗證腳本
```

---

## 何時應使用本 Skill？

當使用者提出下列需求時，Agent 應主動啟用本 Skill：
- 「盤點我工作區的前置研究資產，準備設計論文寫作的多代理團隊」
- 「幫我初始化並客製化填寫 `02_notes/research_team_blueprint.md`」
- 「驗證我的團隊藍圖是否符合 Schema 與治理關鍵字規範」
- 「依團隊藍圖擔任協調總監，針對第二章某一小節進行動態派工寫作與隔離稽核」

---

## 嚴格執行工作流程（七步 SOP）

啟動本 Skill 後，依任務階段執行第 1–6 步（藍圖建置與驗證）或第 7 步（單節四代理動態派工實戰）：

### 第一步：盤點前置研究資產（Pre-flight Input Check）
1. 執行 `@Script(scripts/team_blueprint_tool.py)` 檢查根目錄 `PROJECT.md`、`01_papers/vector_index.json`、`02_notes/` 分析資產及 `03_drafts/` 目錄狀態：
   ```bash
   python skills/research_team_orchestrator/scripts/team_blueprint_tool.py check-inputs
   ```
2. 若核心基底資料（如 `PROJECT.md` 或本機 RAG 索引）缺失，應立即向 PI 回報缺口，避免團隊在無實證基底下空轉。

### 第二步：初始化團隊藍圖起始檔（Blueprint Initialization）
若 `02_notes/research_team_blueprint.md` 尚未建立，執行初始化指令從 `@Resource(resources/team_blueprint_template.md)` 複製起始架構（內建防覆蓋保護；僅於使用者明確要求重建時加 `--force`）：
```bash
python skills/research_team_orchestrator/scripts/team_blueprint_tool.py init
```

### 第三步：讀取唯一生效規格與既有筆記資產（Project Grounding）
1. **嚴格遵守 `AGENTS.md` 鐵律：** 必須先讀取根目錄唯一生效之 `PROJECT.md`，確認論文工作題目、研究對象、核心研究問題（RQs）與文獻納排標準；嚴禁誤讀 `05_project_history/` 舊版規格。
2. 唯讀檢視 `02_notes/` 既有研究資產（`literature_matrix.md`、`research_gap_statement.md`、`topic_landscape.md`、`cards/`）。

### 第四步：客製化填寫四代理團隊藍圖（Blueprint Authoring）
參照 `@Resource(resources/orchestration_criteria.md)` 與 `@Example(examples/sample_team_blueprint.md)`，協助 PI 填寫 `02_notes/research_team_blueprint.md`：
1. **YAML Frontmatter（7 項必備欄位）：** `type`（`research_team_blueprint`）、`blueprint_version`、`project_title`、`topology_pattern`、`agent_count`（固定為 `4`，人類 PI 不計入）、`hitl_gates`（至少 `2`）、`created_date`。
2. **四大標準章節：**
   - `## 1. 團隊總覽與協作拓撲選型`
   - `## 2. 角色名冊與最小權限邊界表`
   - `## 3. 結構化交接契約與人類審查閘門`
   - `## 4. Antigravity 2.0 派工與隔離驗證試跑計畫`
3. **填寫鐵律：** 四位角色的「允許寫入路徑」必須**嚴格互斥**；對 `01_papers/` 一律標註為**唯讀**；內文必須明確寫出「`唯讀`」、「`禁止`」、「`HITL`」與「`隔離`」機制，並清除所有「請填入」佔位提示。

### 第五步：簡報設計重點待 PI 核可（Pre-Validation Review）
寫入或更新 `02_notes/research_team_blueprint.md` 後，先向人類 PI 簡報團隊拓撲、角色權限互斥設計與 HITL 審查節點，待 PI 確認後進入驗證。

### 第六步：執行 Schema 與治理合規驗證（Blueprint Validation）
執行驗證腳本檢查格式、章節標題、權限互斥與治理關鍵字；若未通過，依錯誤提示修正並覆檢，直到終端機回傳 `[PASS]`：
```bash
python skills/research_team_orchestrator/scripts/team_blueprint_tool.py validate 02_notes/research_team_blueprint.md
```

### 第七步：單節四代理動態派工全流程試跑（Dynamic Delegation Loop）
確認 `02_notes/research_team_blueprint.md` 已通過 `[PASS]` 並取得 PI 指定第二章某一小節標題後，由主代理依據藍圖規範透過 Antigravity 2.0 **動態派工（`define_subagent`／`invoke_subagent`）**，嚴格依序串接以下閉環流程：

1. **協調與大綱總監規劃 $\rightarrow$ 人類審查：**
   - 依 `PROJECT.md` 與 `02_notes/` 既有資產規劃本小節之定位、概念中心段落主題句、共識／張力／微差論證軸線與英文檢索關鍵詞組，寫入 `03_drafts/_outline_plan.md`（若由獨立 Subagent 執行亦須嚴守相同唯讀邊界，禁止撰寫正式正文）。
   - **HITL 暫停點 1（大綱審查）：** 寫入完成後立即暫停並簡報大綱重點，待人類 PI 審查確認大綱與研究問題對齊後，始得進入檢索階段。
2. **實證檢索員查證（證據薄弱時提示人類增補文獻）：**
   - 使用 `define_subagent`／`invoke_subagent` 派出**獨立上下文**之「實證檢索員 Subagent」，限定唯讀核定大綱與 `02_notes/cards/`（及 `01_papers/` 唯讀資源），呼叫 `search_paper_chunks` 查證本小節所需實證證據（若 MCP 向量檢索環境異常，應如實回報並經 PI 核准後採唯讀 `01_papers/extracted_text/` 或 `vector_index.json` 核對，嚴禁編造引文）。
   - 將查證結果依「**論點／對比軸線**」分組（於各小節論點下區分為「**學術共識群組（Consensus）**」、「**跨篇爭端／對比軸線（Tension & Contrast）**」與「**情境微差／外推邊界（Nuance & Boundary）**」，而非僅按文獻篇名線性平鋪），每筆證據保留 `[EV-01]`、`[EV-02]` 流水號格式（含 APA 文內引註、完整 APA 書目、來源檔名、頁碼／區塊錨點、英文原文關鍵句與繁中實證摘要）寫入 `03_drafts/_evidence_list.md`。
   - **證據薄弱補證迴圈：** 檢索員必須逐項評估大綱論點之證據覆蓋度；若發現關鍵論點缺乏直接實證文獻、命中段落不足或僅餘純觀點文獻，**必須立即暫停並明確列出證據缺口與建議增補的英文關鍵詞／文獻方向，提示人類 PI 增補文獻**（可透過 OpenAlex 檢索或 `01_papers/inbox/` 匯入更新索引）並重新查證，直到證據充分並經 PI 核可放行。
3. **學術撰稿員起草 $\rightarrow$ 人類審查調整：**
   - 確認 `_evidence_list.md` 證據充分後，派出**獨立上下文**之「學術撰稿員 Subagent」，設定最小權限（關閉檢索工具，僅唯讀 `03_drafts/_outline_plan.md`、`03_drafts/_evidence_list.md` 與 `02_notes/literature_matrix.md` 中之「第二層：概念中心與研究問題對映矩陣」，嚴禁讀取 `01_papers/`），嚴格採概念中心綜整與 APA 第七版格式撰寫本小節正文至 `03_drafts/02_literature_review_draft.md`（每項實證主張句尾須**雙重標註 APA 引註與 `[EV-XX]`**，嚴禁補寫清單以外的數據或文獻）。
   - **「反逐條列舉」寫作鐵律：** 撰稿員**嚴禁**照 `_evidence_list.md` 的 `[EV-01]` $\rightarrow$ `[EV-02]` $\rightarrow$ `[EV-03]` 編號順序寫成「一條一句／一人一段」流水帳；必須運用「概念中心與研究問題對映矩陣」之構面邏輯，**將支持同一論點的複數文獻整合在同一句內進行群組引註**（如 `(Author A, 2024; Author B, 2025)[EV-01][EV-02]`），並**主動運用轉折語**（如「然而」、「相較之下」、「進一步而言」、「儘管……，惟……」等）直接比較不同文獻的樣本、方法或結論差異。
   - **HITL 暫停點 2（草稿審查與人工調整）：** 初稿完成後立即暫停，交由人類 PI 親自打開 `03_drafts/02_literature_review_draft.md` 審閱論述邏輯並動手調整修改，待 PI 存檔並通知放行後再進入最終稽核。
4. **隔離事實稽核員查驗引用與流水帳風險（定稿後批次移除 `[EV-XX]`）：**
   - 取得 PI 調整完畢之通知後，派出**完全隔離上下文**之「事實稽核員 Subagent」（**嚴禁繼承大綱、檢索或撰稿階段之對話脈絡**），直接讀取調整後之 `03_drafts/02_literature_review_draft.md` 與 `03_drafts/_evidence_list.md`。
   - 獨立呼叫 `search_paper_chunks` 反查原始論文分塊，逐句檢驗草稿中的統計數值、樣本範圍、一手／二手引文主體與推論邊界是否引用恰當（特別留意人工調整後是否出現無錨點句子）；同時檢查草稿是否仍出現依 `[EV-XX]` 編號順序逐條列舉、「一篇一句」缺少跨篇對話的情形。
   - 輸出包含四態事實判定（`[通過]`、`[證據不足]`、`[疑似錯引]`、`[推論過度]`）、結構警示標籤（若仍有逐條列舉情形，**必須標記 `[流水帳風險]`** 並建議合併群組引註與轉折比較）、原文比對依據與 **HITL 終局裁決待辦事項**之報告至 `03_drafts/_audit_report.md`（嚴禁稽核員擅自修改草稿正文）。
   - **定稿清理：** 待全部審查修訂與 PI 終局裁決完成後，於終端機執行 `python scripts/remove_ev_tags.py 03_drafts/02_literature_review_draft.md` 批次移除暫時性 `[EV-XX]` 錨點，輸出純 APA 第七版格式之潔淨定稿版。

---

## 嚴格執行紀律（Governance Rules）

1. **`01_papers/` 絕對唯讀保護：** 任何角色與子代理嚴禁修改、刪除或覆寫 `01_papers/raw_pdf/`、`01_papers/extracted_text/` 與 `01_papers/vector_index.json`。
2. **禁止無證據捏造與跳過稽核：** 嚴禁未經實讀原文即生成作者、年份、頁碼或統計數值；嚴禁在同一對話脈絡中「自寫自審」充當隔離稽核。
3. **寫入路徑嚴格互斥：** 協調大綱（`_outline_plan.md`）、實證清單（`_evidence_list.md`）、章節草稿（`02_literature_review_draft.md`）與稽核報告（`_audit_report.md`）必須由對應專責角色單獨寫入，不得越權覆寫他人產物。
4. **PI 最終主權：** AI 代理僅提供大綱建議、證據萃取、初稿起草與稽核診斷；所有納排邊界、補證決策、文句定調與終局修訂裁決權一律屬於人類研究者（PI）。
