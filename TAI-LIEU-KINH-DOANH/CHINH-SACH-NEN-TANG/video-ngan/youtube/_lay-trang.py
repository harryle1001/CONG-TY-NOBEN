"""Fetch Google Help Center / YouTube pages and save the article body as markdown.
usage: conv.py <out_dir> <name> <url> [<name> <url> ...]"""
import sys, re, urllib.request
from bs4 import BeautifulSoup
from markdownify import markdownify as md

out = sys.argv[1]
pairs = sys.argv[2:]
for i in range(0, len(pairs), 2):
    name, url = pairs[i], pairs[i + 1]
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en"})
    html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript", "svg", "button", "form"]):
        t.decompose()
    title = soup.find("h1")
    title = title.get_text(" ", strip=True) if title else name
    body = (soup.select_one(".article-content-container") or soup.select_one("article")
            or soup.select_one("main") or soup.body)
    for sel in [".article-survey-container", ".sub-article-container"]:
        for t in body.select(sel):
            t.decompose()
    text = md(str(body), heading_style="ATX", bullets="-")
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    header = (f"Nguồn: {url} — truy cập 2026-12-02\n\n"
              f"> Bản sao nguyên văn (tiếng Anh) phần nội dung chính của trang, lấy tự động; "
              f"liên kết/ảnh có thể bị lược. Luôn đối chiếu trang gốc trước khi dựa vào.\n\n"
              f"# {title}\n\n")
    with open(f"{out}/{name}.md", "w", encoding="utf-8") as f:
        f.write(header + text + "\n")
    print(name, len(text), title)
