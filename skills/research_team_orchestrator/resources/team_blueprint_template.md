---
type: research_team_blueprint
blueprint_version: "1.0"
project_title: "請填入與根目錄 PROJECT.md 一致之論文工作題目"
topology_pattern: "Orchestrator-Worker + Sequential Pipeline + Adversarial Audit"
agent_count: 4
hitl_gates: 2
created_date: "YYYY-MM-DD"
---

# 研究團隊多代理協作設計藍圖（Research Team Blueprint）

> **規格對齊聲明：** 本藍圖嚴格對應根目錄唯一生效之 `PROJECT.md`，作為 Antigravity 2.0 主協調代理進行對話內動態派工（`define_subagent` / `invoke_subagent`）之單一事實來源（Single Source of Truth）。

---

## 1. 團隊總覽與協作拓撲選型

- **要克服的單代理極限：**
  1. **上下文稀釋與中段遺忘：** 請填入本論文在長程文獻綜述撰寫時容易遺忘的研究問題或引註紀律。
  2. **工具注意力競爭：** 避免撰稿流暢度優先壓過反覆呼叫 `search_paper_chunks` 核對原文的查證紀律。
  3. **同源確認偏誤：** 透過撰稿與稽核上下文隔離，杜絕「自寫自審」的自我合理化盲點。
- **採行之混合拓撲模式：**
  - 請填入採行之混合拓撲說明（例如：以協調者派工為主幹，單節撰寫採「大綱 $\rightarrow$ 檢索 $\rightarrow$ 撰稿 $\rightarrow$ 隔離稽核」順序流水線，遇缺證時觸發補證迴圈）。
- **唯讀前置研究資產清單（嚴禁任何 AI 代理修改）：**
  - `PROJECT.md`（研究題目、RQs 與文獻納排標準）
  - `01_papers/vector_index.json` 與 `01_papers/extracted_text/`（**唯讀**原始論文語料）
  - `02_notes/cards/`、`02_notes/literature_matrix.md`、`02_notes/research_gap_statement.md`、`02_notes/topic_landscape.md`

---

## 2. 角色名冊與最小權限邊界表

> **治理原則：** 下表定義 4 位專責 AI 代理（人類 PI 為最高決策者，不計入 `agent_count`）。四位代理之「允許寫入路徑」**必須嚴格互斥**，且所有代理對 `01_papers/` 一律維持**唯讀**。

| 角色定位 | 核心任務職責 | 授權工具與可讀路徑 | 允許寫入路徑（嚴格互斥） | 明確禁止事項（紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **人類總主持人 (PI)** | 決定研究主張、核定大綱與證據清單、審修草稿並裁決稽核報告 | 全工作區完整控制權 | `PROJECT.md` 與所有正式定稿 | 不將研究價值判斷與理論取捨完全外包給 AI |
| **角色 A：協調與大綱總監** | 請填入大綱拆解職責（解析 `PROJECT.md` 與 `02_notes/`，規劃小節主題句與查詢詞組） | **唯讀** `PROJECT.md` 與 `02_notes/` | `03_drafts/_outline_plan.md` | **禁止**自行撰寫正式章節正文；**禁止**跳過 HITL 審查 |
| **角色 B：實證檢索員** | 請填入證據萃取職責（呼叫 `search_paper_chunks`，依論點／對比軸線分組產出帶頁碼／區塊錨點清單並診斷證據缺口） | `search_paper_chunks`；**唯讀** `_outline_plan.md`、`02_notes/cards/`、`01_papers/` | `03_drafts/_evidence_list.md` | **禁止**更動 `01_papers/`；**禁止**輸出未附原文出處之推論 |
| **角色 C：學術撰稿員** | 請填入撰稿職責（參照概念中心對映矩陣、嚴守反逐條列舉規則，同句整合複數文獻並以轉折語比較差異，落實 APA 第七版與 `[EV-XX]` 雙重標註） | **唯讀** `03_drafts/_outline_plan.md`、`03_drafts/_evidence_list.md` 與 `02_notes/literature_matrix.md`（第二層概念矩陣；不授權檢索工具） | `03_drafts/02_literature_review_draft.md` | **禁止**讀取 `01_papers/` 或憑常識補寫清單以外數據；**禁止**照 `[EV-XX]` 編號逐條列舉成流水帳；**禁止**修改證據清單 |
| **角色 D：事實稽核員** | 請填入隔離稽核職責（於全新隔離上下文逐句反查草稿與原文，標註四態事實標籤；若仍有逐條列舉情形則標記 `[流水帳風險]`） | `search_paper_chunks`；**唯讀** `03_drafts/` 與 `01_papers/` | `03_drafts/_audit_report.md` | **禁止**讀取撰稿過程對話紀錄（維持上下文**隔離**）；**禁止**擅自覆寫正文草稿 |

