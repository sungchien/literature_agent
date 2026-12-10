# 第二章〈文獻探討〉2.1 節事實稽核報告（_audit_report）

> **稽核角色：** 角色 D：事實稽核員（Fact Auditor）
> **稽核對象：** `03_drafts/02_literature_review_draft.md`（對照 `_evidence_list.md`、`_outline_plan.md` 與 `PROJECT.md`）
> **獨立原文反查方法與合規聲明：**
> - 本次稽核在完全獨立之審稿上下文中執行，嚴格遵循「不得僅憑 `_evidence_list.md` 中文摘要放行」原則，直接查證原始文獻分塊內容。
> - 由於目前 `literature-workflow` MCP 伺服器之 `search_paper_chunks` 工具因環境缺少 `sentence_transformers` 套件而無法啟動向量檢索，且 `01_papers/extracted_text/` 僅存單一立場論文，本稽核經授權改以**唯讀查證 `c:\Users\vvkuo\Documents\GitHub\literature_agent\01_papers\vector_index.json`** 內實際儲存之 8 篇原文分塊（含首頁書目、方法、圖表數據與限制討論），逐句核對作者、年份、篇名、統計數值、樣本數、研究設計與結論邊界。
> - 本稽核僅寫入本報告 `_audit_report.md`，未更動 `02_literature_review_draft.md` 或 `01_papers/` 內任何檔案。

---

## 一、四態判定彙整統計表

本次稽核將 `02_literature_review_draft.md` 拆解為 **15 項正文逐句／逐主張查核點（`[C-01]`–`[C-15]`）** 與 **8 筆參考文獻書目查核點（`[R-01]`–`[R-08]`）**，共計 **23 項**：

| 判定類別 | 正文主張（15 筆） | 參考文獻（8 筆） | 合計（23 筆） | 佔比 | 關鍵問題摘要 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`[通過]`** | 5 | 7 | **12** | 52.2% | Atkinson (2024)、Li et al. (2025) BASS 勝率與負荷、Sharma et al. (2024) 計數、Zhou et al. (2024) 百分比、Hämäläinen et al. (2023) 實驗一數據及 7 筆書目格式 |
| **`[證據不足]`** | 1 | 1 | **2** | 8.7% | `[C-01]` 段落一主題句缺高教教學現場實證支撐；`[R-05]` Li et al. (2025) 缺少發表載體、頁碼／arXiv 編號與首頁明確年份 |
| **`[疑似錯引]`** | 3 | 0 | **3** | 13.0% | `[C-02]` 將 Van Altena et al. (2019) 調查誤歸為 Bolaños 21 款工具實測；`[C-07]` Wu & Yu (2024) 高教樣本數誤植（實為 **19 篇**非 18 篇）且混稱整體/表現效果量；`[C-09]` 誤讀 Li et al. (2025) 無工具前測 38%/31% 為「缺結構錨定之探索迷航」且遺漏 BASS 7% 複述 |
| **`[推論過度]`** | 6 | 0 | **6** | 26.1% | `[C-03]` 擴大 4 款寫作工具評語至 11 款且放大 "brief essays"；`[C-05]` 縮略「定量連貫性驗證」且跨領域外推預印本；`[C-06]` 段落二認知負荷概化；`[C-08]` 將後設分析討論段假說表述為直接實證；`[C-13]`/`[C-15]` 將電玩合成敘述與商學院課程直接外推至研究生文獻探討瓶頸 |

---

## 二、正文逐句／逐主張稽核明細

### 段落一：AI Agent、SLR 工具缺口與漸進式鷹架（RQ1）

#### `[C-01]` 段落一主題句：高教文獻探討邁向 Agentic Workflow 與漸進式認知鷹架缺口
- **草稿原文：** 「生成式 AI 導入高等教育文獻探討正從單輪輔助邁向多步驟自主代理工作流（Agentic Workflow），惟現有工具仍偏重前端篩選，尚未形成支援跨篇綜整的漸進式認知鷹架。」
- **判定：** **`[證據不足]`**
- **獨立原文比對依據：**
  - `2024_Bolaños`（`chunk_3`, Page 2；`chunk_32`, Page 32）：研究對象為跨學科研究者使用的 SLR 工具與 11 款商業檢索／寫作工具，未實證檢視「高等教育文獻探討教學」或「多步驟自主代理工作流（Agentic Workflow）」。
  - `2024_Atkinson`（`chunk_1`, Page 1）：明確鎖定「具程式編碼經驗的研究者（researchers with coding experience）」之 SLR，而非高等教育碩士生教學鷹架。
  - `2026_Kok-Shun`（`chunk_1`, Page 1；`chunk_5`, Page 5）：實作 `Agentopic` 並於 BBC 新聞資料集測試，未涉及高等教育或文獻探討教學。
- **具體修正建議：** 本句屬概念綜整立論，建議修正語氣為推論性過渡，例如：「將生成式 AI 與多步驟自主代理工作流（Agentic Workflow）引入學術文獻處理雖具潛力，然既有自動化文獻回顧工具仍偏重前端篩選，尚未針對高等教育研究生之跨篇綜整需求形成漸進式認知鷹架。」

