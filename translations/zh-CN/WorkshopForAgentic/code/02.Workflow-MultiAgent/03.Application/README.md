# Podcast 应用程序

一个使用 AI 代理生成播客脚本的控制台应用程序。

## 使用方法

```bash
python podcast_app.py
```

## 工作流程

1. <strong>欢迎</strong> - 应用向用户问好
2. <strong>主题输入</strong> - 用户为播客提供主题
3. <strong>搜索智能体</strong> - 搜索相关信息
4. <strong>脚本生成智能体</strong> - 创建播客脚本
5. <strong>审核</strong> - 用户审核并批准/拒绝该脚本
6. <strong>保存</strong> - 已批准的脚本保存到 `podcast.txt`

## 需求

- Python 3.11+ 以及依赖包清单 `code/Installations/requirements.txt`
- 研讨会 README 中描述的 Ollama 模型和环境配置

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->