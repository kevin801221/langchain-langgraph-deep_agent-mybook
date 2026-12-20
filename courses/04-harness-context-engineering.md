# 課程 4｜Harness 與 Context Engineering：用 Deep Agents、Skills 與 Middleware 打造可控數位員工（12 小時）

> **副標**：LLM 是 CPU，Harness 才是作業系統——縱向打通 LangGraph → LangChain → Deep Agents 三層抽象，用 Middleware、檔案權限邊界與 `SKILL.md` 把不可控的 AI 變成可靠數位員工。

---

## 一、課程基本資訊

- **總時數**：12 小時（4 個單元 × 3 小時）
- **目標學員**：已經會用現成 Agent 框架或 LLM API，但一遇到行為失控、Token 爆表、品質不穩就卡關的中進階開發者與 AI 平台工程師
- **先修要求**：具備 Python 與基礎 LLM / Agent 開發經驗（熟悉 LangGraph 基礎更佳）
- **開課熱度與定位**：**2026 最強差異化話題課**，直接承接產業從 Prompt Engineering 全面轉向 Context Engineering 與 Harness Engineering 的浪潮，也是全書核心護城河
- **核心環境**：Python 3.12 + `uv sync --locked`（LangChain 1.7.0 / LangGraph 1.3.5 / Deep Agents 0.7.53）

---

## 二、學完這門課，學員能帶走什麼？

1. **拆開高階 Agent 框架的黑盒**：看懂 `create_agent` 與 `create_deep_agent` 底層如何展開為 LangGraph，遇到怪異行為能直接定位問題出在模型、Context 還是 Harness。
2. **掌握 Middleware 品質與規則攔截機制**：不用把所有商業規則塞進超長 System Prompt，而是用確定性 Middleware（如 `RubricMiddleware`）做限次退修、預算停損與安全攔截。
3. **實作一套「可熱抽換職能」的數位員工 Harness**：具備虛擬檔案系統權限隔離（草稿區可寫、來源區禁止竄改）、可下載打包的「Agent 資料夾」結構與標準化 `SKILL.md` 任務手冊。

---

## 三、對應 Repo 現有素材（就緒度 70%）

| 類型 | 素材檔案 | 本課用途 |
|---|---|---|
| **書稿教材** | [`Ch02_框架runtime與harness的分層地圖.md`](../manuscript/Ch02_框架runtime與harness的分層地圖.md) ＋ `README.md` Part II/III 藍圖 | Unit 1 三層縱向架構對照 |
| **實戰 Lab** | [`Lab04_report_permissions.ipynb`](../notebooks/Lab04_report_permissions.ipynb) | Unit 3 研究助理寫入權限實驗（允許 vs 拒絕） |
| **實戰 Lab** | [`Lab09_editorial_skills.ipynb`](../notebooks/Lab09_editorial_skills.ipynb) | Unit 4 讀取與熱抽換 `SKILL.md` 校對子代理 |
| **實戰 Lab** | [`Lab10_rubric_revision.ipynb`](../notebooks/Lab10_rubric_revision.ipynb) | Unit 2 `RubricMiddleware` 教材審稿與限次退修 |
| **官方導讀** | [`05-content-builder-agent.md`](../deepagents-examples-guide/05-content-builder-agent.md) | Unit 3 三種 Filesystem Primitive（memory / skills / subagents） |
| **官方導讀** | [`14-downloading_agents.md`](../deepagents-examples-guide/14-downloading_agents.md) | Unit 4 「Agent 就是資料夾」可攜式打包哲學 |

---

## 四、12 小時逐小時課程規劃

### Unit 1（Hour 1–3）｜解構 Harness：三層縱向打通與 Context Engineering

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 1** | **從 Prompt Engineering 到 Context & Harness Engineering**<br>・為什麼 2026 頂尖團隊不再只調模型，而是把重心放在 Context（給模型看什麼）與 Harness（約束模型怎麼動）？<br>・🪞 **三層對照閱讀**：同一個任務分別在 LangGraph 手刻、`create_agent` 與 `create_deep_agent` 下長什麼樣？ | `Ch02_框架runtime與harness的分層地圖.md`<br>三層對照示範（待補 `Lab13`） |
| **Hour 2** | **Context Engineering 四大核心戰術**<br>・寫入（Offloading to Filesystem）、選取（Retrieval / Skills 按需載入）、壓縮（Compaction / Summarization）、隔離（Subagent Context Isolation）<br>・防止 20 步長任務出現 Context Drift 與「前面說過後面忘記」 | Part II/III 核心講義 |
| **Hour 3** | **實作：拆解 `create_deep_agent` 內部零件**<br>・檢視 Deep Agents 預設注入的內建工具：`write_todos`、`read_file`、`write_file`、`edit_file`、`ls`、`task`<br>・實驗對照：把 5,000 字資料直接塞進對話 vs 落盤到虛擬檔案系統按需讀取的 Token 與準確率差異 | Deep Agents 內建工具拆解實驗 |