#### `[C-02]` Bolaños et al. (2024) 21 款 SLR 工具盤點與停用原因數據
- **草稿原文：** 「實證盤點 21 款系統性文獻回顧（SLR）工具顯示，19 款集中於篩選（17 款僅支援篩選），僅 4 款支援資料萃取，且常因可用性不佳（43%，SUS 66–77 分）、功能不足（37%）與工作流不相容（37%）遭停用；」（Bolaños et al., 2024）`[EV-01]`
- **判定：** **`[疑似錯引]`**
- **獨立原文比對依據：**
  - `2024_Bolaños_Artificial_intelligence_for_literat_chunk_8`（Page 7）：`"Consequently, the final set of tools considered in our study included 21 distinct tools... The majority of them (17) were primarily designed for the purpose of screening... In summary, 19 tools can be used for the screening phase and 4 tools for the extraction phase."` —— **21、19、17、4 四項數字精確相符。**
  - `2024_Bolaños_Artificial_intelligence_for_literat_chunk_28`（Page 28）：`"(Van Altena et al. 2019) conducted a survey involving 81 researchers about the usage of SLR tools and found that the primary reasons cited by participants for discontinuing the use of a tool included poor usability (43%), insufficient functionality (37%), and incompatibility with their workflow (37%). In the same study, a set of SLR tools was assessed using the System Usability Scale (SUS) questionnaire (Lewis 2018). The tools demonstrated comparable usability, with scores ranging from 66 to 77."`
  - **關鍵瑕疵：** 43%、SUS 66–77 分、37% 與 37% 係 Bolaños 等人轉引自 **Van Altena et al. (2019)** 對 81 位研究者之既有調查，**並非** Bolaños et al. (2024) 針對該 21 款工具所做的使用者可用性實測。草稿主詞為「實證盤點 21 款……工具顯示……且常因……遭停用」，造成一手與二手調查主體錯置。
- **具體修正建議：** 明確區分兩層證據，改為：「Bolaños 等人（2024）盤點 21 款 AI 輔助系統性文獻回顧（SLR）工具發現，19 款集中於篩選階段（其中 17 款僅支援篩選），僅 4 款支援資料萃取；同時，該文引述 Van Altena 等人（2019）針對 81 位研究者之調查指出，SLR 工具常因可用性不佳（43%，SUS 66–77 分）、功能不足（37%）與工作流不相容（37%）而遭停用。」（若引用二次文獻，請依 APA 規範加註 `as cited in Bolaños et al., 2024`）。

#### `[C-03]` Bolaños et al. (2024) 11 款新興 LLM 工具表現與對碩士生之助益
- **草稿原文：** 「11 款新興大型語言模型（LLM）工具亦受限於提示詞波動與幻覺，現僅較助益碩士生撰寫短篇論文（Bolaños et al., 2024）[EV-01]。」
- **判定：** **`[推論過度]`**
- **獨立原文比對依據：**
  - `2024_Bolaños_Artificial_intelligence_for_literat_chunk_32`（Page 32）：11 款工具（8 款檢索型、4 款寫作輔助型，其中 Textero.ai 跨類）係「探索性研究（exploratory study）」，非嚴格實驗評測。
  - `2024_Bolaños_Artificial_intelligence_for_literat_chunk_34`（Page 34，Section 7.2 *Writing assistant tools*）：`"The quality of the text produced by these systems varies significantly, even when using very informative prompts. Presently, these tools may be more beneficial for master’s students who are required to write brief essays rather than for researchers."`
  - `2024_Bolaños_Artificial_intelligence_for_literat_chunk_41`（Page 41）：`"While promising, these tools are still in their infancy and face challenges, such as the well-documented issue of hallucinations in LLMs."`
  - **關鍵瑕疵：** (1) 「may be more beneficial for master's students...」係作者針對 **Section 7.2 四款寫作輔助工具**（Jenni.ai, Textero.ai, Silatus, ResearchBuddies）之探索性評論，並非對碩士生進行的實證研究；(2) 原文為 **"brief essays"**（課程短文／隨筆），譯為「短篇論文」有誇大為學位／期刊論文之嫌；(3) 將之合併為 11 款工具的普遍定論過於武斷。
- **具體修正建議：** 精準限縮為：「針對 11 款新興 LLM 學術輔助工具之探索性檢視亦指出，其仍面臨幻覺等早期挑戰，且其中寫作輔助類系統之輸出品質高度隨提示詞波動，研究者認為現階段或許較有助於碩士生撰寫課程短文（brief essays），尚難滿足嚴謹學術研究需求（Bolaños et al., 2024）。」並移除文中殘留標籤 `[EV-01]`。

