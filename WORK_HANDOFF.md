# 两个人怎样接着用这份仓库

新会话从 [README](README.md) 和 [效率规范](WORKFLOW_EFFICIENCY.md) 开始。按用户这一条消息指向的论文、报告或实验打开相应文件。需要了解上一次停在哪里时，读 [NEXT_SESSION](NEXT_SESSION.md)；阶段历史在 [PROGRESS](PROGRESS.md)。

| 谁在说话 | 如何处理 | 产物归属 |
|---|---|---|
| 消息无前缀，默认为成员 A | 通常关注导航、定位、状态估计、控制或系统实现。具体问题可以是视觉或共同研究 | 发言人和技术主题分别判断。A 发起的视觉问题可以写到视觉笔记，不自动改动 B 的个人汇报 |
| 以“视觉：”开头，为成员 B | 优先处理水下检测、特征、增强、双目与视觉感知 | B 的汇报、讲稿和阅读矩阵独立保存 |
| 两人研究同一问题 | 共用同一论文编号，分别记各自关注的输入、输出和证据。例如 UVMS 从检测框到目标相对位姿，再到控制指令 | 论文公共事实只维护一份，各自在矩阵写自己的结论；身份影响个人汇报归属且仍有歧义时才询问 |

## 换到一台全新的 Ubuntu

```bash
git clone https://github.com/gandizm/underwater-robotics-research.git
cd underwater-robotics-research
python3 09_Tools/scripts/library.py init
```

在仓库目录启动本地 Codex 即可继续研究。阅读和修改公开仓库的本地副本无需 Work，推送使用各成员自己的 GitHub 写入权限。

原始 PDF、模板、既有 PPT 原件、译稿和实验原始记录使用私有 Google Drive「水下机器人研究」目录。文件按 [五篇题录](08_References/README.md) 的编号归档。需要断网阅读时可按 [Ubuntu 指南](09_Tools/local_library_setup.md) 建立离线副本，上面的初始化命令只在需要该副本时运行。私有资料按各自的授权访问。

按 [L0/L1/L2 规范](WORKFLOW_EFFICIENCY.md) 选择检查范围。在切换电脑或交接一项已完成的工作时，推送一个可恢复的节点。属于谁、改的是哪个汇报版本以相对路径和文件全名为准，同为 22 页不能用于识别。
