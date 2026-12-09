# 读取日志 IP 次数

一个用于统计访问日志中每个 IP 出现次数的小脚本。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `read_log_ip_counts.py` | 主脚本，读取 `log.txt` 并统计每个 IP 的访问次数 |
| `log.txt` | 示例日志文件，每行一条访问记录 |

## 功能

- 逐行读取 `log.txt` 日志文件（UTF-8 编码）。
- 以 ` - - ` 作为分隔符，提取每行开头的 IP 地址（即第一个字段）。
- 使用字典统计每个 IP 出现的次数。
- 分别打印 IP 列表和统计结果。

## 日志格式

每行日志需要遵循以下格式（IP 与后面内容之间用 ` - - ` 分隔）：

```
<IP地址> - - [日期] "请求行" 状态码
```

示例：

```
192.168.1.1 - - [01/Dec/2026] "GET /index.html" 200
10.0.0.5 - - [01/Dec/2026] "POST /login" 401
192.168.1.1 - - [01/Dec/2026] "GET /admin" 403
```

## 运行方式

在 `read_log_ip_counts.py` 所在目录（即 `python_tools/读取日志ip次数/`）执行：

```bash
python read_log_ip_counts.py
```

> 注意：脚本通过相对路径 `log.txt` 读取文件，因此必须在包含 `log.txt` 的目录下运行，否则会报 `FileNotFoundError`。

## 输出示例

以上面的 `log.txt` 为例，输出如下：

```
['192.168.1.1', '10.0.0.5', '192.168.1.1']
{'192.168.1.1': 2, '10.0.0.5': 1}
```

## 核心逻辑

```python
ips = []
with open('log.txt', 'r', encoding='utf-8') as f:
    for line in f:
        ips.append(line.split(' - - ')[0])

counts = {}
for ip in ips:
    counts[ip] = counts.get(ip, 0) + 1

print(ips)
print(counts)
```

- `line.split(' - - ')[0]`：取每行第一个 ` - - ` 之前的部分作为 IP。
- `counts.get(ip, 0) + 1`：键不存在时默认为 0，再自增 1，实现计数。

## 可扩展方向

- 将日志文件路径作为命令行参数传入。
- 统计结果按访问次数排序后输出。
- 忽略空行或格式异常的行，避免解析出错。
- 支持统计状态码、请求路径等其他字段。