#### `[C-04]` Atkinson (2024) 資料綜整抽象化、LDA+DQA 支援角色與前置品質限制
- **草稿原文：** 「針對最耗時且易受主觀偏見影響之『資料綜整與抽象化』，結合無監督主題建模（LDA）與演繹質性分析（DQA）可使 AI 擔任支援性編碼工具，然輸出仍受制於前置品質，須由人類居於詮釋中心（Atkinson, 2024）[EV-02]。」
- **判定：** **`[通過]`**
- **獨立原文比對依據：**
  - `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific_chunk_6`（Page 6）：`"Data synthesis and abstraction has been identified as one of the most time-consuming components of conducting a SLR... It is also in this stage where the subjective biases that researchers hold may pose several problems with respect to a SLRs validity."`
  - `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific_chunk_2`（Page 2）& `chunk_3`（Page 3）：結合無監督 MLT（LDA）與 DQA 使 AI 擔任編碼與分類之支援性工具（supportive role），並將研究者置於詮釋中心（`"places the role of the researcher firmly in the centre of the proposed method"`）。
  - `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific_chunk_13`（Page 13）：`"both AI and MLTs are limited by what is input. If data is input that is noisy, incomplete, or has been extracted through processes that have introduced selective biases, then the results themselves may be erroneous"`。
- **具體修正建議：** 事實陳述準確；建議補充說明該文係「以能源基礎設施韌性 SLR 為語料之方法論概念驗證（proof of concept），並預設使用者具程式編碼基礎」，使推論邊界更清晰，同時刪除 `[EV-02]` 標籤。

#### `[C-05]` Kok-Shun et al. (2026) Agentopic 效能、限制與 RQ1 推導
- **草稿原文：** 「多代理架構 Agentopic 雖取得 F1 = 0.95（優於 LDA 0.93、逼近 BERTopic 0.98）並生成跨六階層 2,045 個語意主題與解釋，卻缺乏定量驗證與人機迴圈（Human-in-the-loop）校正，使誤判易被看似合理的解釋掩蓋（Kok-Shun et al., 2026）[EV-03]，凸顯建構具人類查核關卡之漸進式 Agent 鷹架的必要性（RQ1）。」
- **判定：** **`[推論過度]`**
- **獨立原文比對依據：**
  - `2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo_chunk_1`（Page 1）& `chunk_9`（Page 9）：在 BBC 新聞資料集（2,225 篇新聞、5 類標籤）上，**有種子（seeded）模式**搭配完整 GPT-4.1 取得 `F1 = 0.95`（僅與單輪 GPT-4.1 的 `0.95` 持平；`gpt-4.1-mini` 為 0.92、`gpt-4.1-nano` 為 0.87；LDA 為 `0.93`、BERTopic 為 `0.98`）；**無種子（unseeded）模式**則產出跨六階層 2,045 個語意主題。
  - `2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo_chunk_13`（Page 13）–`chunk_14`（Page 14）：原文限制指出 `"there is no mechanism for quantitative coherence validation or human-in-the-loop correction. Misclassifications may be masked by plausible-sounding explanations."`
  - **關鍵瑕疵：**
    1. 草稿將 `"quantitative coherence validation"`（定量語意連貫性驗證）縮寫為「缺乏定量驗證」，與前句剛提出的 F1 = 0.95 定量基準產生表面矛盾。
    2. 未標明 BBC 新聞資料集邊界、有種子/無種子模式差異，亦未點出其 F1=0.95 僅與單輪 GPT-4.1 持平。
    3. 直接將（尚未同儕審查之 arXiv 預印本）新聞主題建模系統限制，跨領域推論為碩士論文教學須建構「漸進式 Agent 鷹架（RQ1）」之直接證據，跳躍過大。
- **具體修正建議：** 修正為：「在預印本實驗中，多代理主題建模架構 Agentopic 於 BBC 新聞語料之有種子分類任務取得 F1 = 0.95（優於 LDA 0.93、與單輪 GPT-4.1 持平，逼近 BERTopic 0.98），並在無種子模式下生成跨六階層 2,045 個主題與自然語言解釋；然而該系統尚缺乏流程內的定量連貫性驗證（quantitative coherence validation）與人機迴圈（Human-in-the-loop）修正機制，致使誤判易被看似合理的解釋掩蓋（Kok-Shun et al., 2026）。此類技術侷限亦啟發本研究在導入教育場域時，應為碩士生設計具人類查核關卡之漸進式 Agent 鷹架（RQ1）。」並刪除 `[EV-03]` 標籤。

---

### 段落二：探索迷航、認知負荷與人機共享調節（RQ2）

#### `[C-06]` 段落二主題句：生成式 AI、認知負荷與探索迷航／長期超載
- **草稿原文：** 「其次，導入生成式 AI 並不必然持續降低認知負荷，缺乏結構錨定與共享調節易誘發探索迷航與長期超載。」
- **判定：** **`[推論過度]`**
- **獨立原文比對依據：**
  - 檢視本段所引三篇文獻（Wu & Yu, 2024; Li et al., 2025; Sharma et al., 2024），**均未實際將「認知負荷（Cognitive Load）」作為生成式 AI 介入之實證測量變項**：Wu & Yu (2024) 納入的是 2023 年前傳統／ML 聊天機器人研究且僅於討論段推論資訊超載；Li et al. (2025) 僅質性提及 BASS 審閱文件量較大；Sharma et al. (2024) 綜整的是 ADLEs 之 SRL/SSRL。
- **具體修正建議：** 建議改寫為理論綜整命題，例如：「其次，既有教育科技與人機互動文獻亦提示，導入 AI 輔助工具未必能單向且持續地改善學習歷程；若缺乏結構錨定與調節機制，學習者可能面臨探索不確定性、審閱負荷或長期效益遞減等風險。」

