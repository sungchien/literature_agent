# 第二章〈文獻探討〉2.1 節結構化寫作大綱（_outline_plan）

> **文件定位：** 本大綱由「角色 A：協調與大綱總監」依據現行唯一生效規格書 `PROJECT.md`（v0.1）及 `02_notes/topic_landscape.md`（全庫 28 篇論文、659 個有效區塊之 BERTopic 主題建模與語意網路分析報告）編製。
> **工作區現況備註：** 由於 `02_notes/` 目前尚未建立 `literature_matrix.md` 與 `research_gap_statement.md`，本大綱之文獻脈絡與結構洞診斷嚴格錨定於 `topic_landscape.md` 既有實證盤點結果，待通過 HITL Gate 1 後交由「角色 B：實證檢索員」進行區塊級實證檢證與補足。

---

## 1. 本節標題、對應研究問題（RQs）與寫作定位

- **建議節標題：** **2.1 生成式 AI 與自主代理（LLM Agents）導入高等教育文獻探討與自主學習之認知鷹架及關鍵瓶頸**
- **對應核心研究問題（錨定 `PROJECT.md` 第 3 節）：**
  - **RQ1（教學設計與鷹架）：** 在碩士班文獻探討教學中，如何建構以 AI Agent 為核心的漸進式引導架構，以支援不同研究主題學生的文獻梳理？
  - **RQ2（認知轉變與歷程）：** 研究生在導入 AI Agent 輔助文獻探討的過程中，其研究動機、檢索策略與認知負荷（Cognitive Load）呈現何種轉變歷程？
  - **RQ3（人機協作瓶頸）：** 學生在與 Agent 協作產出文獻探討時，最常遭遇的質性障礙為何？（如幻覺識別困難、批判反思不足、過度依賴等）
- **本節寫作定位（在第二章中的角色）：**
  作為第二章〈文獻探討〉的開篇奠基小節（2.1 節），本節採用 **Webster & Watson (2002) 概念中心綜整（Concept-Centric Synthesis）** 取徑，旨在完成三項任務：
  1. 描繪生成式 AI 從對話式工具（Chatbots）邁向自主研究代理（LLM Agents）與文獻自動化（SLR Automation）之演進光譜；
  2. 揭示研究生在缺乏結構化鷹架下使用純 LLM 進行文獻探索時的認知機制與負荷轉變；
  3. 剖析人機協作產出文獻探討時之技術性與認識論障礙，進而透過跨主題「結構洞（Structural Holes）」精準定位本研究行動探索的學理切入點。

---

## 2. 概念中心段落規劃（3 個核心論證段落）

### 段落一：從表層篩選到結構化漸進鷹架——AI Agent 與文獻探討自動化的典範斷裂（對應 **RQ1**｜整合 `Topic 0`, `Topic 1`, `Topic 2`, `Topic 3`）

- **概念中心主題句（Topic Sentence）：**
  生成式 AI 導入高等教育文獻探討正經歷從「單輪對話式聊天機器人」向「具備規劃、外部工具調用與記憶機制之自主代理人（LLM Agents）」的典範轉移，然而既有文獻自動化工具與教學設計仍普遍停留在表層篩選階段，尚未形成支援研究生跨篇概念綜整的漸進式認知鷹架。
- **論證軸線：**
  - **學界共識（Consensus）：**
    - `Topic 0`（佔全庫 45.4%）與 `Topic 1`（24.4%）呈高度連通（67 條跨篇橋樑邊），顯示教育與計算機社群皆肯定生成式 AI（如 `2024_Akpan`、`2023_Wu`）與 NLP／SLR 自動化工具（如 `2024_Ofori-Boateng`）能有效提升文獻檢索與初步學習支援效率。
    - `Topic 2` 綜述（如 `2024_Chowa`、`2024_Luo`）已系統性確立 LLM Agent 之三大核心典範——外部工具調用（Tool Use）、檢索增強規劃（Retrieval-based Planning）與回饋驅動學習。
  - **理論張力與微差（Tension & Nuance）：**
    - 依據 `2024_Atkinson` 與 `2024_Bolaños` 之主題內共識橋樑（$\text{Cosine} = 0.8888$），現有 SLR 自動化工具過度集中於「檢索與標題摘要二元篩選（Screening）」，但在研究生撰寫論文第二章最關鍵的後半段「跨篇概念綜整與質性抽象化（Synthesis & Abstraction）」則嚴重匱乏。
    - 同時，`2024_Chowa` 指出現行任務無關（Task-agnostic）之通用 Agent 框架在特定深層學術任務上仍具明顯局限。
  - **結構洞連結（Structural Hole Linkage）：**
    - 對應 `topic_landscape.md` 識別之兩大顯著結構洞——`Topic 0 ↔ Topic 3`（僅 9 條跨篇邊）與 `Topic 1 ↔ Topic 2`（僅 16 條跨篇邊）：教育實踐鮮少導入無監督主題建模（BERTopic）協助學生建立跨篇文獻心智圖，而 SLR 自動化亦尚未充分整合具備本地檔案檢索與反身檢證的 Agentic Workflow（僅 `2024_Atkinson`、`2026_Kok-Shun_Agentopic` 與 `2024_de_Melo` 等少數橋樑展開初步探索）。此雙重斷裂直接支撐本研究設計「漸進式 AI Agent 文獻梳理鷹架」（RQ1）的教學必要性。

