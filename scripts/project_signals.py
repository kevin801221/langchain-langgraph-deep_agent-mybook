"""以 GitHub 公開 API 取得選題資料。不需金鑰，結果輸出至 stdout。"""
import argparse
import json
import re
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlencode
from urllib.request import urlopen

REPOS = (
    "langchain-ai/langchain",
    "langchain-ai/langgraph",
    "langchain-ai/deepagents",
    "langchain-ai/open-swe",
    "modelcontextprotocol/python-sdk",
    "langchain-ai/langchain-mcp-adapters",
    "langchain-ai/open_deep_research",
    "langchain-ai/rag-from-scratch",
)


def get(url):
    with urlopen(url, timeout=20) as response:
        return json.load(response), response.headers.get("Link", "")


def measure(repo, start, end):
    url = f"https://api.github.com/repos/{repo}"
    meta, _ = get(url)
    params = urlencode(dict(per_page=1, since=f"{start}T00:00:00Z", until=f"{end}T23:59:59Z"))
    commits_url = f"{url}/commits?{params}"
    first, links = get(commits_url)
    # 每頁一筆，GitHub 的 last 頁碼就是總數。API 異常時不可假裝只有一筆。
    last = re.search(r'[?&]page=(\d+)>; rel="last"', links)
    if 'rel="next"' in links and not last:
        raise RuntimeError(f"{repo} 無法判定最後一頁")
    count = int(last[1]) if last else len(first)
    status = "封存" if meta["archived"] else "未封存"
    return (f"| [{repo}]({meta['html_url']}) | {meta['stargazers_count']:,} "
            f"| [{count:,}]({commits_url}) | {status} |")


def main():
    now = datetime.now(timezone.utc)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--until", type=date.fromisoformat, default=now.date() - timedelta(days=1),
                        help="最後一個完整的 UTC 日期 YYYY-MM-DD，預設為昨天")
    end = parser.parse_args().until
    if end >= now.date():
        parser.error("請選擇已結束的 UTC 日期")
    start = end - timedelta(days=29)
    rows = [measure(repo, start, end) for repo in REPOS]
    print(f"查詢時間 {now:%Y-%m-%d %H:%M} UTC。提交區間 {start} 至 {end}，共 30 天。\n")
    print("| GitHub 專案 | 查詢時累計 Stars | 預設分支提交數 | 查詢時狀態 |")
    print("|---|---:|---:|---|")
    print(*rows, sep="\n")


if __name__ == "__main__":
    main()