#### `[C-07]` Wu & Yu (2024) 後設分析篇數、主要效果量與高等教育調節效果
- **草稿原文：** 「24 篇實驗之後設分析（含 18 篇高等教育樣本）證實，AI 聊天機器人對學習成效（$ES = 0.964$）、動機（$ES = 1.020$）、自我效能（$ES = 1.206$）與焦慮緩解（$ES = -0.715$）具顯著效益，以高等教育獲益最鉅（$ES = 1.079$）；」（Wu & Yu, 2024）`[EV-04]`
- **判定：** **`[疑似錯引]`**
- **獨立原文比對依據：**
  - `2023_Wu_Do_AI_chatbots_improve_students_lea_chunk_24`（Page 24，Appendix A）：經逐筆核對附錄 A 共 24 篇納入研究之 `Education level` 欄位：**Primary education 佔 3 篇**（Hwang et al., 2022; Jeon, 2021; Liu, Liao et al., 2022）、**Secondary education 佔 2 篇**（Han, 2020; Mageira et al., 2022）、**Higher education 實為 19 篇**（24 − 3 − 2 = **19**），**而非草稿與 `_evidence_list.md` 所載之「18 篇」**。
  - `2023_Wu_Do_AI_chatbots_improve_students_lea_chunk_10`–`chunk_12`（Pages 10–12，Table 1 & Table 2）：
    - `$ES = 0.964$` 為 **Overall learning outcomes**（整體學習成果，匯總 42 個效果量），而 **Learning performance**（學習表現）之效果量為 `$ES = 1.028$`（95% CI [0.580, 1.476]）。草稿以「學習成效（$ES = 0.964$）」稱之，易與「學習表現」混淆。
    - 動機 $ES = 1.020$、自我效能 $ES = 1.206$、焦慮 $ES = -0.715$、高等教育 $ES = 1.079$ 皆核對無誤。
  - `2023_Wu_Do_AI_chatbots_improve_students_lea_chunk_14`–`chunk_15`（Pages 14–15）& `chunk_18`（Page 18）：作者明確指出整體成果（$p < .001$）、學習表現（$p = .001$）、自我效能（Egger $p = .021$）與高等教育（$p < .001$）存在**顯著發表偏誤（publication bias）**，且檢索截於 2023 年 1 月 4 日，納入之 24 篇研究**尚未包含 ChatGPT 等大型生成式 AI**（`chunk_18`: *"there is a notable paucity of empirical research focusing specifically on the use of ChatGPT in education"*）。
- **具體修正建議：**
  1. 將「含 18 篇高等教育樣本」更正為 **「含 19 篇高等教育樣本」**。
  2. 將「學習成效（$ES = 0.964$）」精確區分為「整體學習成果（$ES = 0.964$；其中學習表現 $ES = 1.028$）」。
  3. 補註「該研究納入者多為前 ChatGPT 時期之對話式 AI 聊天機器人，且整體與高等教育子群體存在發表偏誤風險，詮釋時應審慎（Wu & Yu, 2024）」。

#### `[C-08]` Wu & Yu (2024) 介入達 10 週以上之效果量衰減與機制歸因
- **草稿原文：** 「然介入達 10 週以上時，效果量由 $ES = 1.179$ 驟降至 $ES = 0.492$，反映新奇效應消退與資訊超載風險（Wu & Yu, 2024）[EV-04]。」
- **判定：** **`[推論過度]`**
- **獨立原文比對依據：**
  - `2023_Wu_Do_AI_chatbots_improve_students_lea_chunk_12`–`chunk_13`（Pages 12–13，Table 2）：`< 10 weeks` 之效果量確實為 `ES = 1.179`（95% CI [0.752, 1.606]），`≥ 10 weeks` 之效果量確實為 `ES = 0.492`（95% CI [0.046, 0.937]）。
  - `2023_Wu_Do_AI_chatbots_improve_students_lea_chunk_17`（Page 17）：`"It could be explained by the argument that the novelty effects... Once the novelty effect of AI chatbots has worn off, it would probably be difficult for students to sustain learning interests... Additionally, students were more likely to experience information overload when using AI chatbots for a long time."`
  - **關鍵瑕疵：** 「新奇效應消退」與「資訊超載」並**非**該後設分析實際編碼或統計檢驗的中介／調節變項，僅屬作者在討論段（Page 17）引述既有文獻提出之**事後推論解釋**（且 `< 10 weeks` 組有顯著發表偏誤 $p = .001$ 而 `≥ 10 weeks` 組無顯著偏誤 $p = .066$，亦可能擴大兩組效果量落差）。草稿寫成「反映……」，將推測性解釋表述為實證因果機制。
- **具體修正建議：** 修正為：「然當介入達 10 週以上時，效果量由短期之 $ES = 1.179$ 降至 $ES = 0.492$；作者推論此長期衰減可能與新奇效應消退及長期互動衍生之資訊超載有關（Wu & Yu, 2024）。」並刪除 `[EV-04]` 標籤。

