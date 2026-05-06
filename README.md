# AI Chat CLI 本地大模型命令行助手

## 1. 项目介绍

AI Chat CLI 是一个基于 Python 和 Ollama 的本地大模型命令行聊天助手。

本项目主要用于学习大模型应用开发的基础流程，包括：

- 调用本地 Ollama 大模型
- 使用 messages 管理多轮对话
- 支持流式输出
- 使用 `.env` 管理配置
- 保存和读取聊天记录
- 使用 logging 记录程序日志
- 使用命令控制聊天过程

这是我学习大模型应用开发的第一个基础项目。

---

## 2. 项目功能

当前支持以下功能：

- 本地大模型对话
- 多轮上下文记忆
- 流式输出
- `.env` 配置管理
- `/help` 查看命令
- `/clear` 清空当前上下文
- `/save` 保存当前聊天记录
- `/load` 读取上次保存的聊天记录
- `/history` 查看当前对话历史
- `/snapshot` 按时间保存聊天记录快照
- `/exit` 保存并退出程序
- 自动保存聊天记录
- 日志记录到 `logs/app.log`

---

## 3. 项目结构

```text
01_ai_chat_cli/
├── main.py              # 主程序入口
├── config.py            # 配置读取模块
├── history.py           # 聊天记录保存与读取
├── logger_config.py     # 日志配置模块
├── requirements.txt     # 项目依赖
├── README.md            # 项目说明
├── .env.example         # 配置文件模板
├── .gitignore           # Git 忽略规则
├── data/                # 聊天记录目录
│   └── .gitkeep
└── logs/                # 日志目录
    └── .gitkeep