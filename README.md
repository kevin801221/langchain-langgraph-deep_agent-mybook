# 從 LangGraph 到 Deep Agents

### 用 Python 親手打造你自己的 Agent Harness — 最後做出一個你自己的 **Claude Code 式** coding agent

![GitHub Repo stars](https://img.shields.io/github/stars/kevin801221/langchain-langgraph-deep_agent-mybook?style=social)
![Code License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)
![Text License: CC BY-NC 4.0](https://img.shields.io/badge/Text-CC%20BY--NC%204.0-lightgrey.svg)
![Python](https://img.shields.io/badge/Python-3.11–3.13-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.7.0-1C3C3C)
![LangGraph](https://img.shields.io/badge/LangGraph-1.3.5-1C3C3C)
![Deep Agents](https://img.shields.io/badge/deepagents-0.7.53-7C3AED)

## [阿琴的四十五分鐘｜十二堂故事實作課](STORY.md)

> 阿岑把三張合照攤在磨豆機旁邊。<br>
> 「我們一年辦三次內訓，你猜她上了幾次？」<br>
> 「三次啊。」<br>
> 「我也這樣填。昨天她打來，問我今年可不可以讓她上一次。」

你是半頁咖啡的工程師小安。明早九點以前，你得弄清楚為什麼三家店碰到麻煩，最後都會打給同一個人。

**[先玩序章，選一句你會回的訊息](STORY.md)**　·　[讀第 1 回](notebooks/Lab01_simple_graph.ipynb)　·　[直接試第 6 回物流危機](notebooks/Lab06_durable_dispatch.ipynb)　·　[拿 45 分鐘教案](STORY.md#帶進教室)

---

> 市面上多數教材只教 agent 技術堆疊的「其中一層」,而且片段化。
> 這本書把 **LangChain → LangGraph → Deep Agents** 三層**縱向打通**:
> 讀完你不只會「用」harness,還能**拆開它、客製它、除錯它、把它送上線**。

---

## 🗺️ 這本書在講什麼

```mermaid
graph TD
    DA["🚀 Deep Agents — harness<br/>規劃 · 虛擬檔案系統 · subagents · context 管理"]
    LC["🧩 LangChain — framework<br/>create_agent · middleware · tools · 抽象與整合"]
    LG["⚙️ LangGraph — runtime<br/>編排 · persistence · streaming · HITL · durable execution"]
    DA -->|建在其上| LC
    LC -->|建在其上| LG
```

會用 Deep Agents 的人很多,但**一旦行為不如預期就卡住**——因為不懂底下的 LangGraph。
本書帶你從 runtime 思維一路建到 harness,最後做出一個會讀寫檔案、會跑指令、有 approval 關卡、帶持久記憶與 skills 的**終端 coding agent**(對應官方開源的 Deep Agents Code / `dcode`)。

**本書帶你走完的路:**

```mermaid
flowchart LR
    P1["📂 Part I（本 repo 開源）<br/>手刻 LangGraph<br/>node·state·persistence·HITL"]
    P2["Part II<br/>LangChain 抽象<br/>create_agent·middleware"]
    P3["Part III<br/>Deep Agents harness<br/>規劃·檔案系統·subagents"]
    P4["🏆 壓軸<br/>打造你自己的<br/>Claude Code"]
    P1 --> P2 --> P3 --> P4
    style P1 fill:#16a34a,color:#fff
    style P4 fill:#7c3aed,color:#fff
```

> 📂 綠色那段(Part I)就是**本 repo 開源的部分**——整套旅程的起點與地基。

## 🆚 跟官方免費文件 / LangChain Academy 差在哪?

官方文件是「點狀」的——各層分開講,出了問題你不知道卡在哪一層。這本書的護城河是把三層**縱向打通**:

| | 官方文件 / 免費教程 | 📘 這本書 |
|---|---|---|
| **講法** | 按功能點狀講解,各層割裂 | 三層**縱向打通**,看得到 `create_agent` 背後展開成什麼 graph |
| **出問題時** | 不知道為什麼,只能卡住 | 教你**拆開 harness 除錯、客製、送上線** |
| **程式碼** | 片段、英文 | **18 章 + 12 個實作 Notebook**,繁中新手友好註解,版本鎖定可重現 |
| **踩坑** | 自己踩雷 | 🩸 **血淚教訓** callout,真實會痛的雷先幫你標好 |

## 👤 適合誰

- 用過 LLM / LangChain(會呼叫 API、做過簡單 chain 或 agent),想**真正精通、能做 production** 的中階開發者。
- 前置知識:熟 Python(type hints、async 概念)、懂 LLM / prompt 基本觀念。
- **不需要**先懂 LangGraph 或 Deep Agents——本書從 runtime 思維建起。

---

## ✅ 本 Repo 開源了什麼

這是全書的 **Part 0 + Part I（LangGraph 篇）**——agent 技術堆疊的「硬地基」,單獨拿來精通 LangGraph 也完全成立。

| 內容 | 說明 |
|---|---|
| 📖 [`manuscript/`](manuscript/) | **Ch01–18 正文**(繁體中文),每章:本章目標 → 概念圖解 → 最小可跑範例 → 常見坑 → 小結 → 練習 |
| 📓 [`notebooks/`](notebooks/) | **18 個章節 Notebook 與 12 個實作**,cell-by-cell 可跑、新手友好註解、附 `draw_ascii`/`draw_mermaid` 拓樸圖 |
| 🔬 [`deepagents-examples-guide/`](deepagents-examples-guide/) | **16 篇** LangChain 官方 Deep Agents 範例的**逐段(line-by-line)導讀** |

> 四種具名 callout 穿插全書:🩸 血淚教訓、💡 冷知識、⏱ 三秒判斷、🪞 對照閱讀(同件事在三層分別怎麼做)。

## 這期先玩哪一個專案？

- **想用書稿備課**　[備課助理](projects/book_assistant/) 直接搜尋 18 章正文，列出原文、章節與行號。再用 [Lab 09](notebooks/Lab09_editorial_skills.ipynb) 統一術語、[Lab 10](notebooks/Lab10_rubric_revision.ipynb) 練習審稿。
- **想串企業系統**　從 [Lab 05](notebooks/Lab05_mcp_inventory.ipynb) 啟動兩個 MCP 倉庫服務，再到 [Lab 06](notebooks/Lab06_durable_dispatch.ipynb) 模擬託運單建好卻收不到回覆的情況。
- **想判斷範例還能不能用**　先看 [8 個 GitHub 專案的查核紀錄](trend-research/)，再跑 [Lab 08](notebooks/Lab08_research_brief.ipynb)，學會處理封存專案和互相矛盾的來源。

## 快速開始

```bash
# 1. 安裝 uv（本書一律用 uv 管套件）
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. 在專案根目錄重建教學環境（建議 Python 3.12）
uv sync --locked --python 3.12

# 3. 啟動 JupyterLab
uv run --locked jupyter lab notebooks/
```

安裝後 Ch04–18 和 Lab 01–12 均可離線執行。Ch01–03、Ch05 的線上模式，以及 Lab 07、10、12 的 Gemini 選做段落需要安全設定 `GOOGLE_API_KEY`。選做段落預設關閉，填入 `MODEL_ID` 後才會傳送範例內容並產生費用。模型供應狀態請查 [Gemini 目錄](https://ai.google.dev/gemini-api/docs/models)。

## 《阿琴的四十五分鐘》技術索引

[依故事順序閱讀](STORY.md#十二回目錄)，或依下表挑一份 Notebook 獨立練習。每回都能改動案例條件，對照不同選擇的後果。

| 課堂活動 | 建議搭配 | 完成時能驗證什麼 |
|---|---|---|
| [01 最小條件圖](notebooks/Lab01_simple_graph.ipynb) | Ch04–05 | 固定亂數測到兩條路徑，含 0.5 邊界 |
| [02 多店客服查單](notebooks/Lab02_order_tool.ipynb) | Ch02、18 | 同訂單號、不同登入身分，工具只讀到本店資料 |
| [03 退款人工審核](notebooks/Lab03_refund_review.ipynb) | Ch08、11 | 兩筆申請反序核決，核准與拒絕各自回到正確案件 |
| [04 研究助理的寫入權限](notebooks/Lab04_report_permissions.ipynb) | Ch17、18 | 草稿寫入成功，來源目錄的寫入遭拒 |
| [05 雙倉庫存與調貨](notebooks/Lab05_mcp_inventory.ipynb) | Ch02、10 | 用 `langchain.mcp` 實際查詢兩倉，區分缺貨、未盤點與逾時 |
| [06 可恢復的物流派單](notebooks/Lab06_durable_dispatch.ipynb) | Ch08、09、11 | SQLite 重開連線後恢復，重試沒有重複出單 |
| [07 差旅補助知識庫](notebooks/Lab07_policy_rag.ipynb) | Ch16 | 限定角色與版本，引用原文，遇到衝突轉人工 |
| [08 平行研究簡報](notebooks/Lab08_research_brief.ipynb) | Ch06、15 | LangGraph Send 分派任務，核對真實 GitHub 快照 |
| [09 子代理與術語表](notebooks/Lab09_editorial_skills.ipynb) | Ch12、14 | 用 Deep Agents 的 task 委派校對，替換 SKILL.md 驗證譯名 |
| [10 教材退修與評分](notebooks/Lab10_rubric_revision.ipynb) | Ch15、18 | RubricMiddleware 區分退修成功與耗盡次數 |
| [11 PR 程式碼審查](notebooks/Lab11_pr_review.ipynb) | Ch05、18 | 比對 Python 語法樹，避免重複回報既有問題 |
| [12 門市營運分析](notebooks/Lab12_sales_analytics.ipynb) | Ch17、18 | 結構化報表與參數化 SQL，核對退款、排名與帳戶隔離 |

Lab 01 翻譯改編自 [LangChain Academy](https://github.com/langchain-ai/langchain-academy/blob/c91e13b761d58623e331d4019ede9d24157b342d/module-1/simple-graph.ipynb)，原作 MIT 聲明保留於末格。Lab 02–12 為本書自編。Lab 02、04、09、10 的離線模型由腳本或規則控制，測試的是工具呼叫與流程行為。各實作的範圍、資料來源與限制見 [選題紀錄](trend-research/README.md)。

### 教師備課與升版

2026-12-18 核對 PyPI 穩定版：[LangChain 1.7.0](https://pypi.org/project/langchain/1.7.0/)、[LangGraph 1.3.5](https://pypi.org/project/langgraph/1.3.5/)、[Deep Agents 0.7.53](https://pypi.org/project/deepagents/0.7.53/)。本次以 Python 3.12 驗證。

```bash
# 執行離線教材，輸出只留在記憶體
uv run --locked python scripts/check_notebooks.py

# 用書稿查問題，再執行備課助理測試
uv run --locked python projects/book_assistant/ask.py "resume 重跑整個節點"
uv run --locked python -m unittest discover -s projects/book_assistant -v

# 查詢 GitHub 的專案維護訊號（需網路）
uv run --locked python scripts/project_signals.py

# 備課時查詢新版，不會改動鎖檔
uv pip list --outdated
```

要升版時，先在 `pyproject.toml` 更新指定版本，執行 `uv lock`、`uv sync --locked`，再跑上面的測試。核對新版的工具輸入、狀態與權限行為後，將教材與鎖檔一起提交。線上章節需另外測試，注意模型費用。

---

## 📚 全書目錄（✅ 開源 ／ 🔒 完整版）

#### Part 0 — 起步與全局地圖　✅
- ✅ [Ch01　為什麼需要 agent 框架](manuscript/Ch01_為什麼需要agent框架.md)
- ✅ [Ch02　框架、runtime 與 harness 的分層地圖](manuscript/Ch02_框架runtime與harness的分層地圖.md)
- ✅ [Ch03　開發環境、套件與版本策略](manuscript/Ch03_開發環境套件與版本策略.md)

#### Part I — LangGraph 篇:用低層 runtime 親手打造 agent　✅
- ✅ [Ch04　用 LangGraph 思考:node、edge、state](manuscript/Ch04_用LangGraph思考.md)
- ✅ [Ch05　Graph API:StateGraph、節點與條件邊](manuscript/Ch05_GraphAPI.md)
- ✅ [Ch06　State 設計:schema、reducer 與 annotation](manuscript/Ch06_State設計.md)
- ✅ [Ch07　執行模型內幕:Pregel、super-step 與 channels](manuscript/Ch07_執行模型內幕Pregel.md)
- ✅ [Ch08　Persistence 與 checkpointer](manuscript/Ch08_Persistence與checkpointer.md)
- ✅ [Ch09　Durable execution 與 fault tolerance](manuscript/Ch09_DurableExecution與FaultTolerance.md)
- ✅ [Ch10　Streaming 與事件流](manuscript/Ch10_Streaming與事件流.md)
- ✅ [Ch11　Human-in-the-loop、interrupts 與 time travel](manuscript/Ch11_HumanInTheLoop與interrupts.md)
- ✅ [Ch12　Subgraphs 與模組化](manuscript/Ch12_Subgraphs與模組化.md)
- ✅ [Ch13　Functional API](manuscript/Ch13_FunctionalAPI.md)
- ✅ [Ch14　長期記憶與跨對話 store](manuscript/Ch14_長期記憶與跨對話store.md)
- ✅ [Ch15　Workflows vs Agents:常見編排模式](manuscript/Ch15_WorkflowsVsAgents編排模式.md)
- ✅ [Ch16　Agentic RAG](manuscript/Ch16_AgenticRAG.md)
- ✅ [Ch17　SQL agent](manuscript/Ch17_SQLagent.md)
- ✅ [Ch18　測試 LangGraph agent](manuscript/Ch18_測試LangGraphAgent.md)

#### Part II — 銜接篇:從手刻 graph 到 LangChain agent 抽象　🔒
`create_agent` 與 ReAct loop · models/messages/structured output · Tools 與 MCP · RAG（LangChain 層） · **Middleware（理解 harness 的鑰匙）** · context engineering · guardrails · 多代理 handoffs/router/subagents/skills · voice agent　_(Ch19–28)_

#### Part III — Deep Agents 篇:harness、應用與 coding agent 壓軸　🔒
`create_deep_agent` · planning · 虛擬檔案系統與 backends · filesystem permissions · subagents 與 context 隔離 · token 管理 · sandboxes 與 interpreters · skills 與 memory · MCP/A2A/ACP 整合 · 前端 UI · 三大實戰(deep research / 資料分析 / 內容生成)　_(Ch29–42)_
- 🔒🔥 **Ch43–44　壓軸:打造你自己的 Claude Code** — 一個會讀寫檔案、跑指令、有 approval、帶記憶與 skills 的終端 coding agent

#### Part IV — 生產與交付　🔒
LangSmith tracing · LangGraph Studio · 評估(eval) · 監控與告警 · 部署(managed vs 自架) · 多租戶/安全/成本 · CI/CD · 遷移 · Deep Agents vs Claude Agent SDK 選型　_(Ch45–53)_ ＋ 附錄 A–D

---

## 📕 想要完整版?

開源的 18 章帶你**手刻 LangGraph**。
但要把它**打通到 Deep Agents harness、做出你自己的 Claude Code、再送上 production**——那是 Part II–IV(35 章 + 附錄,約 600 頁)的事。其中 **Ch43–44 壓軸**,帶你從零做出一個會讀寫檔案、跑指令、有 approval 關卡、帶持久記憶與 skills 的終端 coding agent。

### 📬 完整版上線,第一個通知我

別只是默默 Watch——完整版開賣與**限時早鳥價**,我直接寄到你信箱:

👉 **[填這 30 秒表單,完整版上線馬上通知你 →](#)**

<!-- TODO(kevin): 用 Google 表單 / Tally / ConvertKit 建一個收 email 的表單，把上面的 (#) 換成連結 -->

_(也歡迎 ⭐ Star + 👀 Watch 本 repo,每次更新都會通知。)_

---

## ✍️ 撰寫約定

- **語言**:繁體中文正文,技術術語保留英文(state、checkpointer、middleware、harness…)。
- **套件管理**:一律 `uv`（用 `uv sync --locked` 統一安裝，Notebook 只檢查版本）。
- **模型**:線上 Notebook 以 **Gemini** 為主,並示範跨 provider 切換避免 lock-in。
- **版本鎖定**:核心依賴見 [pyproject.toml](pyproject.toml)，完整解析結果見 [uv.lock](uv.lock)。

## 📜 授權（雙軌）

- **程式碼**(notebook、code snippet):[MIT](LICENSE-CODE) — 隨意使用、修改、散布。
- **書稿文字**(Markdown 正文、導讀):[CC BY-NC 4.0](LICENSE) — 可自由分享、翻譯,但**請勿商業利用**。完整版及其商業授權權利由作者保留。

## 🙋 作者

Kevin（[@kevin801221](https://github.com/kevin801221)）

> 如果這本書幫到你,給顆 ⭐ 是對作者最好的鼓勵,也讓更多中文開發者看見它。
