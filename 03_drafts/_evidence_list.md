# 第二章〈文獻探討〉2.1 節實證證據檢索清單（_evidence_list）

> **檢索方法與合規聲明（Role B：實證檢索員）：**
> - 原規劃透過 `literature-workflow` MCP 伺服器之 `search_paper_chunks` 執行語意向量檢索，惟該工具目前因執行環境缺少 `sentence_transformers` 套件無法載入（`No module named 'sentence_transformers'`），且 `01_papers/extracted_text/` 僅存 `2023_Kasneci_ChatGPT_for_good__On_opportunities.md` 一篇（屬立場論文，依 `PROJECT.md` 排除）。
> - 經協調總監授權，本次改採唯讀讀取 `c:\Users\vvkuo\Documents\GitHub\literature_agent\01_papers\vector_index.json` 原始分塊索引之合規備援方案，逐篇實讀候選論文之首頁書目資訊與實證內容區塊（含 `file`、`chunk_id`、`section` 頁碼與 `text` 原文），完成逐字錨定（Verbatim Grounding）。
> - 依 `PROJECT.md` 納排紀律，已排除純觀點投書（如 `2023_Dwivedi_Opinion_Paper`、`2023_Kasneci`），精選 **8 筆**系統性文獻回顧、後設分析、人機互動實驗與混合方法實證研究，完整覆蓋 `_outline_plan.md` 之段落一（3 筆）、段落二（3 筆）與段落三（2 筆）。

---

## 段落一實證證據：AI Agent 與文獻探討自動化之表層篩選缺口與漸進式鷹架（對應 **RQ1**）

### `[EV-01]` 現有 SLR 自動化工具高度集中於篩選階段，新興 LLM 工具仍面臨品質波動與幻覺瓶頸

- **對應大綱段落與論點：** 段落一（RQ1）——學界共識與理論張力：SLR 工具過度集中於前半段「檢索與標題摘要篩選」，後半段跨篇綜整支援不足，且現行 LLM 工具品質仍不穩定。
- **APA 文內引註：** (Bolaños et al., 2024)
- **完整 APA 書目資訊（可查證）：**
  Bolaños, F., Salatino, A., Osborne, F., & Motta, E. (2024). Artificial intelligence for literature reviews: opportunities and challenges. *Artificial Intelligence Review*, *57*, 259.
