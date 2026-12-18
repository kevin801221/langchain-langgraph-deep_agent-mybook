# 備課助理｜查詢這本書的原文與行號

學員問「resume 以後，會從暫停那行開始跑嗎？」先找原文，再把範例和測試一起帶回課堂。這個 CLI 每次從 `manuscript/Ch*.md` 重建索引，修訂書稿後不用另跑匯入程序。

## 一分鐘示範

在 repo 根目錄執行。安裝完成後可斷網操作。

```bash
uv sync --locked --python 3.12
uv run --locked python projects/book_assistant/ask.py "resume 重跑整個節點"
uv run --locked python projects/book_assistant/ask.py "reducer 平行衝突"
uv run --locked python projects/book_assistant/ask.py "太陽系行星公轉時間"
```

第一題會列出第 11 章第 3 節的原文與檔案位置。用編輯器開啟第一筆結果，對照 [Lab 06](../../notebooks/Lab06_durable_dispatch.ipynb) 裡 review 與 dispatch 分開的原因。最後一題示範查無足夠依據。

## 程式怎麼選段落

1. [ask.py](ask.py) 將目前書稿的正文行轉成 LangChain Document。保留章節、檔名與行號，略過三個反引號包圍的程式區塊。
2. 英文保留完整術語，例如 `thread_id`。中文以相鄰兩字配對，依詞在書中出現的稀有程度及小節標題加權。至少要命中查詢詞的四分之一，最多取三段。
3. LangGraph 根據候選數量和模型設定選擇輸出路徑。預設列出原文。選用模型時，模型只能回覆編號；零、負數或超出範圍都不顯示原文。沒有候選時不呼叫模型。

這是課堂用的詞彙檢索器，分數不等於回答正確率。例如查「台北明天的天氣預報」可能找到第一章的天氣工具示範，不能當作即時預報。老師要核對上下文。可延伸 [Lab 07](../../notebooks/Lab07_policy_rag.ipynb) 的版本與權限過濾。

## 選用 Gemini

先在環境設定中提供 `GOOGLE_API_KEY`，並把 `GEMINI_MODEL` 設為帳戶支援結構化輸出的模型 ID。下面的選項會把問題和最多三段書稿傳給 Google，可能產生費用。涉及未公開書稿時，請確認有權分享段落再啟用。

```bash
uv run --locked python projects/book_assistant/ask.py "thread_id checkpointer" --gemini "${GEMINI_MODEL:?請先指定模型}"
```

## 驗收與擴充

```bash
uv run --locked python -m unittest discover -s projects/book_assistant -v
```

測試用五題檢查前三筆能否找到預期章節，逐行核對引文，另外驗證無結果時略過模型以及非法編號的處理。選段器使用本機測試替身。若要比較向量模型，可先固定題庫，再記錄相同條件下目標章節出現在前三筆的比例和查詢延遲。
