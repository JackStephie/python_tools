# 学生成绩管理系统（student_score_system.py）

一个基于命令行菜单的 Python 交互式学生成绩管理小程序。使用字典保存「姓名 → 分数」，支持成绩录入、成绩查询和平均分计算。

## 功能特性

| 选项 | 功能 | 说明 |
| --- | --- | --- |
| 1 | 成绩录入 | 输入姓名和分数，存入字典 |
| 2 | 成绩查询 | 遍历打印所有学生的成绩 |
| 3 | 计算平均分 | 计算并打印所有学生成绩的平均分 |
| 4 | 退出 | 结束程序 |

## 环境要求

- Python 3.8 及以上
- 仅依赖标准库 `sys`，无需安装第三方包

## 运行方式

```bash
python student_score_system.py
```

## 使用示例

```
1.成绩录入
2.成绩查询
3.算出平均分并打印
4.退出
请输入选项:1
请输入姓名：小明
请输入分数:95
请输入选项:1
请输入姓名：小红
请输入分数:85
请输入选项:2
小明考了95分
小红考了85分
请输入选项:3
平均分是90.0
请输入选项:4
```

## 代码逻辑说明

程序启动后先打印菜单，然后用字典 `name_scores` 存储数据，并通过 `while(True)` 循环读取用户选项：

- **录入（1）**：读取姓名和整数分数，写入 `name_scores[name] = score`。同名学生会覆盖原分数。
- **查询（2）**：用 `items()` 遍历字典，按 `f"{name}考了{score}分"` 格式打印。
- **平均分（3）**：通过 `sum(name_scores.values()) / len(name_scores)` 计算平均分。
- **退出（4）**：调用 `sys.exit()` 结束程序。
- **其他输入**：由于平均分分支使用的是 `else`，除 1、2、4 外的任意选项都会执行平均分逻辑。

关键代码结构：

```python
name_scores = {}

while True:
    choice = int(input("请输入选项:"))
    if choice == 4:
        sys.exit()
    elif choice == 1:
        name = input("请输入姓名：")
        score = int(input("请输入分数:"))
        name_scores[name] = score
    elif choice == 2:
        for name, score in name_scores.items():
            print(f"{name}考了{score}分")
    else:
        avg_scores = sum(name_scores.values()) / len(name_scores)
        print(f"平均分是{avg_scores}")
```

## 已知限制

- 未对输入做校验：`input()` 输入非数字会抛出 `ValueError`；分数未限制在 0~100。
- 在未录入任何成绩时选择「平均分」会因除以 0 报错（`ZeroDivisionError`）。
- 菜单选择使用 `else` 兜底，非法选项也会触发平均分计算，建议改为 `elif choice == 3` 并对非法输入给出提示。
- 数据仅保存在内存中，程序退出后不保留。

## 可扩展方向

- 增加「删除成绩」「按分数排序」「修改成绩」等功能
- 加入输入校验（姓名非空、分数范围 0~100）
- 支持将成绩保存到文件（如 JSON / CSV）并在启动时读取
- 菜单选项改为 `elif` 精确匹配，非法输入给出友好提示