#### `[C-09]` Li et al. (2025) 探索迷航前測數據（38%、31%）與純無監督 LLM 逐字複述
- **草稿原文：** 「人機主題探索實驗（$N = 120$）進一步揭示，缺乏主題結構錨定時，受試者於探索初期高度迷航（前測回答『我不知道』於兩語料分別達 38% 與 31%），且純無監督 LLM 易誘發逐字複述模型描述之表層理解（TopicGPT 13%、LLooM 5%）；」（Li et al., 2025）
- **判定：** **`[疑似錯引]`**
- **獨立原文比對依據：**
  - `2025_Li_Large_Language_Models_Struggle_to_D_chunk_1`（Page 1）、`chunk_3`–`chunk_4`（Pages 3–4）：`"Users answer the same set of question using only their prior knowledge in the pretest and with assistance from topics generated by their assigned model in the posttest."` —— **在「前測（pretest）」階段，所有受試者皆未使用任何 LLM 或主題模型工具，亦未瀏覽語料，純粹憑先備知識回答問題！**
  - `2025_Li_Large_Language_Models_Struggle_to_D_chunk_8`（Page 8）：`"Bills users initially demonstrated higher uncertainty, with 38% responding “I don’t know” during pre-test (31% for Sci-Fi). In post-test, some participants (TopicGPT: 13%, LLooM: 5%, BASS: 7%) recited topic descriptions verbatim, showing limited comprehension and originality."`
  - **兩項嚴重瑕疵：**
    1. **誤植實驗基準線：** 前測 38% 與 31% 的「我不知道」是受試者在**無工具輔助、僅憑個人記憶**面對陌生美國國會法案／科幻語料問題的基線不確定性，**絕非**「缺乏主題結構錨定進行 AI 探索時的迷航表現」（此誤讀可追溯至 `_outline_plan.md` 第 49 行並沿襲至草稿）。
    2. **選擇性遺漏：** 原文明確記載 **BASS（人類監督組）後測亦有 7% 出現逐字複述**（高於 LLooM 的 5%），草稿僅列 TopicGPT 13% 與 LLooM 5% 並歸因於「純無監督 LLM」，構成選擇性呈現證據。
- **具體修正建議：** 徹底刪除將前測 38%/31% 解釋為「探索迷航」的錯誤連結，改為忠實呈現前後測設計與後測發現：「一項跨兩語料庫（$N = 120$）之人機主題探索實驗顯示，受試者在僅憑先備知識的前測階段具高度不確定性（於兩語料分別有 38% 與 31% 回答『我不知道』）；導入模型輔助後測後，雖各組作答一致性與品質均顯著提升，但仍出現部分受試者逐字複述 LLM 生成主題描述之表層理解現象（TopicGPT 13%、LLooM 5%、BASS 7%），且無監督 LLM 在領域抽象資料（如 Sci-Fi）中易產生過度寬泛或幻覺標籤（Li et al., 2025）。」

#### `[C-10]` Li et al. (2025) BASS 人工偏好勝率與審閱負荷
- **草稿原文：** 「結合人類監督與主動學習選樣（BASS）雖獲最高人工偏好勝率（0.496 與 0.385），惟缺明確停止準則仍加重審閱負荷（Li et al., 2025）[EV-05]。」
- **判定：** **`[通過]`**
- **獨立原文比對依據：**
  - `2025_Li_Large_Language_Models_Struggle_to_D_chunk_7`（Page 7, Fig. 3）：Bradley-Terry 偏好強度（Strengths/Parameters）於兩語料中 BASS 皆居冠（Bills: `0.496` vs. TopicGPT 0.360, LLooM 0.105, LDA 0.039；Sci-Fi: `0.385` vs. LLooM 0.258, LDA 0.197, TopicGPT 0.159）。
  - `2025_Li_Large_Language_Models_Struggle_to_D_chunk_8`（Page 8）：`"A drawback of the human supervision loop in BASS is that users struggle to determine when to stop the generation process, as stopping criteria are undefined. Reviewing documents with LLM-generated suggestions can be overwhelming, as users must read through more documents than unsupervised methods, even with LLM assistance."`
- **具體修正建議：** 數據與限制忠實；建議將「人工偏好勝率」微調為更精確的「Bradley-Terry 人工偏好強度參數（0.496 與 0.385）」，並刪除 `[EV-05]` 標籤（另參考文獻書目缺失待補，詳見第三節 `[R-05]`）。

#### `[C-11]` Sharma et al. (2024) 系統性回顧計數與 RQ2 連結
- **草稿原文：** 「系統性回顧 59 篇適應性數位學習研究（47 篇屬高等教育）亦發現，43 篇未觸及社會共享調節（SSRL），僅 4 篇導入 AI 或代理人，且極少追蹤自我評估（3 篇）與求助行為（2 篇）（Sharma et al., 2024）[EV-06]，顯示亟需歷時探究碩士生動機、檢索策略與認知負荷之動態轉變（RQ2）。」
- **判定：** **`[通過]`**
- **獨立原文比對依據：**
  - `2024_Sharma_Self‐regulation_and_shared_regulati_chunk_10`（Page 10）：正文與圖 1 確認納入分析 **59 篇**實證研究（註：該篇論文 Page 1 Abstract 誤植為 38 papers，係原作者期刊版編輯疏漏，正文與全部圖表計數皆以 59 篇為準）。
  - `2024_Sharma_Self‐regulation_and_shared_regulati_chunk_17`（Page 16）& `chunk_28`（Page 27）：**47 篇**為大學／高等教育樣本（其中 **40 篇為大學部**、3 篇研究所、1 篇碩士生、3 篇未標明層級）。
  - `chunk_25`（Page 24）：**43 篇**未聚焦於社會共享調節技能（shared self-regulation；另有 40 篇未涵蓋 SSRL 面向）。
  - `chunk_30`（Page 29）：僅 **4 篇**（4 out of 59）使用 AI 或代理人（Harley et al., 2017; Kumar, 2021; Lee et al., 2021; Xia et al., 2023）。
  - `chunk_27`（Page 26）：僅 **3 篇**聚焦自我評估歷程、僅 **2 篇**聚焦求助行為。
