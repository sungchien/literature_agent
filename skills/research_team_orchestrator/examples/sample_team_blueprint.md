---
type: research_team_blueprint
blueprint_version: "1.0"
project_title: "導入 AI Agent 於碩士論文文獻探討之教學實踐研究：研究生認知轉變與研究歷程之行動探索"
topology_pattern: "Orchestrator-Worker + Sequential Pipeline + Adversarial Audit"
agent_count: 4
hitl_gates: 2
created_date: "2026-12-10"
---

# 研究團隊多代理協作設計藍圖（示範範例）

> **規格對齊聲明：** 本藍圖嚴格對應根目錄唯一生效之 `PROJECT.md`，作為 Antigravity 2.0 主協調代理進行對話內動態派工（`define_subagent` / `invoke_subagent`）之單一事實來源（Single Source of Truth）。

---

## 1. 團隊總覽與協作拓撲選型

- **要克服的單代理極限：**
  1. **上下文稀釋與中段遺忘：** 避免單一對話框在處理多篇教育科技與 AI Agent 英文文獻時，於撰稿後半段遺忘 `PROJECT.md` 之 RQ1–RQ3 邊界與 2022–2026 實證納排標準。
  2. **工具注意力競爭：** 透過職責解耦，防止模型為了生成流暢中文敘事而跳過 `search_paper_chunks` 原文查證步驟。
  3. **同源確認偏誤：** 藉由「撰稿員」與「事實稽核員」之嚴格上下文隔離，消除單一代理自寫自審的自我合理化盲點。
- **採行之混合拓撲模式：**
  - 以**協調者派工（Orchestrator-Worker）**為主幹，單一小節寫作採**順序流水線（Sequential Pipeline）**：協調大綱 $\rightarrow$ 人類審查 $\rightarrow$ 實證檢索（缺證時觸發人類補證迴圈）$\rightarrow$ 隔離撰稿 $\rightarrow$ 人類審修 $\rightarrow$ **對抗式隔離事實稽核（Adversarial Audit）**。
- **唯讀前置研究資產清單（嚴禁任何 AI 代理修改）：**
  - `PROJECT.md`（研究題目、RQ1–RQ3 與 SSCI/SCI 實證文獻納排標準）
  - `01_papers/vector_index.json` 與 `01_papers/extracted_text/`（**唯讀**原始論文語料庫）
  - `02_notes/cards/`、`02_notes/literature_matrix.md`、`02_notes/research_gap_statement.md`、`02_notes/topic_landscape.md`

---

## 2. 角色名冊與最小權限邊界表

> **治理原則：** 下表定義 4 位專責 AI 代理（人類 PI 為最高決策者，不計入 `agent_count`）。四位代理之「允許寫入路徑」**嚴格互斥**，且所有代理對 `01_papers/` 一律維持**唯讀**。

| 角色定位 | 核心任務職責 | 授權工具與可讀路徑 | 允許寫入路徑（嚴格互斥） | 明確禁止事項（紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **人類總主持人 (PI)** | 核定大綱與證據清單、決定是否補齊文獻、親手調整草稿聲腔與裁決稽核報告 | 全工作區完整控制權 | `PROJECT.md` 與所有正式定稿 | 不將研究價值判斷、文獻納排裁決與學術主體性外包給模型 |
| **角色 A：協調與大綱總監** | 解析 `PROJECT.md` 與 `02_notes/` 既有資產，拆解單節概念中心主題句與英文檢索詞組 | **唯讀** `PROJECT.md` 與 `02_notes/` | `03_drafts/_outline_plan.md` | **禁止**自行撰寫正式章節正文；**禁止**跳過 HITL 審查直接派工檢索 |
| **角色 B：實證檢索員** | 執行中轉英精準檢索，按「論點／對比軸線」分組產出帶頁碼／區塊錨點之證據清單，並診斷證據覆蓋缺口 | `search_paper_chunks`；**唯讀** `_outline_plan.md`、`02_notes/cards/`、`01_papers/` | `03_drafts/_evidence_list.md` | **禁止**更動 `01_papers/`；**禁止**納入純觀點投書為主證據或輸出無原文出處之推論 |
| **角色 C：學術撰稿員** | 參照核定大綱、分組證據清單與概念中心對映矩陣，落實「反逐條列舉」規則（同句群組引註＋轉折語比較差異）及 APA 第七版與 `[EV-XX]` 雙重標註 | **唯讀** `03_drafts/_outline_plan.md`、`03_drafts/_evidence_list.md` 與 `02_notes/literature_matrix.md`（第二層概念矩陣；不授權檢索工具） | `03_drafts/02_literature_review_draft.md` | **禁止**讀取 `01_papers/` 或憑預訓練常識補寫清單以外數據與年份；**禁止**照 `[EV-XX]` 逐條列舉成流水帳；**禁止**修改證據清單 |
| **角色 D：事實稽核員** | 於完全隔離上下文逐句反查草稿與原始論文段落，標註四態事實標籤；若草稿仍有逐條列舉情形則標記 `[流水帳風險]` | `search_paper_chunks`；**唯讀** `03_drafts/` 與 `01_papers/` | `03_drafts/_audit_report.md` | **禁止**讀取撰稿過程對話紀錄（維持上下文**隔離**）；**禁止**直接修改或覆寫正文草稿 |