- **Unit 1 驗收標準**：學員能畫出 `create_deep_agent` 底層的執行迴圈，並能實作將大型中間產物卸載至虛擬檔案系統以節省 Context。

---

### Unit 2（Hour 4–6）｜Middleware 實戰：把品質關卡與商業規則寫成確定性程式

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 4** | **為什麼 Middleware 是理解現代 Agent Harness 的鑰匙？**<br>・Middleware 攔截點：Before/After Model Call、Before/After Tool Call、動態修改 System Prompt 與工具清單<br>・什麼規則適合放 Prompt？什麼規則必須鎖在 Middleware 裡？（費用上限、輸出檢查、強制結構） | Part II Middleware 核心講義 |
| **Hour 5** | **限次退修迴圈（Evaluator-Optimizer）與 Rubric 設計**<br>・《阿琴的四十五分鐘》第 10 回破題：「滿分的空白考卷」——為什麼讓模型自己檢查常常放水？<br>・拆解官方新增範例 `Rubric Middleware`：如何定義可驗證的評分細則與最大重試預算 | `STORY.md` 第 10 回<br>`Lab10_rubric_revision.ipynb` 前半 |
| **Hour 6** | **實作：`RubricMiddleware` 教材退修與預算停損系統**<br>・完成 Lab 10：設計評審標準，清楚區分「首次合格」、「退修後合格」與「耗盡迭代次數停損轉人工」三種狀態<br>・進階練習：自訂一條新 Rubric 規則（如禁止出現未補齊的「待補」佔位符），驗證自動攔截並要求重寫 | **實作**：`Lab10_rubric_revision.ipynb` |

- **Unit 2 驗收標準**：Lab 10 完整通過首次合格、退修成功與耗盡預算三條路徑，且自訂 Rubric 能成功攔下不合格草稿。

---

### Unit 3（Hour 7–9）｜Filesystem Primitives 與最小權限邊界

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 7** | **Filesystem as Agent OS：三種檔案系統原語**<br>・逐段導讀 `05-content-builder-agent.md`：如何用純檔案系統表達 `memory`（記憶）、`skills`（技能手冊）與 `subagents`（分身設定）<br>・虛擬檔案系統 Backend 選型：StateBackend（記憶體）、FilesystemBackend（本地）、StoreBackend（跨會話持久） | `05-content-builder-agent.md` |
| **Hour 8** | **🩸 血淚防線：Agent 的檔案寫入權限與不可變來源保護**<br>・《阿琴的四十五分鐘》第 4 回破題：「被刪掉的那個『不』字」——讓 Agent 同時讀寫原始逐字稿與草稿有多危險？<br>・在 Harness 層強制路徑白名單與唯讀鎖定，而非口頭拜託模型「請不要改原檔」 | `STORY.md` 第 4 回<br>`Lab04_report_permissions.ipynb` 前半 |
| **Hour 9** | **實作：研究助理寫入權限邊界實驗**<br>・完成 Lab 04：測試草稿目錄寫入成功、原始來源目錄寫入遭到 Harness 硬攔截，並比對兩份逐字稿完整性<br>・延伸練習：測試路徑穿越攻擊（如 `../sources/transcript.md`）是否同樣被權限層擋下 | **實作**：`Lab04_report_permissions.ipynb` |

- **Unit 3 驗收標準**：在 Lab 04 中證實草稿區可正常寫入、來源區寫入與路徑穿越嘗試皆遭確定性拒絕。

---

### Unit 4（Hour 10–12）｜Agent Skills（`SKILL.md`）工程化與可攜式數位員工打包