- **具體修正建議：** 核心實證計數全數精確；惟建議補註「該 47 篇高教研究中多達 40 篇為大學部學生、僅 1 篇明確聚焦碩士生」，並調整句尾過渡，說明係該文獻揭示「歷程性調節監控與 AI/XAI 透明化設計缺口」，據此引出本研究進一步探究碩士生動機、檢索策略與認知負荷歷程之必要性（RQ2），並刪除 `[EV-06]` 標籤。

---

### 段落三：幻覺、過度依賴與認識論障礙（RQ3）

#### `[C-12]` 段落三主題句：研究生協作產出文獻探討之雙重障礙
- **草稿原文：** 「最後，研究生與 AI 協作產出文獻探討時，學生端素養落差與模型端流暢度陷阱交織，衍生深層質性與認識論障礙。」
- **判定：** **`[推論過度]`**
- **獨立原文比對依據：** 本段引用之兩篇文獻中，Zhou et al. (2024) 研究商學院創業教育課程學生一般性 AI 使用經驗，Hämäläinen et al. (2023) 研究 Prolific 群眾工作者辨識 GPT-3 合成電玩心得之實驗，**皆未直接觀察「研究生與 AI 協作產出文獻探討」情境**。
- **具體修正建議：** 建議調整為問題導向之理論綜整句，例如：「最後，在高等教育學習者與生成式 AI 協作的歷程中，使用者端 AI 素養落差與模型端高流暢度陷阱交織，對文獻探討等高度仰賴批判反思之學術任務構成潛在的質性與認識論障礙。」

#### `[C-13]` Zhou et al. (2024) 高等教育混合研究實證數據
- **草稿原文：** 「包含碩士班研究生在內的高等教育混合研究（$N = 28$）顯示，雖已有 20% 學生用 ChatGPT 摘要論文，卻有 75% 受訪者曾遇 AI 錯誤或誤導資訊，75% 對 AI 趨勢認知有限，42% 憂心資料隱私，且 25% 認為過度依賴削弱批判思考與概念深度理解（Zhou et al., 2024）[EV-07]。」
- **判定：** **`[通過]`**
- **獨立原文比對依據：**
  - `2024_Zhou_Unveiling_Students’_Experiences_and_chunk_7`（Page 5）：$N = 28$ 位英國倫敦瑪麗王后大學商學院創業教育課程之 **undergraduate and postgraduate students**（16 人填答問卷、12 人進行半結構訪談；註：原文分塊未揭露 postgraduate 中碩士生與博士生之細分或實際人數比例）。
  - `chunk_13`（Page 7）：20% 學生使用 ChatGPT 等工具摘要長篇學術文章與論文。
  - `chunk_18`（Page 12）：75% 訪談受訪者（during the interviews）曾遇 AI 錯誤或誤導資訊。
  - `chunk_20`（Page 14）：75% 學生對當前 AI 趨勢認知有限。
  - `chunk_19`（Page 13）：42% 學生擔憂資料隱私。
  - `chunk_17`–`chunk_18`（Pages 11–12）：25% 使用 AI 學習的學生認為過度依賴會導致對課堂概念缺乏深入理解並削弱批判性思考。
- **具體修正建議：** 統計百分比皆核對無誤；建議將「包含碩士班研究生在內」修正為與原文完全相符之「涵蓋大學部與研究所學生（undergraduate and postgraduate）」，並註明係「單一英國商學院創業教育課程之小樣本探索性混合研究」，刪除 `[EV-07]` 標籤。