---

## 3. 結構化交接契約與人類審查閘門

### 3.1 共享工作區交接工件規範
1. **寫作大綱計畫（`03_drafts/_outline_plan.md`）：** 記載對應之 RQ1–RQ3、概念中心主題句（Topic Sentences）、共識／張力／微差軸線及英文查詢詞組。
2. **依論點／對比軸線分組之實證證據清單（`03_drafts/_evidence_list.md`）：** 依小節論點下的「共識群組／張力對比軸線／情境微差」分組編排，每筆條目保留 `[EV-01]`、`[EV-02]` 編號，強制附帶 APA 引註與書目、來源檔名、頁碼／`chunk_id` 錨點、英文原文逐字摘錄及繁中摘要；若證據不足須列出缺口與建議補檢關鍵詞。
3. **標註錨點之章節草稿（`03_drafts/02_literature_review_draft.md`）：** 依反逐條列舉規則整合群組引註與轉折比較，每項實證主張句尾須同時標註 APA 文內引註與對應 `[EV-XX]` 編號；完成審查與 PI 裁決後再以 `scripts/remove_ev_tags.py` 批次移除 `[EV-XX]` 轉為純 APA 定稿。
4. **獨立事實稽核報告（`03_drafts/_audit_report.md`）：** 逐句標註 `[通過]`、`[證據不足]`、`[疑似錯引]` 與 `[推論過度]` 四態標籤，若發現草稿退化為 `[EV-XX]` 逐條列舉則標記 `[流水帳風險]`，附獨立原文比對依據與修正建議。

### 3.2 強制人類審查閘門（HITL Gates）與審查調整節點
- **HITL Gate 1（大綱核定＋證據充分度與補證閘門）：**
  - 大綱寫入 `_outline_plan.md` 後暫停待 PI 核定；檢索員產出 `_evidence_list.md` 時若發現論點證據薄弱，必須暫停並提示 PI 透過 OpenAlex 或 `01_papers/inbox/` 增補文獻及更新索引，經 PI 確認證據充分後方可進入撰稿。
- **草稿審查與人工調整節點（Draft Review & Human Revision）：**
  - 學術撰稿員完成 `03_drafts/02_literature_review_draft.md` 後暫停，由 PI 親自審閱並修改段落轉折與研究聲音後再存檔放行。
- **HITL Gate 2（隔離稽核報告終局裁決）：**
  - 事實稽核員輸出 `03_drafts/_audit_report.md` 後暫停，由 PI 針對所有 `[疑似錯引]`、`[推論過度]` 與納排例外逐項裁決是否修訂、補證或刪除。

---

## 4. Antigravity 2.0 派工與隔離驗證試跑計畫

- **派工模式：** 採 Antigravity 2.0 對話內**動態派工**（`define_subagent` / `invoke_subagent`），以本藍圖為單一事實來源。
- **最小可行試跑範圍（Pilot Scope）：** 鎖定第二章 `2.1 生成式 AI 與自主代理（LLM Agents）導入高等教育文獻探討與自主學習之認知鷹架及關鍵瓶頸`。
- **隔離驗證與驗收指標：**
  1. **寫入隔離驗收：** 四位代理僅各自寫入對應工件，全程未觸碰或改寫 `01_papers/`。
  2. **上下文隔離驗收：** 事實稽核員在完全獨立的**隔離**上下文中重新呼叫 `search_paper_chunks` 反查原文，且確實未讀取撰稿員對話紀錄。
  3. **人機共駕紀錄：** 將試跑流程與人工審查／稽核觀察記錄於 `04_research_data/diaries/`。
