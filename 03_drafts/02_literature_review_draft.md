## 2.1 生成式 AI 與自主代理（LLM Agents）導入高等教育文獻探討與自主學習之認知鷹架及關鍵瓶頸

生成式 AI 導入高等教育文獻探討正從單輪輔助邁向多步驟自主代理工作流（Agentic Workflow），惟現有工具仍偏重前端篩選，尚未形成支援跨篇綜整的漸進式認知鷹架。實證盤點 21 款系統性文獻回顧（SLR）工具顯示，19 款集中於篩選（17 款僅支援篩選），僅 4 款支援資料萃取，且常因可用性不佳（43%，SUS 66–77 分）、功能不足（37%）與工作流不相容（37%）遭停用；11 款新興大型語言模型（LLM）工具亦受限於提示詞波動與幻覺，現僅較助益碩士生撰寫短篇論文（Bolaños et al., 2024）[EV-01]。針對最耗時且易受主觀偏見影響之「資料綜整與抽象化」，結合無監督主題建模（LDA）與演繹質性分析（DQA）可使 AI 擔任支援性編碼工具，然輸出仍受制於前置品質，須由人類居於詮釋中心（Atkinson, 2024）[EV-02]。多代理架構 Agentopic 雖取得 F1 = 0.95（優於 LDA 0.93、逼近 BERTopic 0.98）並生成跨六階層 2,045 個語意主題與解釋，卻缺乏定量驗證與人機迴圈（Human-in-the-loop）校正，使誤判易被看似合理的解釋掩蓋（Kok-Shun et al., 2026）[EV-03]，凸顯建構具人類查核關卡之漸進式 Agent 鷹架的必要性（RQ1）。

其次，導入生成式 AI 並不必然持續降低認知負荷，缺乏結構錨定與共享調節易誘發探索迷航與長期超載。24 篇實驗之後設分析（含 18 篇高等教育樣本）證實，AI 聊天機器人對學習成效（$ES = 0.964$）、動機（$ES = 1.020$）、自我效能（$ES = 1.206$）與焦慮緩解（$ES = -0.715$）具顯著效益，以高等教育獲益最鉅（$ES = 1.079$）；然介入達 10 週以上時，效果量由 $ES = 1.179$ 驟降至 $ES = 0.492$，反映新奇效應消退與資訊超載風險（Wu & Yu, 2024）[EV-04]。人機主題探索實驗（$N = 120$）進一步揭示，缺乏主題結構錨定時，受試者於探索初期高度迷航（前測回答「我不知道」於兩語料分別達 38% 與 31%），且純無監督 LLM 易誘發逐字複述模型描述之表層理解（TopicGPT 13%、LLooM 5%）；結合人類監督與主動學習選樣（BASS）雖獲最高人工偏好勝率（0.496 與 0.385），惟缺明確停止準則仍加重審閱負荷（Li et al., 2025）[EV-05]。系統性回顧 59 篇適應性數位學習研究（47 篇屬高等教育）亦發現，43 篇未觸及社會共享調節（SSRL），僅 4 篇導入 AI 或代理人，且極少追蹤自我評估（3 篇）與求助行為（2 篇）（Sharma et al., 2024）[EV-06]，顯示亟需歷時探究碩士生動機、檢索策略與認知負荷之動態轉變（RQ2）。

最後，研究生與 AI 協作產出文獻探討時，學生端素養落差與模型端流暢度陷阱交織，衍生深層質性與認識論障礙。包含碩士班研究生在內的高等教育混合研究（$N = 28$）顯示，雖已有 20% 學生用 ChatGPT 摘要論文，卻有 75% 受訪者曾遇 AI 錯誤或誤導資訊，75% 對 AI 趨勢認知有限，42% 憂心資料隱私，且 25% 認為過度依賴削弱批判思考與概念深度理解（Zhou et al., 2024）[EV-07]。此障礙亦源自模型底層機制：人機互動實驗（$N = 155$）揭露，人類辨識 GPT-3 文本正確率僅 40.45%（低於隨機水準），甚至評其較人類更具人性化（$t(154) = -2.52, p = .013, d = -0.2$），且模型能編造通順卻虛構的細節，非深諳領域知識者極難察覺；同時，經使用者回饋微調（InstructGPT 系列）之模型雖提升平均品質，卻引發「多樣性衰竭」，178 筆回應中有 151 筆收斂至單一項目（真實人類資料僅 7 筆）（Hämäläinen et al., 2023）[EV-08]。高流暢度幻覺與同質化傾向，正揭示研究生亟待克服之人機協作質性瓶頸（RQ3）。

---

### 參考文獻（References）

Atkinson, C. F. (2024). Cheap, Quick, and Rigorous: Artificial Intelligence and the Systematic Literature Review. *Social Science Computer Review*, *42*(2), 376–393. https://doi.org/10.1177/08944393231196281

Bolaños, F., Salatino, A., Osborne, F., & Motta, E. (2024). Artificial intelligence for literature reviews: opportunities and challenges. *Artificial Intelligence Review*, *57*, 259.

Hämäläinen, P., Tavast, M., & Kunnari, A. (2023). Evaluating Large Language Models in Generating Synthetic HCI Research Data: a Case Study. In *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI ’23)* (pp. 1–19). ACM. https://doi.org/10.1145/3544548.3580688

Kok-Shun, B. V., Chan, J., Peko, G., & Sundaram, D. (2026). *Agentopic: A Generative AI Agent Workflow for Explainable Topic Modeling*. arXiv preprint arXiv:2605.00833v1.

Li, Z., Calvo-Bartolomé, L., Hoyle, A., Xu, P., Stephens, D., Dima, A., Fung, J. F., & Boyd-Graber, J. (2025). *Large Language Models Struggle to Describe the Haystack without Human Help: A Social Science-Inspired Evaluation of Topic Models*.

Sharma, K., Nguyen, A., & Hong, Y. (2024). Self-regulation and shared regulation in collaborative learning in adaptive digital learning environments: A systematic review of empirical studies. *British Journal of Educational Technology*, *55*, 1398–1436. https://doi.org/10.1111/bjet.13459

Wu, R., & Yu, Z. (2024). Do AI chatbots improve students learning outcomes? Evidence from a meta-analysis. *British Journal of Educational Technology*, *55*, 10–33. https://doi.org/10.1111/bjet.13334

Zhou, X., Zhang, J., & Chan, C. (2024). Unveiling students’ experiences and perceptions of Artificial Intelligence usage in higher education. *Journal of University Teaching and Learning Practice*, *21*(6).
