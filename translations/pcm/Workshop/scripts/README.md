# Workshop Scripts

Dis directory get automation and support scripts wey dem dey use to maintain quality and consistency for all the Workshop materials.

## Wetin Dey Inside

| File | Wetin E Dey Do |
|------|---------|
| `lint_markdown_cli.py` | E check Markdown code fences to block old Foundry Local CLI command patterns wey dem don stop to use. |
| `export_benchmark_markdown.py` | E run latency benchmark for plenty models, then produce Markdown + JSON reports. |

## 1. Markdown CLI Pattern Linter

`lint_markdown_cli.py` e dey scan all files wey no be translation `.md` for Foundry Local CLI patterns wey no dey allowed **inside code blocks wey fence cover** (``` ... ```). Informational prose still fit mention old commands wey dem don stop to use, to explain history.

### Old Patterns (Wey Dem Dey Block Inside Code Fences)

The linter dey block old CLI patterns. Use modern alternatives instead.

### Wetin You Must Replace Am With
| Old | Use Dis One Instead |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Benchmark script + system tools (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Exit Codes
| Code | Meaning |
|------|---------|
| 0 | No problem dey |
| 1 | Dem find one or more old patterns |

### How to Run Am for Your Computer
From the repository root (na wetin dem recommend):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit Hook (Optional)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Dis one go block commits wey add old patterns.

### CI Integration
A GitHub Action workflow (`.github/workflows/markdown-cli-lint.yml`) dey run the linter every time person push or open pull request to `main` and `Reactor` branches. You must fix any job wey fail before you merge.

### How to Add New Old Patterns
1. Open `lint_markdown_cli.py`.
2. Add one tuple `(regex, suggestion)` to the `DEPRECATED` list. Use raw string and include `\b` word boundaries where e make sense.
3. Run the linter for your computer to confirm say e detect am.
4. Commit and push; CI go enforce the new rule.

Example of wetin to add:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### How to Allow Explanatory Mentions
Because enforcement only dey happen for code blocks wey fence cover, you fit safely describe old commands for normal text. If you *must* show dem inside code fence to compare, add code block wey get fence **without** triple backticks (for example, indent or quote am) or rewrite am as pseudo form.

### How to Skip Specific Files (Advanced)
If e necessary, put old examples inside separate file wey dey outside the repo, or change the extension while you dey draft. Dem automatically skip translated copies wey (paths contain `translations`).

### How to Fix Problems
| Problem | Cause | Solution |
|-------|-------|-----------|
| Linter mark one line wey you update | Regex too broad | Make the pattern narrower with extra word boundary (`\b`) or anchors |
| CI fail but local run pass | Different Python version or changes wey you never commit | Run am again locally, make sure say working tree clean, check Python version for the workflow (3.11) |
| Need to bypass am for small time | Emergency hotfix | Apply the fix immediately after; think about using temporary branch and follow-up PR (avoid adding bypass switches) |

### Why We Do Am
Keeping documentation in line with *the current* stable CLI surface dey prevent workshop wahala, stop learners from getting confused, and put performance measurement for one place through Python scripts wey dem dey maintain instead of CLI subcommands wey dey change anyhow.

---
Dem dey maintain am as part of the workshop quality toolchain. To suggest improvements (for example, suggestions to fix things automatically or HTML report generation), open an issue or submit a PR.

## 2. Sample Validation Script

`validate_samples.py` e dey check all Python sample files for syntax, imports, and whether dem follow best practices.

### How to Use Am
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

### Wetin E Dey Check
- ✅ Python syntax dey valid
- ✅ Required imports dey present
- ✅ Error handling dey implemented (verbose mode)
- ✅ Dem dey use type hints (verbose mode)
- ✅ Function docstrings dey present (verbose mode)
- ✅ SDK reference links dey present (verbose mode)

### Environment Variables
- `SKIP_IMPORT_CHECK=1` - Skip import validation
- `SKIP_SYNTAX_CHECK=1` - Skip syntax validation

### Exit Codes
- `0` - All samples pass validation
- `1` - One or more samples fail

## 3. Sample Test Runner

`test_samples.py` e dey run smoke tests for all samples to make sure say dem fit run without errors.

### How to Use Am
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

### Wetin You Need First
- Foundry Local service dey run: `foundry server start`
- Models don load: `foundry run phi-4-mini`
- Dependencies don install: `pip install -r requirements.txt`

### Wetin E Dey Test
- ✅ Sample fit run without runtime errors
- ✅ E dey generate the output wey dem need
- ✅ E dey handle errors well when e fail
- ✅ Performance (time wey e take to run)

### Environment Variables
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model wey you wan use for testing
- `TEST_TIMEOUT=30` - Timeout for each sample, for seconds

### Failures Wey You Fit Expect
Some tests fit fail if dem never install optional dependencies (for example, `ragas`, `sentence-transformers`). Install am with:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Exit Codes
- `0` - All tests pass
- `1` - One or more tests fail

## 4. Benchmark Markdown Exporter

Script: `export_benchmark_markdown.py`

E dey generate performance table wey people fit reproduce for a set of models.

### How to Use Am
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Wetin E Dey Output
| File | Description |
|------|-------------|
| `benchmark_report.md` | Markdown table (avg, p95, tokens/sec, optional first token) |
| `benchmark_report.json` | Raw metrics array for diffing and history |

### Options
| Flag | Description | Default |
|------|-------------|---------|
| `--models` | Model aliases wey comma separate | (na compulsory) |
| `--prompt` | Prompt wey e use each round | (na compulsory) |
| `--rounds` | Rounds for each model | 3 |
| `--output` | Markdown output file | `benchmark_report.md` |
| `--json` | JSON output file | `benchmark_report.json` |
| `--fail-on-empty` | Non-zero exit if all benchmarks fail | off |

Environment variable `BENCH_STREAM=1` e dey add first token latency measurement.

### Notes
- E reuse `workshop_utils` so model bootstrap and caching go consistent.
- If you run am from another working directory, script go try path fallbacks to find `workshop_utils`.
- For GPU comparison: run am once, turn on acceleration through CLI config, run am again, then diff the JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->