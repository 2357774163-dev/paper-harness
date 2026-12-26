# 论文与 Harness Agent 提交仓库

> 本文件即课程要求的「总结报告」（GitHub README）。

## 一、论文

- **题目**：（待填写）
- **研究想法（IDEA）**：（待填写）
- **数据来源与构造说明**：（待填写）
- **实证结果摘要**：（待填写）
- **复现方式**：见 `code/`，从原始数据开始运行

## 二、Harness Agent

- **Agent 说明**：自建小型 Codex（① 大模型 API 调用层 ② harness 架构），非 Trae/Codex/WorkBuddy 内置 agent
- **运行方式**：（待填写）
- **题集**：`agent/questions/`（最终 100 道，首轮 50 道）
- **每题结构**：A 标准答案 / B ≥2 个对照 harness+LLM 的答案与评分 / C 本 Agent 答案与分数
- **评测结果**：（待填写）

## 三、目录结构

```
.
├── paper/      # 论文正文（LaTeX / PDF）
├── data/       # 可公开数据（商业库/内部数据禁止上传）
├── code/       # 实证分析代码
├── agent/      # Harness Agent 代码与题集
├── logs/       # 对话记录 + log file（各 harness 独立复现）
└── README.md   # 本总结报告
```

## 四、注意事项

- 商业数据库 / 内部数据不得上传 GitHub（仅放内部网盘）
- API key 使用 `.env`，已在 `.gitignore` 中排除
- 论文独立完成；小组 ≤ 4 人