---

### 段落二：探索迷航、認知負荷與人機共享調節——研究生使用 AI 輔助梳理之認知轉變歷程（對應 **RQ2**｜整合 `Topic 0`, `Topic 3`）

- **概念中心主題句（Topic Sentence）：**
  將生成式 AI 引入研究生文獻探討歷程並不必然自動降低認知負荷；若缺乏前置知識結構錨定，開放式人機對話反而容易誘發研究初期的「探索迷航」，凸顯以人機共享調節（SSRL）引導檢索策略與認知轉變之關鍵性。
- **論證軸線：**
  - **學界共識（Consensus）：**
    - 高等教育實證研究普遍關注生成式 AI 對學生學習成效、動機與自我調節的影響（如 `2023_Wu` 針對 AI 聊天機器人學習成效之後設分析、`2024_Kulkarni` 探討 LLM 重塑學者知識生產流程），且 `2024_Sharma` 進一步提出「自我調節與人機共享調節（Self-regulation and Shared Regulation, SSRL）」作為檢視人機協作學習調節機制的理論核心。
  - **理論張力與微差（Tension & Nuance）：**
    - `2024_Li_Improving_the_TENOR_of_Labeling_Re` 與 `2025_Li_Large_Language_Models_Struggle_to_D` 在極高語意相似度下（$\text{Cosine} = 0.9055$）揭示了關鍵實證反差：純粹將大量未標記文獻交予 LLM 進行開放式探索而缺乏主題結構錨定時，使用者在初期探索階段會出現高達 **38% 的「不知如何提問（I don't know）」認知迷航**；相較之下，結合預訓練向量聚類、資訊熵主動學習選樣與視覺化人機協同（Human-in-the-Loop）介面，方能支援人類研究者的高階推理需求（$\text{Cosine} = 0.8800$ 共識橋樑亦指出自動評估指標 NPMI/ARI 無法取代人類詮釋）。
  - **結構洞連結（Structural Hole Linkage）：**
    - 對應 `Topic 0 ↔ Topic 2`（46 條邊，雖具概念討論但缺乏針對碩士論文寫作之實證介入）與 `Topic 0 ↔ Topic 3` 之斷裂：既有研究多停留在單次問答式 Chatbot 的整體成效比較，缺乏針對**碩士研究生在學位論文撰寫歷程中**，從「高外在認知負荷與無從提問」轉向「結構化檢索策略與主動調節動機」的動態歷程探究（RQ2）。

---

### 段落三：幻覺、討好傾向與過度依賴——研究生與 AI Agent 協作產出之質性與認識論障礙（對應 **RQ3**｜整合 `Topic 0`, `Topic 2`, `Topic 4`）

- **概念中心主題句（Topic Sentence）：**
  儘管生成式 AI 能顯著提升學術寫作文本的流暢度，但其底層訓練機制所衍生的模型討好傾向（Sycophancy）、知識幻覺與表層化認知卸載，使研究生在人機協作過程中面臨批判反思不足與真實學術判斷力弱化的深層障礙。
- **論證軸線：**
  - **學界共識（Consensus）：**
    - `Topic 0` 多篇核心文獻（如 `2024_Yan`、`2024_Giannakos`、`2023_Tlili`、`2024_Kulkarni`）共同指出，學生在使用生成式 AI 進行學術學習與寫作時，面臨幻覺內容識別困難、學術倫理爭議、過度依賴（Over-reliance）與批判性思維流失等核心挑戰。
  - **理論張力與微差（Tension & Nuance）：**
    - `Topic 0 ↔ Topic 2` 跨域橋樑（$\text{Cosine} = 0.8322$，`2024_Giannakos` 與 `2024_Kulkarni`）揭示人機協作障礙具雙重來源：除了學生端的提問與查證能力不足外，底層 LLM 經人類回饋強化學習（RLHF）微調後所產生的**討好傾向（Sycophancy）與資源／偏誤門檻**，會主動迎合使用者不成熟的假設並掩蓋論證漏洞。
    - 此外，`Topic 4` 實證研究（`2023_Hämäläinen`）在檢驗 LLM 生成合成質性數據與真實人類受試者表現時，揭露了生成內容之**多樣性衰竭（Diversity Collapse）與認識論鴻溝**，警示若研究生未具事實錨定與批判檢證意識，極易將同質化、失真的 AI 綜述誤認為嚴謹的文獻證據。
  - **結構洞連結（Structural Hole Linkage）：**
    - 對應 `Topic 3 ↔ Topic 4`（16 條邊之次級結構洞）與 `Topic 0 ↔ Topic 2` 之實證缺口：目前極少研究將「模型端之幻覺／討好／同質化機制」與「教學現場碩士生每週研究日記及產出文本中之質性障礙歷程」進行聯合實證檢驗，此為本研究聚焦探討研究生人機協作質性瓶頸（RQ3）的關鍵所在。

