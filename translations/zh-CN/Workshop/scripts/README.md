# 工作坊脚本

此目录包含用于维护工作坊资料质量和一致性的自动化及支持脚本。

## 目录

| 文件 | 用途 |
|------|---------|
| `lint_markdown_cli.py` | 检查 Markdown 代码围栏，阻止使用已弃用的 Foundry Local CLI 命令模式。 |
| `export_benchmark_markdown.py` | 运行多模型延迟基准测试，并生成 Markdown 和 JSON 报告。 |

## 1. Markdown CLI 模式检查器

`lint_markdown_cli.py` 扫描所有非翻译 `.md` 文件，查找不允许使用的 Foundry Local CLI 模式 <strong>在围栏代码块中</strong> (``` ... ```)。说明性文字仍可出于历史背景提及已弃用的命令。

### 已弃用的模式 (在代码围栏中禁止)

检查器会阻止已弃用的 CLI 模式。请改用现代替代方案。

### 必须替换的内容
| 已弃用 | 改用 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | 基准测试脚本 + 系统工具 (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### 退出代码
| 代码 | 含义 |
|------|---------|
| 0 | 未检测到违规 |
| 1 | 发现一个或多个已弃用模式 |

### 本地运行
在仓库根目录中 (建议):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux：
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### 提交前钩子 (可选)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
这会阻止提交引入已弃用的模式。

### CI 集成
GitHub Actions 工作流 (`.github/workflows/markdown-cli-lint.yml`) 会在每次推送和拉取请求时运行检查器，以检查 `main` 和 `Reactor` 分支。合并前必须修复失败的作业。

### 添加新的已弃用模式
1. 打开 `lint_markdown_cli.py`.
2. 追加一个元组 `(regex, suggestion)` 到 `DEPRECATED` 列表。使用原始字符串，并在适当时包含 `\b` 单词边界。
3. 在本地运行检查器以验证检测结果。
4. 提交并推送；CI 将强制执行新规则。

添加示例：
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### 允许解释性提及
由于只检查围栏代码块，因此你可以放心地在叙述性文本中描述已弃用的命令。如果你 <em>必须</em> 为了对比而在围栏中展示这些命令，请添加一个围栏代码块， <strong>但不要使用</strong> 三个反引号 (例如，缩进或引用) 或者改写为伪代码形式。

### 跳过特定文件 (高级)
如有需要，可将旧版示例放在仓库之外的单独文件中，或在起草时使用不同的扩展名重命名。对于翻译副本，有意跳过检查的操作会自动进行 (包含以下内容的路径 `translations`).

### 故障排除
| 问题 | 原因 | 解决方法 |
|-------|-------|-----------|
| 检查器标记了你修改过的行 | 正则表达式范围过宽 | 通过添加单词边界缩小匹配模式范围 (`\b`) 或使用锚点 |
| CI 失败，但本地通过 | Python 版本不同或存在未提交的更改 | 在本地重新运行，确保工作树干净，并检查工作流使用的 Python 版本 (3.11) |
| 需要临时绕过 | 紧急热修复 | 立即应用修复；可考虑使用临时分支并提交后续 PR (避免添加绕过开关) |

### 理由
让文档与 <em>当前</em> 稳定的 CLI 接口保持一致，可避免工作坊流程受阻和学习者困惑，并通过维护中的 Python 脚本集中测量性能，而不是让 CLI 子命令不断偏离。

---
作为工作坊质量工具链的一部分进行维护。如需增强功能 (例如，自动修复建议或 HTML 报告生成)，请提交问题或 PR。

## 2. 示例验证脚本

`validate_samples.py` 验证所有 Python 示例文件的语法、导入项以及最佳实践合规性。

### 用法
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### 检查内容
- ✅ Python 语法有效
- ✅ 已包含必需的导入项
- ✅ 已实现错误处理 (详细模式)
- ✅ 使用类型提示 (详细模式)
- ✅ 函数文档字符串 (详细模式)
- ✅ SDK 参考链接 (详细模式)

### 环境变量
- `SKIP_IMPORT_CHECK=1` - 跳过导入验证
- `SKIP_SYNTAX_CHECK=1` - 跳过语法验证

### 退出代码
- `0` - 所有示例均通过验证
- `1` - 一个或多个示例未通过

## 3. 示例测试运行器

`test_samples.py` 对所有示例运行冒烟测试，以验证它们能否无错误执行。

### 用法
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### 先决条件
- Foundry Local 服务正在运行： `foundry server start`
- 模型已加载： `foundry run phi-4-mini`
- 依赖项已安装： `pip install -r requirements.txt`

### 测试内容
- ✅ 示例能够执行且不会出现运行时错误
- ✅ 已生成所需输出
- ✅ 失败时能正确处理错误
- ✅ 性能 (执行时间)

### 环境变量
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - 用于测试的模型
- `TEST_TIMEOUT=30` - 每个示例的超时时间（秒）

### 预期的失败
如果未安装可选依赖项，某些测试可能会失败 (例如， `ragas`, `sentence-transformers`)。安装命令：
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### 退出代码
- `0` - 所有测试均通过
- `1` - 一个或多个测试失败

## 4. 基准测试 Markdown 导出器

脚本： `export_benchmark_markdown.py`

为一组模型生成可复现的性能表格。

### 用法
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### 输出
| 文件 | 说明 |
|------|-------------|
| `benchmark_report.md` | Markdown 表格 (平均值、p95、令牌数/秒，可选首个令牌延迟) |
| `benchmark_report.json` | 用于差异比较和历史记录的原始指标数组 |

### 选项
| 标志 | 说明 | 默认值 |
|------|-------------|---------|
| `--models` | 以逗号分隔的模型别名 | (必需) |
| `--prompt` | 每轮使用的提示 | (必需) |
| `--rounds` | 每个模型的轮数 | 3 |
| `--output` | Markdown 输出文件 | `benchmark_report.md` |
| `--json` | JSON 输出文件 | `benchmark_report.json` |
| `--fail-on-empty` | 如果所有基准测试均失败则以非零状态退出 | 关闭 |

环境变量 `BENCH_STREAM=1` 会添加首个令牌延迟测量。

### 备注
- 复用 `workshop_utils` 以保持模型引导和缓存的一致性。
- 如果从其他工作目录运行，脚本会尝试使用备用路径来定位 `workshop_utils`.
- 要进行 GPU 对比：先运行一次，通过 CLI 配置启用加速，再次运行并比较 JSON 差异。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->