# Ubuntu 离线文献副本

项目私有原件以 Google Drive「水下机器人研究」目录为入口。需要断网阅读时，两位成员可各自在 Ubuntu 上建立 `~/Research/UnderwaterRobotics/`。Git 仓库放在另一个目录。相同的论文编号和相对路径让两台机器上的阅读笔记都能定位到同一版本的原文。原件由各成员通过获授权使用的渠道取得。

## 首次使用

在项目仓库根目录运行以下命令。需要 Python 3，打开阅读器时需要 Ubuntu 图形桌面。

```bash
python3 09_Tools/scripts/library.py init
python3 09_Tools/scripts/library.py path A01
```

第一条命令只补齐目录，可重复执行。第二条显示 AquaWAM 教师指定版在本机的归档位置，即使尚未放入 PDF 也能查询。若原件位于另一块磁盘，在子命令前指定根目录，如 `python3 09_Tools/scripts/library.py --root "/mnt/research/UnderwaterRobotics" path A01`。

## 归档与阅读

1. 在[五篇论文的题录索引](../08_References/paper_inventory.csv)查题名、DOI 或 arXiv 版本、`paper_id` 和 `local_pdf`。逐一核对教师文件的首页与版本。AquaWAM 使用 v1；用作者稿阅读时，在笔记标明稿本和图表编号。
2. 运行下列命令，将第一个命令末尾的示例路径换成手头 PDF 的实际路径。工具按索引规定的文件名复制，保留下载的源文件。目标同名时停止，并保留已归档版本。
3. 需要复核某个图或公式时，从 Git 笔记找到论文编号，再用 `open` 打开对应文件。在 SSH 会话或无图形桌面的机器上用 `path` 查位置。

```bash
python3 09_Tools/scripts/library.py add A01 "$HOME/Downloads/AquaWAM-v1.pdf"
python3 09_Tools/scripts/library.py open A01
```

| 私库内的位置 | 保存内容 |
|---|---|
| `papers/{navigation,control,perception,cross_domain}/` | 五篇指定 PDF，以题录 `local_pdf` 为准。两人读同一篇 UVMS 可共用同一相对路径 |
| `reference_presentations/` | 老师的模板与结构参考 PPT，保留原名 |
| `reports/navigation/`、`reports/visual_recognition/` | 两人的演示稿、讲稿、预览及相关资产。B 的 22 页定稿保留原名，另版单独保存 |
| `reports/source_packages/` | 两份 PPT 原工程等跨方向归档包，保留原包。提取后的工作副本放入所属成员目录 |
| `notes/`、`metadata/` | 带注释的个人材料、来源和版本记录。公开原创笔记和引用索引在 Git 仓库维护 |
| `experiments/raw/`、`experiments/processed/` | 每次实验使用同名子目录，如 `2026-11-28_pool01`。原始包保留，处理数据记录所用脚本和 Git 提交 |

两个不同版本的 PDF 同时使用时，指定版保持索引规定的文件名；补充版在同目录使用独立后缀，如 `_accepted.pdf` 或 `_v2.pdf`。在 `metadata/` 记下原文件名、来源、版本和对应编号。可用 `sha256sum "$(python3 09_Tools/scripts/library.py path A01)"` 比较两台机器上的指定文件。

## 更换电脑

克隆仓库即可取得原创研究材料、[BibTeX](../08_References/bibliography.bib) 和共享路径索引。通过本人的私有备份恢复整个文献库，保留子目录结构，然后运行 `path` 或 `open`。若两人拿到不同排版的作者稿与期刊版，笔记同时注明节、图表号和所用版本。公开仓库只放权属明确的材料；含模板、校徽、论文原图等资产的 PPT 工程先保存在私库。