---

## 3. 交給「角色 B：實證檢索員」之英文精準查詢關鍵詞組（4 組）

以下 4 組英語語意查詢句專為 `search_paper_chunks`（基於 `BAAI/bge-base-en-v1.5` 稠密向量語意檢索）設計，請角色 B 依序檢索並回傳對應之高相似度區塊、頁碼、研究方法與實證數據：

1. **Query 1（對應段落一／RQ1｜SLR 後半段綜整缺口與 Agentic Workflow 鷹架）：**
   `automated systematic literature review screening synthesis abstraction LLM agent planning tool use memory scaffolding`
2. **Query 2（對應段落一、二／RQ1 & RQ2｜主題建模輔助文獻探索與純 LLM 迷航對比）：**
   `topic modeling BERTopic human-in-the-loop literature exploration struggle large language models cognitive scaffolding`
3. **Query 3（對應段落二／RQ2｜高等教育自主調節、人機共享調節與認知負荷轉變）：**
   `higher education graduate students self-regulated learning shared regulation SSRL cognitive load research self-efficacy generative AI`
4. **Query 4（對應段落三／RQ3｜幻覺、RLHF 討好傾向、過度依賴與質性認識論障礙）：**
   `generative AI hallucination sycophancy RLHF bias over-reliance critical reflection qualitative research epistemic challenges`

---

## 4. 來自 `02_notes/topic_landscape.md` 之優先檢索候選文獻

依據 `topic_landscape.md` 的跨篇網路樞紐度與跨主題橋樑角色，建議角色 B 優先鎖定以下候選文獻進行 `search_paper_chunks` 精準段落萃取與納排檢核：