#### `[C-14]` Hämäläinen et al. (2023) 實驗一與實驗二：辨識率、人性化評價與虛構細節
- **草稿原文：** 「此障礙亦源自模型底層機制：人機互動實驗（$N = 155$）揭露，人類辨識 GPT-3 文本正確率僅 40.45%（低於隨機水準），甚至評其較人類更具人性化（$t(154) = -2.52, p = .013, d = -0.2$），且模型能編造通順卻虛構的細節，非深諳領域知識者極難察覺；」（Hämäläinen et al., 2023）
- **判定：** **`[通過]`**
- **獨立原文比對依據：**
  - `2023_Hämäläinen_Evaluating_Large_Language_Models_in_chunk_4`（Page 4）：最終有效樣本 $N = 155$（Prolific 英文流利成人，幾乎無 NLP 專家）。
  - `chunk_6`（Page 6）：辨識 GPT-3 文本為 AI 所寫之平均正確率僅 `40.45%`（95% CI: 38.01%–42.89%），低於隨機猜測水準（50%）。
  - `chunk_7`（Page 6）：單樣本 $t$ 檢定顯示 GPT-3 文本被評為較人類文本更具人性化（$d' = -0.15$，$t(154) = -2.52, p = 0.013, d = -0.2$）。
  - `chunk_10`（Page 9，Table 4）& `chunk_27`（Page 13）：實驗二識別出虛構遊戲／玩法等錯誤（Imaginary game or gameplay 佔異常 7.6%）；討論段明確指出 `"A particularly difficult error category is factual errors that cannot be detected based on superficial qualities of the generated text, but instead require domain knowledge about the discussed topics."`
  - **附記（`_evidence_list.md` 錨點勘誤）：** `_evidence_list.md` 第 182 行引用之英文句標註出自 `chunk_8`（Page 7），經核對 `vector_index.json` 該段 `chunk_8` 僅含圖 3 與 5.1 節方法，實際支撐句位於 `chunk_10`（Page 9）與 `chunk_27`（Page 13）。
- **具體修正建議：** 統計數值與論點完全相符；建議於句中補註該實驗情境為「GPT-3 生成之電玩藝術體驗合成問卷敘述」，以明確限定研究脈絡。

#### `[C-15]` Hämäläinen et al. (2023) 多樣性衰竭與外推至研究生文獻探討瓶頸（RQ3）
- **草稿原文：** 「同時，經使用者回饋微調（InstructGPT 系列）之模型雖提升平均品質，卻引發『多樣性衰竭』，178 筆回應中有 151 筆收斂至單一項目（真實人類資料僅 7 筆）（Hämäläinen et al., 2023）[EV-08]。高流暢度幻覺與同質化傾向，正揭示研究生亟待克服之人機協作質性瓶頸（RQ3）。」
- **判定：** **`[推論過度]`**
- **獨立原文比對依據：**
  - `2023_Hämäläinen_Evaluating_Large_Language_Models_in_chunk_26`–`chunk_27`（Pages 12–13）& `chunk_28`（Page 14，Table 6）：`text-davinci-002`（基於經使用者回饋微調之 InstructGPT 系列）在 178 筆回應中有 **151 筆**討論同一款遊戲 *Journey*（真實人類資料僅 **7 筆**），展現明顯較低之多樣性（less diversity / low recall / diversity problems）。
  - `2023_Hämäläinen_Evaluating_Large_Language_Models_in_chunk_2`（Page 2）& `chunk_30`（Page 16）：作者明確自我設限：`"We only examined one HCI context: art experiences in video games, thus the generalizability of our results is unclear."` 與 `"We make no claims about the generalizability of our results to all the other possible use cases"`。
  - **關鍵瑕疵：** (1) 原文並未出現 `"diversity collapse"` 專有名詞，草稿加上引號稱「多樣性衰竭」易誤導為原文術語；(2) 將早期 GPT-3 單一電玩體驗合成資料案例之結果，直接斷言其「揭示研究生亟待克服之人機協作質性瓶頸（RQ3）」，跨越了原作者明確聲明的推論邊界（模型世代差異、合成資料生成 vs. 學術文獻綜整任務差異）。
- **具體修正建議：** 移除「多樣性衰竭」之引號或改為「內容多樣性大幅萎縮（或稱多樣性下降）」，並將尾句改為啟發性推論：「儘管該實驗僅檢驗 GPT-3 生成合成問卷資料之單一 HCI 情境，其揭示之『高流暢度掩蓋事實捏造』與『回饋微調誘發內容同質化』兩項認識論風險，仍為本研究進一步檢視碩士生在真實文獻探討場域中是否遭遇類似人機協作質性瓶頸（RQ3）提供了關鍵警示。」並刪除 `[EV-08]` 標籤。

---

## 三、參考文獻（APA 格式與原文書目一致性）稽核明細

