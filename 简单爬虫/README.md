# 简单爬虫

一个使用 `requests` + `BeautifulSoup` 抓取网页并提取所有链接的小脚本。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `easy_spider.py` | 主脚本，抓取书籍网站首页并打印所有 `<a>` 标签的链接 |

## 功能

- 使用 `requests.get` 请求 `https://books.toscrape.com/`。
- 打印 HTTP 状态码，验证请求是否成功（200 表示成功）。
- 打印响应文本的前 200 个字符，便于快速确认页面内容。
- 使用 `BeautifulSoup` 解析 HTML，遍历所有 `<a>` 标签并打印其 `href` 属性。

## 依赖

脚本依赖以下第三方库：

```bash
pip install requests beautifulsoup4
```

## 运行方式

在 `easy_spider.py` 所在目录（即 `python_tools/简单爬虫/`）执行：

```bash
python easy_spider.py
```

> 注意：脚本需要联网访问 `books.toscrape.com`，若网络不通会抛出连接异常。

## 输出示例

```
200
<!DOCTYPE html>
<!--[if lt IE 7]> ...
index.html
catalogue/page-2.html
catalogue/category/books/travel_2/index.html
...
```

- 第一行 `200` 为 HTTP 状态码。
- 之后为页面内容片段与各 `<a>` 标签的 `href` 链接。

## 核心逻辑

```python
import requests
from bs4 import BeautifulSoup

r = requests.get("https://books.toscrape.com/")
print(r.status_code)
print(r.text[:200])

soup = BeautifulSoup(r.text, "html.parser")
for a in soup.find_all("a"):
    print(a.get('href'))
```

- `r.status_code`：获取响应状态码。
- `r.text[:200]`：截取响应正文前 200 个字符。
- `soup.find_all("a")`：查找所有超链接标签。
- `a.get('href')`：取出链接地址，部分标签可能返回 `None`。

## 可扩展方向

- 加入 `try/except` 处理网络异常和超时。
- 设置请求头 `User-Agent` 与 `timeout` 参数，提高稳定性。
- 过滤掉 `href` 为 `None` 的标签，并统一拼接为完整 URL。
- 结合 `urljoin` 将相对链接转换为绝对链接。
- 抓取书籍标题、价格等结构化信息，保存为 CSV 或 JSON。