---

## 3. 結構化交接契約與人類審查閘門

### 3.1 共享工作區交接工件規範
1. **寫作大綱計畫（`03_drafts/_outline_plan.md`）：** 記載對應 RQs、概念中心主題句、共識／張力／微差軸線與英文檢索詞組。
2. **依論點／對比軸線分組之實證證據清單（`03_drafts/_evidence_list.md`）：** 採「論點／對比軸線」分組（共識群組、張力對比組、情境微差／邊界），每筆條目保留 `[EV-01]`、`[EV-02]` 編號，強制包含 APA 文內引註與書目、來源檔名、頁碼／區塊錨點、英文原文關鍵句與繁中摘要；若證據薄弱須標註補證缺口。
3. **標註錨點之章節草稿（`03_drafts/02_literature_review_draft.md`）：** 採反逐條列舉與概念中心寫法（同句群組引註＋轉折語比較差異），每項實證主張句尾須雙重標註 APA 引註與 `[EV-XX]` 編號；定稿後再以 `scripts/remove_ev_tags.py` 移除 `[EV-XX]`。
4. **獨立事實稽核報告（`03_drafts/_audit_report.md`）：** 逐句標註 `[通過]`、`[證據不足]`、`[疑似錯引]`、`[推論過度]` 及原文比對依據與修正建議；若偵測到草稿仍按 `[EV-XX]` 逐條列舉，須標記 `[流水帳風險]`。

### 3.2 強制人類審查閘門（HITL Gates）與審查調整節點
- **HITL Gate 1（大綱與證據核可＋缺證補證迴圈）：**
  - 請填入大綱審查與證據充分度確認條件；若實證檢索員回報論點證據薄弱，必須暫停提示 PI 補齊文獻並更新索引後重檢。
- **草稿審查與人工調整節點（Draft Review & Human Revision）：**
  - 撰稿員產出 `03_drafts/02_literature_review_draft.md` 後暫停，由 PI 親自審閱並調整語氣、論證轉折與學術聲腔，再交付事實稽核。
- **HITL Gate 2（稽核衝突終局裁決）：**
  - 請填入事實稽核員輸出 `03_drafts/_audit_report.md` 後之 PI 裁決標準（如所有 `[疑似錯引]` 歸零、界定外推語氣與納排例外處理）。

---

## 4. Antigravity 2.0 派工與隔離驗證試跑計畫

- **派工模式：** 本階段採用 Antigravity 2.0 對話內**動態派工**（`define_subagent` / `invoke_subagent`），以本藍圖為單一事實來源。
- **最小可行試跑範圍（Pilot Scope）：** 請填入鎖定之第二章單一小節標題（例如：`2.1 ...`）。
- **隔離驗證與驗收指標：**
  1. **寫入隔離驗收：** 四位代理僅各自寫入對應工件，未發生越權覆寫或修改 `01_papers/`。
  2. **上下文隔離驗收：** 事實稽核員在**隔離**上下文中獨立呼叫 `search_paper_chunks` 反查原文，且未接觸撰稿員內部推論對話。
  3. **人機共駕紀錄：** 將試跑觀察與人工調整／稽核發現記錄於 `04_research_data/diaries/`。
