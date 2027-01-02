# 复现策略搜索实验

[教程正文](../report.md) · [研究卡片](../README.md) · [依赖说明](requirements.txt) · [原始结果](results.csv)

使用 Python 3.12 或更高版本，发布数据由 CPython 3.12.3 生成。实验使用标准库中的 math 和 sqlite3 等模块，行情由固定种子生成，可离线运行。

在本目录执行以下命令。[自测脚本](verify.py)读取现有 CSV，并在临时目录调用[裁判与风控程序](desk.py)。[实验程序](study.py)的 batch 命令启动四个进程并覆盖 results.csv，可先复制本目录再复跑。

```bash
python3 --version
python3 verify.py
python3 study.py 1 0
python3 study.py 1 0.15
python3 study.py 1 0.15 5
python3 study.py batch
python3 verify.py
```

两次自测均应以 PASS 结束。单次实验参数依次为种子、自相关系数和可选的单边成本（默认 2 基点）。批处理对三个自相关系数（0、0.05、0.15）分别运行种子 1 至 100，每条路径比较 20 和 2,000 条规则。CSV 含一行表头和 600 条记录。用 edge、tries 分组，每组 100 行，核对正文第三节的六行汇总。

seed 是随机种子，bps 是单边成本，winner 是训练冠军。balance 为训练终值，train、test 和 bar 分别为年化训练夏普、测试夏普和运气线。confidence 为统计分数，judge 和 both 分别表示通过统计关和通过两关，1 表示通过。单独执行正文第四节的裁判命令会在运行目录生成 audit.sqlite 并记录已用的查看机会。