| 優先類別 | `01_papers/` 候選檔名 | 主題歸屬 (`topic_landscape.md`) | 預計支撐論點與對應段落 |
| :--- | :--- | :--- | :--- |
| **跨域橋樑與樞紐** | `2024_Kulkarni_The_Future_of_Research_in_an_Artifi.md` | Topic 0 (88.5%) + Topic 2 (8.2%)；404 跨篇邊 | LLM 重塑知識生產流程、RLHF 偏誤與學術研究變革（段落二、三） |
| **跨域橋樑** | `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific.md` | Topic 1 (50.0%) + Topic 3 (42.9%)；107 跨篇邊 | 結合機器學習主題建模與人類編碼加速 SLR 綜整抽象化（段落一） |
| **跨域橋樑** | `2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md` | Topic 3 (93.8%) + Topic 2 (6.2%)；77 跨篇邊 | 生成式 AI Agent 工作流整合主題建模之實證接口（段落一） |
| **主題標竿 (T2)** | `2024_Chowa_From_language_to_action_a_review_o.md` | Topic 2 (96.5%)；316 跨篇邊 | LLM Agent 工具調用、檢索規劃、記憶與任務無關框架局限（段落一） |
| **主題標竿 (T1)** | `2024_Bolaños_Artificial_intelligence_for_literat.md` | Topic 1 (95.7%) + Topic 3 (4.3%)；296 跨篇邊 | SLR 四階段分析及現有工具過度集中於前半段篩選之缺口（段落一） |
| **主題標竿 (T1)** | `2024_Ofori-Boateng_Towards_the_automation_of_systemati.md` | Topic 1 (100.0%)；306 跨篇邊 | NLP 與 BERT 變體於 SLR 標題摘要篩選、萃取與偏誤評估（段落一） |
| **教育核心 (T0)** | `2024_Sharma_Self‐regulation_and_shared_regulati.md` | Topic 0 (91.7%) + Topic 1 (8.3%)；177 跨篇邊 | 人機共享調節（SSRL）理論框架與學習調節機制（段落二） |
| **實證對照 (T3)** | `2025_Li_Large_Language_Models_Struggle_to_D.md` | Topic 3 (68.2%) + Topic 4 (22.7%)；139 跨篇邊 | 無結構錨定時純 LLM 探索產生 38% 認知迷航之實證（段落二） |
| **實證對照 (T3)** | `2024_Li_Improving_the_TENOR_of_Labeling_Re.md` | Topic 3 (100.0%)；135 跨篇邊 | 主動學習、資訊熵選樣與 HITL 視覺化評估限制（段落二） |
| **教育挑戰 (T0)** | `2024_Giannakos_The_promise_and_challenges_of_gener.md` | Topic 0 (95.0%) + Topic 2 (5.0%)；147 跨篇邊 | RLHF 偏誤、Sycophancy 討好傾向、幻覺與教育應用挑戰（段落三） |
| **教育挑戰 (T0)** | `2024_Yan_Promises_and_challenges_of_generati.md` | Topic 0 (92.0%) + Topic 2 (4.0%)；163 跨篇邊 | 生成式 AI 導入教育之承諾、批判反思與倫理挑戰（段落三） |
| **教育挑戰 (T0)** | `2023_Tlili_What_if_the_devil_is_my_guardian_an.md` | Topic 0 (95.8%) + Topic 4 (4.2%)；166 跨篇邊 | 教育場域採用 ChatGPT 之實證疑慮與依賴風險（段落三） |
| **實證標竿 (T0)** | `2023_Wu_Do_AI_chatbots_improve_students_lea.md` | Topic 0 (100.0%)；147 跨篇邊 | AI 聊天機器人學習成效後設分析實證（段落一、二） |
| **教育綜述 (T0)** | `2024_Akpan_Conversational_and_generative_artif.md` | Topic 0 (91.7%) + Topic 1 (8.3%)；278 跨篇邊 | 高教科學文獻中對話式／生成式 AI 之爆發趨勢與轉型（段落一） |
| **方法反思 (T4)** | `2023_Hämäläinen_Evaluating_Large_Language_Models_in.md` | Topic 4；CHI 實證案例 | 合成質性數據生成之多樣性衰竭與認識論鴻溝（段落三） |
| **技術接口 (T3/T2)** | `2024_de_Melo_Beyond_Topic_Modeling_Comparative.md` / `2024_Luo_Large_Language_Model_Agent_A_Surve.md` | Topic 3 / Topic 2 (94.1%) | Transformer 主題詮釋與 Agent 架構補充（視納排核對結果取用） |

---

## 5. HITL Gate 1 審查核對點（交由人類研究者確認）

在啟動「角色 B：實證檢索員」進行段落實證萃取與進入正文起草前，請研究者審閱以下 4 項關鍵核對點：

1. **文獻納排標準邊界裁決（依據 `PROJECT.md` 第 4 節）：**
   - `2023_Dwivedi_Opinion_Paper__“So_what_if_ChatGPT.md` 雖在 `topic_landscape.md` 擁有 302 條跨篇連線，但屬明確標註之 **Opinion Paper（純觀點投書）**，依 `PROJECT.md` 排除標準應予剔除（或不列入實證主體引用）。請確認是否直接排除。
   - `2024_Chowa`、`2024_Luo` 等偏重 LLM Agent 系統架構之綜述文獻，是否核准作為「RQ1 教學鷹架設計之跨領域架構參照」保留，抑或依「純底層模型演算法之工程論文」排除標準從嚴篩除？
2. **雙重版本規格對齊確認：**
   - 現行根目錄 `PROJECT.md`（v0.1）之 RQ1–RQ3 聚焦「教學漸進引導架構、動機／檢索策略／認知負荷轉變、人機協作質性障礙」，而 `02_notes/topic_landscape.md` 第 4.2 節建議軸線另提及「問題收斂效能與寫作焦慮」。本大綱已嚴格依 `AGENTS.md` 規定**以唯一生效之 `PROJECT.md` 為準**，請研究者確認是否維持此聚焦方向。
3. **三段論證結構與理論透鏡核可：**
   - 請確認是否同意 2.1 節以「**漸進式 Agent 鷹架缺口（RQ1）$\rightarrow$ 無結構錨定之認知迷航與 SSRL（RQ2）$\rightarrow$ RLHF 討好／幻覺／多樣性衰竭之質性障礙（RQ3）**」作為三段式概念骨幹，並引用 `topic_landscape.md` 的結構洞診斷作為研究空白論據。
4. **角色 B 檢索授權與實證補齊：**
   - 由於 `02_notes/literature_matrix.md` 與 `research_gap_statement.md` 尚未產出，請確認是否授權角色 B 立即使用上述 4 組英文查詢句呼叫 `search_paper_chunks`，針對候選文獻核實具體樣本（高等教育／研究生層級）、研究方法與定量／質性實證數據，以杜絕次級摘要轉引偏誤。