| 時間 | 主題與教學內容 | 對應素材與動手實作 |
|---|---|---|
| **Hour 10** | **把企業 SOP 寫成 `SKILL.md`：漸進式揭露（Progressive Disclosure）**<br>・為什麼把 50 份公司 SOP 全塞進 System Prompt 會讓模型變笨？<br>・`SKILL.md` 結構設計（frontmatter 觸發條件＋精簡步驟＋附屬腳本／術語表）與按需載入機制 | `Lab09_editorial_skills.ipynb`<br>`05-content-builder-agent.md` |
| **Hour 11** | **「Agent 就是資料夾」：可分發、可版控的 Agent 打包模式**<br>・逐段導讀 `14-downloading_agents.md`：下載 zip、解壓即跑的宣告式 Agent 結構<br>・如何用 Git 管理 `AGENTS.md`、`skills/` 與 `memory/`，讓非工程師（編輯／法務／PM）也能安全維護 Skill | `14-downloading_agents.md` |
| **Hour 12** | **期末專題實戰：組裝「可熱抽換職能」的企業數位員工 Harness**<br>・整合 Unit 2–4：同一個 Python Harness 核心（具檔案權限＋`RubricMiddleware`），透過替換兩組不同 `skills/` 資料夾（例如：技術書稿審校員 vs 產品發布文案編輯），現場驗證不改任何程式碼即可切換專業輸出與檢查標準<br>・學員互相交換 `SKILL.md` 套件進行實測 Demo | 期末實作（待補 `Lab14` 套件骨架） |

- **Unit 4 驗收標準**：不修改主程式，僅替換 `skills/` 資料夾即可讓同一套 Harness 切換術語規範與品質檢查標準，且全程遵守唯讀來源保護。

---

## 五、講師備課提醒與待補項目

- **既有素材涵蓋率 70%**，核心三個代表性實驗（`Lab04` 權限、`Lab09` Skills、`Lab10` RubricMiddleware）與兩篇關鍵導讀（`05`, `14`）均已完成。
- **建議補強（約 1.5 天備課量）**：
  1. 新增 `Lab13`：同一個小型任務（例如「讀取文件→整理重點→人工確認寫檔」）的三層對照 Notebook（手刻 LangGraph vs `create_agent` vs `create_deep_agent`）。
  2. 新增 `Lab14`：期末專題的兩組 `skills/` 範例資料夾與共用 Harness 啟動腳本，讓學員在 Hour 12 能無痛完成熱抽換驗證。

---

## 六、半導體業進階情境延伸（企業內訓／高複雜度案例替換指南）

「把老師傅經驗與品保稽核規則鎖進 Harness，而不是寫成祈禱式 Prompt」正是 2026 半導體業最渴求的工程能力。本課可直接套用 [`semiconductor-scenarios.md`](semiconductor-scenarios.md) 的三大硬核案例：

| 原課堂單元與基底 Lab | 半導體進階替換情境 | 增加的真實工程複雜度 |
|---|---|---|
| **Unit 2（`Lab10` `RubricMiddleware`）** | **車規 8D 品質報告強制退修守門員（S2）** | 自動檢查 8D 草稿是否缺少 MES/SPC 數據引用、是否漏寫流出原因（Escape Root Cause），並**強制退回「僅寫加強人員教育訓練／宣導」的空泛無效對策**，限次停損轉人工 |
| **Unit 3（`Lab04` 寫入權限邊界）** | **製程老師傅 AI 徒弟的 Golden Recipe 不可變防護（S4）** | 開放 Agent 讀寫排障草稿區與交接報告，但於 Harness 檔案權限層硬性鎖死唯讀 `golden_recipes/` 與 `approved_specs/`，防止任何情況下誤改生產參數 |
| **Unit 4（`Lab09` `SKILL.md` 熱抽換）** | **按製程模組熱抽換的老師傅排障手冊庫（S4）** | 將黃光（`litho-overlay`）、蝕刻（`etch-chamber-drift`）、先進封裝（`cowos-warpage`）資深經驗各自封裝為含「適用前提＋失效反例」的 `SKILL.md` 資料夾，不改主程式即刻切換專科徒弟 |

> 更多 8D 與製程老師傅完整教案，見 **[課程 7｜半導體製造 AI Agent 實戰](07-semiconductor-process-8d-supplychain.md)**。
