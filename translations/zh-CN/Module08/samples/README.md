# 模块 08 示例：Foundry Local 开发指南

## 概述

此综合示例集展示了 **Foundry Local SDK** 和 **Shell 命令** 两种构建可用于生产环境的 AI 应用的方法。每个示例都展示了边缘 AI 开发的不同方面，从基本的 REST 集成到高级多智能体系统。

Python 示例使用 Foundry Local Python SDK 2.5.0。它们会初始化
`FoundryLocalManager`，显式下载/并加载目录模型，启动
可选的 HTTP 服务，并使用 `manager.urls[0]` 发送与 OpenAI 兼容的请求。
外部客户端可以使用 `foundry server status`.

## 开发方式：SDK 与 Shell 命令

### 适合使用 Foundry Local SDK 的场景：

- <strong>程序化控制</strong>: 需要全面控制智能体生命周期、评估或部署工作流
- <strong>自定义工具</strong>: 围绕 Foundry Local 构建自动化 (持续集成/持续交付集成、多智能体编排)
- <strong>精细化访问</strong>: 需要详细的智能体元数据、版本控制或评估运行器控制
- **Python 集成**: 在以 Python 为主的环境中工作，或将 Foundry 逻辑嵌入更广泛的应用程序
- <strong>企业工作流</strong>: 实施模块化工作流和可复现的评估流水线，并与 Microsoft 参考架构保持一致

### 适合使用 Shell 命令的场景：

- <strong>快速测试</strong>: 执行快速本地测试、手动启动智能体或验证设置
- **CLI 简便性**: 需要通过简单的 CLI 操作来启动/停止智能体、查看日志或执行基本评估
- <strong>轻量级自动化</strong>: 无需完整 SDK 集成即可编写简单的自动化脚本
- <strong>快速迭代</strong>: 调试和开发周期，尤其是在受限环境或资源组级部署中
- <strong>设置与验证</strong>: 初始环境配置和快速验证任务

## 最佳实践与推荐工作流

基于智能体生命周期管理、依赖项跟踪和最小权限可复现性原则：

### 阶段 1：基础与设置
1. **从 Shell 命令开始** 用于初始设置和快速验证
2. <strong>验证环境</strong> 使用 CLI 工具和基本模型部署
3. <strong>测试连接</strong> 使用简单的 REST 调用和运行状况检查

### 阶段 2：开发与集成
1. **转向 SDK** 以构建可扩展且可追踪的工作流
2. <strong>实现程序化控制</strong> 以处理复杂的智能体交互
3. <strong>构建自定义工具</strong> 用于创建适合社区使用的模板并集成 Azure OpenAI

### 阶段 3：生产与扩展
1. <strong>混合方式</strong> 结合使用 CLI 处理运维、SDK 处理应用程序逻辑
2. <strong>企业集成</strong> 集成监控、日志记录和部署流水线
3. <strong>社区贡献</strong> 通过可复用模板和最佳实践

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->