| 編號 | 參考文獻條目 | 判定 | 原文比對依據 (`vector_index.json`) 與修正建議 |
| :--- | :--- | :---: | :--- |
| `[R-01]` | Atkinson, C. F. (2024)... *Social Science Computer Review*, *42*(2), 376–393. | **`[通過]`** | 與 `2024_Atkinson_..._chunk_1`（Page 1）作者、年份、篇名、卷期頁碼及 DOI 完全一致。 |
| `[R-02]` | Bolaños, F., Salatino, A., Osborne, F., & Motta, E. (2024)... *Artificial Intelligence Review*, *57*, 259. | **`[通過]`** | 與 `2024_Bolaños_..._chunk_1`（Page 1）完全一致（原文 PDF 分塊未印出 DOI，可選擇於出版前自 Springer 官網補齊）。 |
| `[R-03]` | Hämäläinen, P., Tavast, M., & Kunnari, A. (2023)... *CHI ’23* (pp. 1–19). ACM. | **`[通過]`** | 與 `2023_Hämäläinen_..._chunk_1`（Page 1）作者、年份、篇名、會議名稱、頁碼與 DOI 完全一致。 |
| `[R-04]` | Kok-Shun, B. V., Chan, J., Peko, G., & Sundaram, D. (2026)... arXiv:2605.00833v1. | **`[通過]`** | 與 `2026_Kok-Shun_..._chunk_1`（Page 1）書目資訊一致；惟屬 **arXiv 預印本（2026 年 4 月）**，納排資格須由 PI 裁決（見 Gate 2）。 |
| `[R-05]` | Li, Z., Calvo-Bartolomé, L., Hoyle, A., Xu, P., Stephens, D., Dima, A., Fung, J. F., & Boyd-Graber, J. (2025)... | **`[證據不足]`** | `2025_Li_..._chunk_1`–`chunk_20` 全文均未載明發表年份、期刊／會議名稱、頁碼、arXiv 編號或 DOI；「2025」僅推測自檔名。須補查正式發表出處（如 ACL / EMNLP / NAACL / arXiv 編號）方可符合 APA 規範與 `PROJECT.md` 納排檢核。 |
| `[R-06]` | Sharma, K., Nguyen, A., & Hong, Y. (2024)... *British Journal of Educational Technology*, *55*, 1398–1436. | **`[通過]`** | 與 `2024_Sharma_..._chunk_1`（Page 1）完全一致。 |
| `[R-07]` | Wu, R., & Yu, Z. (2024)... *British Journal of Educational Technology*, *55*, 10–33. | **`[通過]`** | 與 `2023_Wu_..._chunk_1`（Page 1）及 `chunk_23`（Page 23 `How to cite this article`）完全一致；草稿未誤隨檔名寫為 2023，年份處理正確。 |
| `[R-08]` | Zhou, X., Zhang, J., & Chan, C. (2024)... *Journal of University Teaching and Learning Practice*, *21*(6). | **`[通過]`** | 與 `2024_Zhou_..._chunk_1`（Page 1）引註格式完全一致（建議出版前補查該篇之文章編號或 DOI）。 |

---

## 四、HITL Gate 2（人類 PI 終局裁決待辦事項）

在核准進入下一階段定稿前，請人類研究者（PI）針對以下 **5 項關鍵裁決事項** 做出最終決定：

1. **必須修正之 3 項事實／歸屬錯引（Blocked Issues）：**
   - **`[C-09]` Li et al. (2025) 實驗基準線誤讀：** 38% 與 31%「我不知道」是受試者在**完全未使用 AI 工具**的前測基線，不可作為「無結構錨定探索迷航」的證據；且須決定是否補回人類監督組 BASS 亦有 7% 逐字複述之對照數據。
   - **`[C-07]` Wu & Yu (2024) 樣本數誤植與指標混稱：** 須將「18 篇高等教育樣本」更正為 **19 篇**，並區分整體學習成果（$ES = 0.964$）與學習表現（$ES = 1.028$）。
   - **`[C-02]` Bolaños et al. (2024) 二手引用錯置：** 須將 43%、SUS 66–77、37% 明確歸屬回 **Van Altena et al. (2019)**（81 位研究者調查），而非 Bolaños 盤點 21 款工具之直接實測結果。

2. **文獻納排標準合規裁決（對照 `PROJECT.md` 第 4 節「2022–2026 年 SSCI / SCI 期刊或頂級教育科技研討會」）：**
   - **`Kok-Shun et al. (2026)`** 係 `arXiv:2605.00833v1` 預印本（尚未經同儕審查，且為 BBC 新聞資料集研究）；**`Li et al. (2025)`** 目前缺少發表載體資訊，無法確認是否屬同儕審查期刊／會議或預印本。請 PI 裁決：兩篇是否核准破例保留作為「方法／技術接口實證」，或要求補齊發表出處／替換為已發表文獻？

3. **研究對象與任務情境之外推尺度裁決（`[C-03]`, `[C-05]`, `[C-13]`, `[C-15]`）：**
   - 本節核心 8 篇實證研究中，僅 `Sharma et al. (2024)` 含 1 篇碩士生與 3 篇研究生研究（其餘 40 篇為大學部）、`Zhou et al. (2024)` 含未明示比例之研究所生（且限於商學院創業課），其餘皆為一般研究者、新聞資料集、電玩合成心得或前 ChatGPT 聊天機器人。請 PI 裁決：是否同意採用本報告建議之「情境限定＋啟發推論」語氣改寫，或需額外補檢 1–2 篇**直接以碩士／博士研究生文獻探討為對象**之實證研究？

4. **大綱既有議題取捨確認（`Sycophancy` 討好傾向）：**
   - `_outline_plan.md` 段落三原規劃探討 RLHF 衍生之 **討好傾向（Sycophancy）**（擬引 `2024_Giannakos`、`2024_Kulkarni`），現行初稿已轉向 `Zhou (2024)` 與 `Hämäläinen (2023)` 之幻覺偵測率與同質化。請 PI 確認現行取捨即可，抑或仍需補檢上述兩篇以支撐「討好傾向」論點。

5. **編輯與格式清理：**
   - 請確認定稿時移除所有內部追蹤標籤（`[EV-01]`–`[EV-08]`），並對 `Li et al. (2025)`、`Bolaños et al. (2024)`、`Zhou et al. (2024)` 進行 DOI／發表載體補齊（若引用外部網路查證結果，須由人類 PI 核可後方可寫入書目）。