- **研究類型與樣本規模：** 遵循 PRISMA 準則之系統性文獻回顧（評估 21 款既有 AI-SLR 工具之 11 項 AI 特徵與 23 項通用特徵）＋ 11 款新興 LLM 文獻檢索與寫作輔助工具之探索性實務評估。
- **來源檔案與區塊錨點：**
  - `file`: `2024_Bolaños_Artificial_intelligence_for_literat.md`
  - `chunk_id`: `2024_Bolaños_Artificial_intelligence_for_literat_chunk_8` (`section`: `Page 7`)、`chunk_28` (`Page 28`)、`chunk_34` (`Page 34`)、`chunk_41` (`Page 41`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "Consequently, the final set of tools considered in our study included 21 distinct tools. Table 1 lists the 21 selected tools. The majority of them (17) were primarily designed for the purpose of screening. Two tools, namely Dextr and ExaCT, focused exclusively on extraction. The remaining two tools, Iris.ai and RobotReviewer/RobotSearch, had a dual focus on both screening and extraction. In summary, 19 tools can be used for the screening phase and 4 tools for the extraction phase." (`chunk_8`, Page 7)
  >
  > "The quality of the text produced by these systems varies significantly, even when using very informative prompts. Presently, these tools may be more beneficial for master’s students who are required to write brief essays rather than for researchers." (`chunk_34`, Page 34)
  >
  > "Concurrently, a new generation of tools based on LLMs is rapidly developing. While promising, these tools are still in their infancy and face challenges, such as the well-documented issue of hallucinations in LLMs. This highlights the need for the research community to focus on knowledge injection and RAG strategies to ensure the generation of robust and verifiable information." (`chunk_41`, Page 41)
- **繁體中文實證重點摘要：**
  Bolaños 等人（2024）對 21 款主流 AI 系統性文獻回顧工具的盤點顯示，高達 **19 款（約 90%）** 用於篩選階段（其中 17 款僅支援篩選），僅 4 款支援資料萃取，且多數屬閉源商用工具（僅 4 款開源），另引用既有調查指出研究者停用 SLR 工具主因包含可用性不佳（43%，SUS 僅 66–77 分）、功能不足（37%）與工作流不相容（37%）（`chunk_28`, Page 28）。針對 11 款新興 LLM 工具（如 Scite、Elicit、Jenni.ai），作者指出即便導入 RAG 檢索增強生成，生成文本品質仍高度依賴提示詞且波動顯著，仍受限於 LLM 幻覺問題，亟需結合知識注入與可驗證資訊策略，方能勝任嚴謹的文獻綜整任務。

---

### `[EV-02]` 主題建模結合演繹質性分析作為 SLR 資料綜整與抽象化之支援性鷹架

- **對應大綱段落與論點：** 段落一（RQ1）——結構洞連結（`Topic 1 ↔ Topic 3`）：將無監督主題建模引入 SLR 最耗時且易受主觀偏誤影響的「資料綜整與抽象化」後半段流程。
- **APA 文內引註：** (Atkinson, 2024)
- **完整 APA 書目資訊（可查證）：**
  Atkinson, C. F. (2024). Cheap, Quick, and Rigorous: Artificial Intelligence and the Systematic Literature Review. *Social Science Computer Review*, *42*(2), 376–393. https://doi.org/10.1177/08944393231196281
- **研究類型與樣本規模：** 方法學實證概念驗證（Proof of Concept），以能源基礎設施韌性之 SLR 萃取資料集為實測語料，結合 Python LDA 主題建模與演繹質性分析（Deductive Qualitative Analysis, DQA）。
- **來源檔案與區塊錨點：**
  - `file`: `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific.md`
  - `chunk_id`: `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific_chunk_2` (`section`: `Page 2`)、`chunk_6` (`Page 6`)、`chunk_13` (`Page 13`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "The method that this article advocates combines an unsupervised MLT with an already es- tablished form of qualitative analysis; Deductive Qualitative Analysis (DQA). This combination allows AI to play a supportive role in the coding and categorisation of extracted SLR data, and in synthesising then abstracting SLR data." (`chunk_2`, Page 2)
  >
  > "Data synthesis and ab- straction has been identiﬁed as one of the most time-consuming components of conducting a SLR, but one that can be improved through automation (Sundaram & Berleant, 2022; Tsafnat et al., 2014). It is also in this stage where the subjective biases that researchers hold may pose several problems with respect to a SLRs validity." (`chunk_6`, Page 6)
  >
  > "However, it is important to highlight that both AI and MLTs are limited by what is input. If data is input that is noisy, incomplete, or has been extracted through processes that have introduced selective biases, then the results themselves may be erroneous (Le Glaz et al., 2021)." (`chunk_13`, Page 13)
- **繁體中文實證重點摘要：**
  Atkinson（2024）指出「資料綜整與抽象化（Data synthesis and abstraction）」是 SLR 中最耗時且最容易因研究者主觀偏見而損及效度的關鍵瓶頸。作者實證展示將預先定義萃取框架的演繹質性分析（DQA）與無監督主題建模（LDA）及語意距離視覺化（pyLDAvis）結合，能使 AI 扮演「支援性工具」的角色，協助人類研究者保留透明且可重複稽核的分析軌跡；同時提醒「輸入品質決定輸出效度」，若前置資料萃取充滿雜訊或選擇性偏誤，演算法亦會產出錯誤結果，因此人類研究者仍須居於詮釋中心。

---

### `[EV-03]` 多代理工作流（Agentic Workflow）賦予主題建模可解釋性，惟仍缺乏人機校正與定量一致性驗證

- **對應大綱段落與論點：** 段落一（RQ1）——結構洞連結（`Topic 2 ↔ Topic 3`）：檢視多代理工作流（Topic Identification / Review / Grouping / Hierarchy Agents）如何彌補傳統黑箱主題模型（LDA/BERTopic）的詮釋斷層及其殘餘設計缺口。
- **APA 文內引註：** (Kok-Shun et al., 2026)
- **完整 APA 書目資訊（可查證）：**
  Kok-Shun, B. V., Chan, J., Peko, G., & Sundaram, D. (2026). *Agentopic: A Generative AI Agent Workflow for Explainable Topic Modeling*. arXiv preprint arXiv:2605.00833v1.
- **研究類型與樣本規模：** 實驗性系統實作與基準比較研究，於 BBC 新聞語料庫（2,225 篇文獻，5 類標準標籤）對比 LDA、BERTopic、單輪 GPT-4.1 變體與多代理架構 `Agentopic`。
- **來源檔案與區塊錨點：**
  - `file`: `2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md`
  - `chunk_id`: `2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo_chunk_1` (`section`: `Page 1`)、`chunk_13` (`Page 13`)、`chunk_14` (`Page 14`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "When seeded with topics from the British Broadcasting Corporation (BBC) dataset, Agentopic achieves an F1-score of 0.95, matching GPT-4.1, improving on LDA (0.93), and close to BERTopic (0.98). We used Agentopic to augment the BBC dataset with generated explanations to improve the dataset’s richness and context. The unseeded Agentopic generated 2045 semantically coherent topics organized across six hierarchical levels, vastly enriching the original five-category structure." (`chunk_1`, Page 1)
  >
  > "Rather than treating topic discovery as a one-shot statistical or embedding-based task, Agentopic operationalizes it as a sequence of agent-driven analytical steps. Each agent in the pipeline not only performs a specialized function, but also generates natural language explanations justifying its actions." (`chunk_13`, Page 13)
  >
  > "Agentopic currently assumes that the generative agent’s reasoning is always contextually accurate, yet there is no mechanism for quantitative coherence validation or human-in-the-loop correction. Misclassifications may be masked by plausible-sounding explanations." (`chunk_13`, Page 13–`chunk_14`, Page 14)
- **繁體中文實證重點摘要：**
  Kok-Shun 等人（2026）將質性主題編碼流程轉譯為五個專職代理人協作之 Agentic Workflow（`Agentopic`），透過「辨識—審查—分群—群組審查—階層建構」與向量資料庫迭代回饋，在種子分類任務取得 **F1 = 0.95**（優於 LDA 的 0.93、逼近監督式 BERTopic 的 0.98），並在無種子模式下自動產出跨 6 個階層的 2,045 個語意連貫主題與自然語言推理解釋。然而該研究亦在限制中坦言，多代理流程目前假設代理人推理始終正確，**缺乏定量一致性驗證與人機迴圈（Human-in-the-loop）修正機制，錯誤分類可能被「聽起來合理（plausible-sounding）」的解釋所掩蓋**——此點直接支撐本研究在教學鷹架中導入人類研究者查核關卡（HITL）之必要性。

---

## 段落二實證證據：探索迷航、認知負荷轉變與人機共享調節（對應 **RQ2**）

### `[EV-04]` 高等教育學生使用 AI 聊天機器人具顯著大效果量，惟長期使用可能因新奇感消退與資訊超載而衰減

- **對應大綱段落與論點：** 段落二（RQ2）——學界共識與動態調節張力：高等教育學習者在動機、自我效能與焦慮緩解上受惠於 AI 聊天機器人，但長期介入（≥10 週）效果量明顯下滑並伴隨資訊超載風險。
- **APA 文內引註：** (Wu & Yu, 2024)
- **完整 APA 書目資訊（可查證）：**
  Wu, R., & Yu, Z. (2024). Do AI chatbots improve students learning outcomes? Evidence from a meta-analysis. *British Journal of Educational Technology*, *55*, 10–33. https://doi.org/10.1111/bjet.13334 （註：檔案標記為 `2023_Wu_...` 係因 2023 年線上優先發表）
- **研究類型與樣本規模：** 遵循 PRISMA 之定量後設分析（Meta-analysis），納入 24 篇隨機對照或準實驗研究（含 18 篇高等教育樣本）。
- **來源檔案與區塊錨點：**
  - `file`: `2023_Wu_Do_AI_chatbots_improve_students_lea.md`
  - `chunk_id`: `2023_Wu_Do_AI_chatbots_improve_students_lea_chunk_10` (`section`: `Page 10`)、`chunk_13` (`Page 13`)、`chunk_17` (`Page 17`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "Table 1 reveals a statistically significant large effect of AI chatbots on overall learning outcomes (ES = 0.964, 95% CI = [0.642, 1.286]). Specifically, using AI chatbots could significantly improve learning outcomes in terms of learning performance (ES = 1.028, 95% CI = [0.580, 1.476]), motivation (ES = 1.020, 95% CI = [0.278, 1.763]), self-efficacy (ES = 1.206, 95% CI = [0.357, 2.055]), interest (ES = 1.084, 95% CI = [0.220, 1.947]), and perceived value of learning (ES = 1.397, 95% CI = [0.228, 2.566]). In addition, using AI chatbots could significantly relieve learners' anxiety (ES = −0.715, 95% CI = [−1.302, −0.127])." (`chunk_10`, Page 10)
  >
  > "As shown in Table 2, students in higher education obtained a large and significant effect size (ES = 1.079, 95% CI = [0.710, 1.448]). In contrast, effect sizes for primary school students (ES = 0.931, 95% CI = [−0.054, 1.916]) and secondary school students (ES = 0.214, 95% CI = [−0.608, 1.036]) are statistically insignificant." (`chunk_10`, Page 10)
  >
  > "Table 2 shows that short interventions with a duration of shorter than ten weeks have a large and significant effect size (ES = 1.179, 95% CI = [0.752, 1.606]), whereas long interventions of a duration of ten weeks or longer yield a small and significant effect (ES = 0.492, 95% CI = [0.046, 0.937])." (`chunk_13`, Page 13)
  >
  > "Once the novelty effect of AI chatbots has worn off, it would probably be difficult for students to sustain learning interests, have motivation, and perform well in chatbot-based learning (Haristiani, 2019). Additionally, students were more likely to experience information overload when using AI chatbots for a long time." (`chunk_17`, Page 17)
- **繁體中文實證重點摘要：**
  Wu 與 Yu（2024）統合 24 篇實驗研究發現，AI 聊天機器人能顯著提升整體學習成效（$ES = 0.964$）、學習動機（$ES = 1.020$）、自我效能（$ES = 1.206$）並顯著降低學習焦慮（$ES = -0.715$）；且調節分析證實**高等教育學生的獲益最為顯著（$ES = 1.079$）**，推論係因大學與研究生較具備自主調節學習能力。然而，相較於 10 週以內的短期介入（$ES = 1.179$），**超過 10 週的長期介入效果量大幅下降（$ES = 0.492$）**，研究指出新奇效應消退與長期互動產生的「資訊超載（information overload）」會削弱學習表現，恰可對照本研究 16–18 週學期歷程中碩士生認知負荷之動態變化（RQ2）。

---

### `[EV-05]` 缺乏結構錨定之探索迷航（38%「不知如何提問」）與人機監督主動學習之對比實證

- **對應大綱段落與論點：** 段落二（RQ2）——理論張力與微差：實證揭示人類在未標記文本探索初期的高不確定性，以及純無監督 LLM 導致之表層複製貼上與結構化人機協同（HITL）之優勢。
- **APA 文內引註：** (Li et al., 2025)
- **完整 APA 書目資訊（可查證）：**
  Li, Z., Calvo-Bartolomé, L., Hoyle, A., Xu, P., Stephens, D., Dima, A., Fung, J. F., & Boyd-Graber, J. (2025). *Large Language Models Struggle to Describe the Haystack without Human Help: A Social Science-Inspired Evaluation of Topic Models*.
- **研究類型與樣本規模：** 前後測人機互動實驗（N = 120 名具社會科學或英國文學背景之 Prolific 受試者，跨 Bills 11,327 筆與 Sci-Fi 2,000 筆兩大語料庫，比較 LDA、TopicGPT、LLooM 與人機協同主動學習系統 BASS）。
- **來源檔案與區塊錨點：**
  - `file`: `2025_Li_Large_Language_Models_Struggle_to_D.md`
  - `chunk_id`: `2025_Li_Large_Language_Models_Struggle_to_D_chunk_7` (`section`: `Page 7`)、`chunk_8` (`Page 8`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "However, when human supervision guides the generation of LLM topics, LLM significantly improve users’ ability to answer questions for both datasets (Fig. 3)." (`chunk_7`, Page 7)
  >
  > "Bills users initially demonstrated higher uncertainty, with 38% responding “I don’t know” during pre-test (31% for Sci-Fi). In post-test, some participants (TopicGPT: 13%, LLooM: 5%, BASS: 7%) recited topic descriptions verbatim, showing limited comprehension and originality." (`chunk_8`, Page 8)
  >
  > "A drawback of the human supervision loop in BASS is that users struggle to determine when to stop the generation process, as stopping criteria are undefined. Reviewing documents with LLM- generated suggestions can be overwhelming, as users must read through more documents than unsupervised methods, even with LLM assistance." (`chunk_8`, Page 8)
- **繁體中文實證重點摘要：**
  Li 等人（2025）透過 120 人的前後測實驗檢驗人類研究者探索大型文獻集的理解增益。結果顯示：(1) 在缺乏主題結構錨定的前測階段，受試者展現高度認知迷航（Bills 語料高達 **38%** 回答「我不知道」，Sci-Fi 達 31%）；(2) 在後測中，純無監督 LLM（TopicGPT、LLooM）在領域抽象主題上易產生過度寬泛標籤與幻覺，且導致部分使用者逐字背誦或複製貼上 LLM 生成描述（TopicGPT 13%、LLooM 5%、BASS 7%），展現有限的理解與原創性；(3) 相較之下，結合人類監督與主動學習選樣（BASS）在人工盲評（Bradley-Terry）中於兩語料庫皆奪得最高偏好勝率（Bills: 0.496；Sci-Fi: 0.385），惟若缺乏明確停止準則，大量人工審閱亦會引發外在認知負荷。

---

### `[EV-06]` 適應性學習與協作情境下之自我調節（SRL）與人機共享調節（SSRL）實證缺口

- **對應大綱段落與論點：** 段落二（RQ2）——學界共識與結構洞連結：確立 SRL/SSRL 為解析人機協作學習調節的核心理論透鏡，並指出既有高教研究重結果輕歷程、且極少整合 AI Agent。
- **APA 文內引註：** (Sharma et al., 2024)
- **完整 APA 書目資訊（可查證）：**
  Sharma, K., Nguyen, A., & Hong, Y. (2024). Self-regulation and shared regulation in collaborative learning in adaptive digital learning environments: A systematic review of empirical studies. *British Journal of Educational Technology*, *55*, 1398–1436. https://doi.org/10.1111/bjet.13459
- **研究類型與樣本規模：** 系統性實證文獻回顧（自 812 篇同儕審查文獻中，依嚴謹度／可信度／相關性八項準則篩選納入 59 篇實證研究）。
- **來源檔案與區塊錨點：**
  - `file`: `2024_Sharma_Self‐regulation_and_shared_regulati.md`
  - `chunk_id`: `2024_Sharma_Self‐regulation_and_shared_regulati_chunk_25` (`section`: `Page 24`)、`chunk_26` (`Page 25`)、`chunk_27` (`Page 26`)、`chunk_28` (`Page 27`)、`chunk_30` (`Page 29`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "We observe that a vast majority of papers do not focus on shared self-regulation (43 out of 59)." (`chunk_25`, Page 24)
  >
  > "From the review of studies, where the focus is on scaffolding the learning processes in ADLEs, we observe that most of the research targeted the final artefact of the final learning outcomes. Although this was done via bringing about changes or improvements in the SRL and/or SSRL skills, the evaluation of those skills is missing from most of the contributions." (`chunk_26`, Page 25)
  >
  > "Through this review, we also observe that only three studies focused on the self-assessment process. Further, only two studies focused on help-seeking behaviour." (`chunk_27`, Page 26)
  >
  > "We observed that only 4 out of 59 papers used AI/agents (Harley et al., 2017; Kumar, 2021; Lee et al., 2021; Xia et al., 2023)." (`chunk_30`, Page 29)
- **繁體中文實證重點摘要：**
  Sharma 等人（2024）綜整 59 篇適應性數位學習環境（ADLEs）實證研究發現，雖有 **47/59 篇**聚焦於高等教育大學生／研究生場域（`chunk_28`, Page 27），但存在三大研究缺口：(1) 高達 **43/59 篇**未觸及社會共享調節（SSRL）；(2) 僅 **4/59 篇**實際導入 AI 或代理人（Agents）支援學習調節；(3) 絕大多數研究只評估最終學習產出（Artefact），卻普遍忽略對「自我評估（僅 3 篇）」與「求助行為（僅 2 篇）」等歷程性調節技能的追蹤與可解釋性 AI（XAI）透明化設計。此實證空白直接支撐本研究透過學生每週研究日記追蹤研究生認知與調節歷程（RQ2）。

---

## 段落三實證證據：幻覺、過度依賴、批判反思不足與認識論障礙（對應 **RQ3**）

### `[EV-07]` 高等教育學生使用生成式 AI 之實證障礙：高比例錯誤遭遇、過度依賴與低 AI 素養

- **對應大綱段落與論點：** 段落三（RQ3）——學界共識與教學現場實證：揭示大學與研究生實際使用 GenAI（包含文獻摘要與寫作輔助）時所面對的錯誤輸出、批判思維弱化與隱私／規範焦慮。
- **APA 文內引註：** (Zhou et al., 2024)
- **完整 APA 書目資訊（可查證）：**
  Zhou, X., Zhang, J., & Chan, C. (2024). Unveiling students’ experiences and perceptions of Artificial Intelligence usage in higher education. *Journal of University Teaching and Learning Practice*, *21*(6).
- **研究類型與樣本規模：** 混合方法實證研究（英國倫敦瑪麗王后大學商學院 28 名修習創業教育課程之大學部與碩士班研究生：16 名完成問卷調查、12 名完成 30–60 分鐘半結構式訪談）。
- **來源檔案與區塊錨點：**
  - `file`: `2024_Zhou_Unveiling_Students’_Experiences_and.md`
  - `chunk_id`: `2024_Zhou_Unveiling_Students’_Experiences_and_chunk_17` (`section`: `Page 11`)、`chunk_18` (`Page 12`)、`chunk_20` (`Page 14`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "Similar views have been commonly shared by 25% of students who used AI for their learning. They assert that students should not use AI, as it could negatively impact their learning outcomes. This could result in a lack of thorough understanding of class concepts and the production of low-scoring essays generated by AI. In addition, they also believed that overreliance on AI tools can potentially reduce critical thinking and personal input in academic work." (`chunk_17`, Page 11–`chunk_18`, Page 12)
  >
  > "75% of students during the interviews reported that they have encountered several mistakes in the outputs produced by AI. They noted that while AI tools are generally helpful, they are not infallible and sometimes provide incorrect or misleading information." (`chunk_18`, Page 12)
  >
  > "75% of students displayed limited knowledge of current AI trends, with some not showing initiative to improve their AI literacy through the exploration of AI tools or resources." (`chunk_20`, Page 14)
- **繁體中文實證重點摘要：**
  Zhou 等人（2024）對高等教育學生（含研究生）的混合研究指出，雖然 20% 的學生已使用 ChatGPT 摘要長篇學術論文以提升閱讀效率（`chunk_13`, Page 7），但人機協作過程中浮現顯著障礙：**75% 的受訪學生**曾遭遇 AI 產出錯誤或誤導性資訊；**25% 的學生**明確指出過度依賴 AI 會助長惰性（laziness）、導致對概念缺乏深度理解並削弱批判性思考與個人學術投入；同時有 **75% 的學生**對 AI 運作機制與趨勢僅具有限認知（低 AI 素養），且 **42%** 擔憂資料隱私外洩（`chunk_19`, Page 13）。此外，教師間對 AI 使用規範的混亂訊息亦使學生無所適從，凸顯建立明確協作規範與批判檢證訓練的急迫性。

---

### `[EV-08]` 模型流暢度掩蓋事實捏造與人類回饋微調導致之多樣性衰竭（Diversity Collapse）

- **對應大綱段落與論點：** 段落三（RQ3）——理論張力與認識論障礙：實證剖析高流暢度 LLM 生成內容如何誤導人類判斷（偵測率低於隨機水準）、產生難以辨識的虛構細節，以及人類回饋微調所誘發的同質化風險。
- **APA 文內引註：** (Hämäläinen et al., 2023)
- **完整 APA 書目資訊（可查證）：**
  Hämäläinen, P., Tavast, M., & Kunnari, A. (2023). Evaluating Large Language Models in Generating Synthetic HCI Research Data: a Case Study. In *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI ’23)* (pp. 1–19). ACM. https://doi.org/10.1145/3544548.3580688
- **研究類型與樣本規模：** 三階段 HCI 實證實驗（實驗一：$N = 155$ 名人類受試者區辨 50 筆人類 vs. 50 筆 GPT-3 文本；實驗二：200 筆生成文本之質性錯誤編碼分析；實驗三：178 筆真實質性研究回應與不同 GPT-3 變體之計算內容多樣性比較）。
- **來源檔案與區塊錨點：**
  - `file`: `2023_Hämäläinen_Evaluating_Large_Language_Models_in.md`
  - `chunk_id`: `2023_Hämäläinen_Evaluating_Large_Language_Models_in_chunk_6` (`section`: `Page 6`)、`chunk_7` (`Page 6`)、`chunk_8` (`Page 7`)、`chunk_26` (`Page 12`)、`chunk_27` (`Page 13`)
- **英文原文關鍵句（Verbatim Excerpt）：**
  > "The average accuracy of recognizing GPT-3 generated texts as AI-written was below chance level 40.45% (95% CI: 38.01%-42.89%)." (`chunk_6`, Page 6)
  >
  > "Against our expectations, GPT-3 texts were deemed more human-like based on the d’ values. The one sample t-test testing d’ values against zero was statistically signifcant with a small efect size (t(154)-2.52, p=0.013, d=-0.2)." (`chunk_7`, Page 6)
  >
  > "The imaginary gameplay descriptions are perhaps the foremost example, as recognizing them may require in-depth knowledge of the discussed games." (`chunk_8`, Page 7)
  >
  > "The newest text-davinci-002 model has low recall and clearly less diversity than real data. This is evident in the lists of games mentioned, where 151 out of 178 answers discuss Journey (only 7 mentions in the real data)." (`chunk_26`, Page 12–`chunk_27`, Page 13)
  >
  > "The diversity problems of the model can be explained through its training procedure. The model is based on the InstructGPT series, which has been fnetuned based on user feedback [58]. While this procedure does improve the average sample quality, it does not encourage diversity." (`chunk_27`, Page 13)
- **繁體中文實證重點摘要：**
  Hämäläinen 等人（2023）於 CHI ’23 發表的實證研究揭露了生成式 AI 介入質性與文獻詮釋的雙重認識論陷阱：(1) **流暢度誤導與低偵測率**：人類受試者（$N=155$）辨識 AI 文本的正確率僅 **40.45%**（低於隨機猜測），甚至認為 GPT-3 文本比真實人類書寫更具「人性化」（$d' = -0.15, p = .013$），且模型能編造出語句通順卻完全虛構的內容，非具備深厚領域知識者極難察覺；(2) **人類回饋微調導致的多樣性衰竭**：經使用者回饋微調（InstructGPT 系列）之 `text-davinci-002` 雖提升了單一樣本的表面流暢度與品質，卻導致內容嚴重同質化（178 筆回應中有 **151 筆**收斂至單一項目，遠高於真實人類樣本的 7 筆）。這為本研究探討研究生為何容易輕信流暢的 AI 綜述、陷入觀點單一化與幻覺查證困難（RQ3）提供了關鍵的技術與認識論實證依據。
