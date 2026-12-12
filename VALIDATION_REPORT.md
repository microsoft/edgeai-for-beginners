# EdgeAI for Beginners validation report

| Review detail | Value |
|---|---|
| Review date | 2026-12-12 |
| Repository | `microsoft/edgeai-for-beginners` |
| Base | `main` at `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| Branch | `content-validation/2026-12-12` |
**Scope:** English source only; root `translations/` and `translated_images/` are excluded.

## Executive summary

- Corrected a range of stale Foundry Local CLI examples and fixed-port assumptions, model-family claims, course-duration inconsistencies, and Workshop validation-script defects.
- Python compilation, Workshop validation, notebook JSON parsing, and static notebook code-cell syntax checks passed. Workshop validation passed 8/8 samples.
- End-to-end Foundry Local, Ollama, Agent Framework, cloud, Windows, GPU/NPU, and notebook execution could not be completed in this environment. The Electron app also cannot be clean-installed because its lockfile is missing.
- Static review identified additional high-impact SDK/API and dependency mismatches that remain unresolved; the report records them rather than claiming the course is fully runnable.
- A redacted secret scan found potential sensitive-data matches in accessible history; validity is unconfirmed and details are withheld. The all-ref scan was incomplete because the partial clone lacks Git objects, so this report makes no full-history coverage claim.

## Repository inventory

Dates below are the latest commit dates returned by path-scoped `git log` queries against fetched `origin/main` (656 reachable commits; checkout is non-shallow). Each date applies to the path or grouped paths in that row, not to the repository baseline. The checkout uses a blob-filtered partial clone; missing objects make the secret scan incomplete, but did not prevent these path-date queries. `N/A` means not applicable. “No tests found” is a structural observation, not a claim that code was run.

| Path | Type | Language or runtime | Dependencies file | Has tests? | Last commit date |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | doc | Markdown | None identified | No associated tests found | 2026-09-16 |
| `.env`, `.gitignore` | config | Environment variables, Git | N/A | N/A | 2025-10-28 |
| `.github/dependabot.yml` | config | YAML / Dependabot | N/A | N/A | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | Workflow-specific | GitHub Actions checks; includes Markdown CLI lint | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | config | Markdown / GitHub templates | N/A | N/A | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | doc | Markdown; examples span multiple runtimes | None identified | No associated tests found | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | doc | Markdown; model-family examples span multiple runtimes | None identified | No associated tests found | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | doc | Markdown; local and cloud examples | None identified | No associated tests found | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | doc | Markdown; llama.cpp, Olive, OpenVINO, MLX, QNN | None identified | No associated tests found | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | doc | Markdown; SLMOps examples | None identified | No associated tests found | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | doc | Markdown; agent and MCP examples | None identified | No associated tests found | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | doc | Markdown; AI Toolkit, Foundry Local, Windows | None identified | No associated tests found | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | doc / config | Markdown, Python dependencies | `Module08/requirements.txt` | No associated tests found | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | sample / notebook | Python, Jupyter | `Module08/requirements.txt` shared | No sample-specific tests found | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | sample / notebook | Python, Jupyter | `Module08/requirements.txt` shared | No sample-specific tests found | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | sample | Windows command file, shell | None identified | No | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | sample / notebook / config / doc | Python, Chainlit, HTML, JavaScript | `Module08/requirements.txt` shared; WebGPU dependency manifest unclear | No sample-specific tests found | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | sample / notebook | Python, Jupyter | `Module08/requirements.txt` shared | No sample-specific tests found | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | sample / notebook | Python, Jupyter | `Module08/requirements.txt` shared | No sample-specific tests found | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | sample | Python | `Module08/samples/07/requirements.txt` | No sample-specific tests found | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | sample / config | JavaScript, Node.js, Electron | `Module08/samples/08/package.json` | Yes; external-links test | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | sample | Python | `Module08/samples/09/requirements.txt` | No sample-specific tests found | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | sample | Python | `Module08/samples/10/requirements.txt` | No sample-specific tests found | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | sample | Python | `Workshop/requirements.txt` shared | Shared validation/smoke scripts; no per-session test file | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | sample | Python | `Workshop/requirements.txt` shared | Shared validation/smoke scripts; no per-session test file | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | sample | Python | `Workshop/requirements.txt` shared | Shared validation/smoke scripts; no per-session test file | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | sample | Python | `Workshop/requirements.txt` shared | Shared validation/smoke scripts; no per-session test file | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | sample | Python | `Workshop/requirements.txt` shared | Shared validation/smoke scripts; no per-session test file | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | sample | Python | `Workshop/requirements.txt` shared | Shared validation/smoke scripts; no per-session test file | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | notebook | Jupyter / Python | `Workshop/requirements.txt` shared | Shared scripts; no notebook-specific test suite found | 2025-11-18 |
| `Workshop/` guides/config (`Readme.md`, Session01–Session06 guides, quickstarts, troubleshooting, `.env.example`, `ENV_CONFIGURATION.md`, quick references) | doc / config | Markdown, environment configuration | `Workshop/requirements.txt` | N/A | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) and `Workshop/tests/smoke.py` | sample / validation scripts | Python | `Workshop/requirements.txt` | Yes; validation, test, and smoke scripts exist | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | doc | Markdown | Shared `code/Installations/requirements.txt` for code | No documentation tests found | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | notebook | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` shared | No tests found | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` agent/workflow modules and READMEs) | sample / config / doc | Python; UI runtime not established by inventory | `WorkshopForAgentic/code/Installations/requirements.txt` shared; `.env` configuration files exist | No tests found | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) and `code/Installations/requirements.txt` | sample / config | Shell and audio artifact; runtime not established | `WorkshopForAgentic/code/Installations/requirements.txt` | No tests found | 2026-01-04 |

No separate lesson-template folder, dedicated quiz application, or repository-local triage/writing skill was found. Translation policy is automated through Co-op Translator; generated root translation trees were not edited.

## Phase 2: issues and pull requests

The initial dry run found two open issues, no issues closed in the preceding 90 days, and four open community PRs (no Dependabot PRs). There were no duplicate issues identified. Every item initially lacked labels and assignees. All four PRs had a passing CLA check, but no other required checks were visible and GitHub reported `UNSTABLE`; no merges were recommended.

### Issues

| # | Title | Module | Category / severity | Status and duplicate | Action taken |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] Fix broken TOC and invalid enterprise code in Module06 Function Calling tutorial | Module06 | Bug / content error; medium | Open; no duplicate; related PR #215 was subsequently closed | Added `bug` label and posted the approved comment. Keep open for an English-source correction; do not edit generated translations. |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | Proposal: Add a llama.cpp guide for NXP i.MX 8M Plus to Module 04 | Module04 | Enhancement; severity N/A | Open; no duplicate; related PR #212 | Added `enhancement` label and posted the approved comment. Keep open for maintainer review of the revised FRDM-i.MX95 scope. |

### Pull requests

| # | Title | Type | CI / conflicts | Risk | Action taken |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] Fix zh-MO Function Calling tutorial and close code fence in source | Community | CLA passed; no other check visible; no conflict reported | Modified generated translation files | Added `documentation`, posted the approved translation-policy comment, and closed as approved. |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] Workshop & Module07: point broken relative links at existing pages | Community | CLA passed; no other check visible; no conflict reported | Includes nested translation path with unclear generation policy | Added `documentation` and posted the approved hold comment pending maintainer review. |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | docs(module04): add FRDM-i.MX95 lab | Community | CLA passed; no other check visible; no conflict reported | New hardware-specific lab; two review points needed resolution | Added `documentation` and submitted the approved changes-requested review. |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] Add an MCP memory and document-search reference | Community | CLA passed; no other check visible; no conflict reported | Vendor-specific resource needs neutrality review | Added `documentation` and posted the approved hold comment. |

No PR was merged. No additional issue/PR closure is proposed by this report.

## Phase 3: content findings and changes

### Changes made

- Updated English-source Foundry Local CLI examples and the linter. The linter no longer rejects the documented `foundry model info`, `download`, and `unload` commands; valid examples are restored. Endpoint guidance uses the endpoint reported by `foundry server status`.
- Removed fixed-port fallbacks from selected Module08 and Workshop examples. Where a manual endpoint is required, the sample now asks the learner to configure it rather than silently assuming a port.
- Corrected or qualified Gemma, Qwen, Phi-family, and Phi Silica names, sizes, licensing, context, performance, and API claims in Module02.
- Removed unsupported or unsourced performance and business-impact figures from the introduction and aligned course-duration guidance. Module08's session estimates total 28–38 hours and overlap in sample work.
- Fixed Workshop validation script defects and added local environment, credential, and model-cache ignore patterns.
- Clarified that Chainlit all-interface binding is a deployment configuration that requires network controls.
- Corrected stale relative links in the Module07, Workshop, and WorkshopForAgentic English guides.

### Significant findings still requiring work

These are static-analysis findings; not every external source was reachable, and uncertain claims are marked as such.

| Area | Finding | Severity | State / evidence |
|---|---|---|---|
| Foundry Local SDK | Multiple Python and Electron samples use legacy `foundry_local` APIs while unpinned or 1.x/2.x dependencies resolve to newer SDK APIs. | High | Unresolved; SDK migration or compatible pinning is needed. Runtime tests were blocked because Foundry Local is unavailable. |
| Electron sample 08 | `electron-builder@28.3.2` does not exist in npm metadata; `package-lock.json` is missing, and README/scripts reference paths absent from the sample directory. | High | Unresolved. `npm ci` cannot proceed without a lockfile; no dependency installation/build was possible. |
| WorkshopForAgentic | Several examples use outdated Microsoft Agent Framework APIs and older Ollama client parameters; package versions and runtime requirements are inconsistent. | High | Unresolved; package install and end-to-end Ollama/DevUI tests were not available. |
| Module01 | Static review found outdated or unsupported PyTorch quantization, DirectML, OpenVINO, TensorRT, Qualcomm, and Windows API snippets. | Medium–High | Unresolved. Vendor documentation was unreachable for some claims; review evidence and confidence are recorded in the source audit notes. |
| Module04 | Olive, OpenVINO, MLX, and Qualcomm QNN lessons include deprecated or unsupported commands, flags, package extras, and APIs. | High | Unresolved; current docs and dependencies could not be fully obtained or run. |
| Module05 | The distillation example uses an unsupported Azure ML entry point; Olive fine-tuning examples contain unverified commands and configs. | Medium–High | Unresolved; several examples need replacement or explicit pseudocode labels. |
| Module06 | Agent Framework imports and Foundry Local examples are outdated; the MCP version and transport terminology need review; legacy function-calling parameters remain. | High | Partially updated CLI text only; SDK/API and MCP changes remain unverified. |
| Links and sources | A local path check covered 312 internal Markdown/notebook links and 7 local image paths; no targets were missing after the relative-link fixes. Heading-fragment validation and reliable checks of many Learn, Hugging Face, Ollama, vendor, and MCP URLs remain incomplete because of network restrictions. | N/A | Do not infer a 404 from an unavailable host. Recheck external links and heading fragments from a network that can reach the sources. |

The changes do not constitute a complete API migration or a claim that every Markdown snippet is current. The high-impact unresolved examples should be handled in focused follow-up changes.

## Phase 4: sample and notebook validation

Statuses distinguish static validation from an actual runtime test. `🔒` means runtime validation was blocked by the required local service, credentials, hardware, or platform. `❌` means a documented clean install/build cannot currently complete.

| Sample or notebook group | Status | Commands/evidence and limits |
|---|---|---|
| Module07 platform examples | 🔒 Needs platform validation | Documentation only in this checkout; no Windows project was found to build. Windows ML/Phi Silica execution was unavailable on Linux. |
| Module08 sample 01 | 🔒 Needs Foundry Local | Python compilation passed; chat and endpoint were not exercised because Foundry Local is absent. |
| Module08 sample 02 | 🔒 Needs Foundry Local | Python compilation passed; SDK/API compatibility and chat were not exercised. |
| Module08 sample 03 | 🔒 Needs Foundry Local | Shell script was inspected/updated; model discovery and benchmarking were not run against a service. |
| Module08 sample 04 | 🔒 Needs Foundry Local / external services | Python compilation passed; Chainlit, RAG, Open WebUI, and WebGPU paths were not executed. |
| Module08 sample 05 | 🔒 Needs Foundry Local | Python compilation passed; multi-agent execution was not run. |
| Module08 sample 06 | 🔒 Needs Foundry Local | Python compilation passed; endpoint discovery/router behavior was not exercised. |
| Module08 sample 07 | 🔒 Needs Foundry Local | Python compilation passed; direct API, streaming, and SDK calls were not exercised. |
| Module08 sample 08 (Electron) | ❌ Broken clean install | `npm ci` is blocked because `package-lock.json` is absent; the declared `electron-builder` version is invalid. No build or test run was possible. |
| Module08 sample 09 | ❌ Broken by static import review | The orchestrator imports modules not present in the sample tree; Python compilation alone does not establish importability or runtime behavior. |
| Module08 sample 10 | 🔒 Needs Foundry Local | Python compilation passed; Foundry tools integration was not run. |
| Workshop Python sessions 01–06 (8 scripts) | 🔒 Needs Foundry Local | `python -m compileall -q Module08 Workshop/samples Workshop/scripts Workshop/tests WorkshopForAgentic/code` passed. `python Workshop/scripts/validate_samples.py` passed **8/8**. The endpoint-override unit tests passed **2/2**. The sample smoke runner reported **6 failures** after its Foundry service check failed; no runtime validation occurred. |
| Workshop notebooks (8) | 🔒 Not executed | JSON and code-cell syntax checks passed. `jupyter`/`nbconvert` is unavailable; Windows predecessor checks launched first code cells in isolated processes, but no notebook kernel or full execution occurred. |
| WorkshopForAgentic Act 1 notebooks (4) | 🔒 Not executed | Static syntax checks passed; Windows predecessor checks launched first code cells, which stopped on missing dependencies. Ollama model download and current Agent Framework behavior were not verified. |
| WorkshopForAgentic Acts 2–3 | 🔒 Needs Ollama / Agent Framework / audio runtime | Python compilation passed; workflows, DevUI, speech generation, and human approval gates were not run. Static review found incompatible API usage. |
| Modules 03–06 inline code | 🔒 Not executed | Markdown snippets were reviewed statically only. No dedicated executable test harness was found. |

### Windows evidence from predecessor PR revision

The Windows checks were performed on predecessor PR head `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`, not the current PR head. Foundry Local CLI `0.14.0` help output confirmed `model info`, `model download`, and `model unload`; this was a help-only check, not command execution. On that revision, **2/2 mocked unit tests** and the **8/8 static validator** passed. Ten Python entry points and 17 notebook first code cells were launched in isolated processes and stopped on missing dependencies; this is an environment blocker, not demonstrated code failure. No notebook kernel, inference, Foundry daemon, Node/npm, Ollama, or Windows project build ran. These checks do not upgrade any sample status above.

Additional verification:

- Static JSON/code-cell syntax check: 17 notebooks, zero invalid JSON files or code-cell syntax errors.
- `node --check Module08/samples/08/electron.js`: passed; this does not replace dependency installation or Electron tests.
- `python Workshop/scripts/lint_markdown_cli.py --verbose`: passed over 97 Markdown files. The focused CLI-linter and Workshop utility regression tests passed **4/4**.
- Workshop requirements installation failed due to insufficient disk space. A focused environment also exposed an incompatible current Foundry SDK/OpenAI dependency pairing. `pip-audit` is unavailable; `npm audit --omit=dev` could not run because the Electron lockfile is missing; no .NET project files were found for `dotnet list package --vulnerable`.
- `foundry`, `ollama`, and `jupyter`/`nbconvert` were unavailable. No .NET project files were found. Azure CLI was not installed, so cloud authentication was not verified and no cloud test was run. Windows, GPU, and NPU validation were unavailable.

## Phase 5: security review

| ID | Area | Finding | Severity | CVE or CWE | Fix | Disclosure route |
|---|---|---|---|---|---|---|
| S1 | Restricted security follow-up | A redacted scan found potential sensitive-data matches in accessible history. Validity and impact are unconfirmed; exact details are withheld. | Unassigned pending private verification | Withheld | Existing ignore rules cover `.env*`, credential files, and local model caches. | Private maintainer verification required; no report was submitted. |
| S2 | Local server exposure | Several local examples previously bound to all interfaces. | Low | CWE-668 | Changed local defaults to loopback; cloud-container examples retain container binding and now require authenticated, access-controlled ingress. | Public documentation fix |

The redacted scan attempted all six local refs and the sparse working tree. At scan time it covered seven branch-only commits, but stopped before completing the full history because 2,785 Git objects were missing; sparse-excluded and ignored worktree files were not scanned. The two later follow-up commits were separately scanned in their changed files with Gitleaks and produced no matches. The checkout is non-shallow with 656 commits reachable from `origin/main`, but this is not complete secret-scan coverage. This finding requires private verification; the private advisory/report endpoint was unavailable, so no report was submitted. This is not a claim that every dependency or sample is secure: `pip-audit`, `npm audit`, and .NET vulnerability checks were not completed. GitHub Dependabot/secret-scanning settings and alerts could not be fully inspected because the API returned 403; a CodeQL workflow was not found in the checked workflow set, although the PR's CodeQL status check passed. No credential values or locations are reproduced here.

## Phase 6: new-finding triage

| ID | Module or path | Finding | Category / label | Severity | Decision | Linked issue or PR |
|---|---|---|---|---|---|---|
| T1 | English documentation and Workshop notebooks | Stale Foundry Local CLI commands and fixed endpoint assumptions | Content error / `documentation` | High | Fix in this branch; remaining old SDK/API usage needs a focused follow-up | #214 is related to Module06; no direct match for most paths |
| T2 | Module02 and introduction | Incorrect model identifiers, unsupported model claims, and unsourced quantitative claims | Content error / `documentation` | Medium–High | Fixes applied; uncertain claims are qualified or removed | None identified |
| T3 | Workshop/scripts | Validation scripts had syntax/import/status/output handling defects | Broken sample / `bug` | Medium | Fix in this branch; validator passes 8/8 | None identified |
| T4a | Module08 samples 01–07 and 09–10 | Foundry Local Python SDK calls do not consistently match the declared dependency versions | Broken sample / `bug` | High | Filed approved issue [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219); document supported versions and migrate or pin affected samples. | No direct match; #214 concerns a translation report |
| T4b | WorkshopForAgentic Acts 1–3 | Agent Framework and Ollama examples use inconsistent or outdated APIs and dependencies | Broken sample / `bug` | High | Filed approved issue [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223); align package versions, APIs, and setup instructions before claiming end-to-end support. | None identified |
| T5 | Module08 sample 08 | Declared Electron builder version is invalid, the lockfile is absent, and README/script paths are missing | Broken sample / `bug` | High | Filed approved issue [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224); repair the manifest and referenced files, then validate install/build/tests. | None identified |
| T6a | Module01 | Platform and inference examples include unsupported or outdated API usage | Content error / `documentation` | Medium–High | Filed approved issue [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218); check runnable snippets against official references. | None identified |
| T6b | Module04 | Optimization framework commands, flags, and package extras need verification and correction | Content error / `documentation` | High | Filed approved issue [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222); verify each framework walkthrough and update unsupported steps. | #210 is a separate hardware-guide enhancement |
| T6c | Module05 | Distillation and fine-tuning examples include unsupported Azure ML/Olive entry points or unverified configuration | Content error / `documentation` | Medium–High | Filed approved issue [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220); validate commands and label conceptual examples. | None identified |
| T6d | Module06 | Agent Framework, function-calling, and MCP examples need API/version verification | Content error / `documentation` | High | Filed approved issue [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221); update examples and transport terminology against current official references. | #214 is related to a translation report; #211 proposes a separate MCP resource |
| T7 | Restricted security finding | Potential sensitive-data match requires private verification; details are withheld | Security / private | Unassigned pending verification | Private reporting required; no report was submitted because the endpoint was unavailable. | No public issue/PR |

The seven public issues above were filed after the user approved the dry-run plan. Each uses the existing bug-report template and an existing `bug` or `documentation` label. The restricted security finding was not filed publicly.

## Phase 7: content update scope

The edits focused on confirmed, high-confidence corrections rather than rewriting every lesson. The module READMEs do not yet all have a uniform overview/objectives/prerequisites/setup/run/troubleshooting/security/next-steps structure, and several code samples remain incompatible with current packages. No translations were edited. `CHANGELOG.md` records this review's update.

## Phase 8: delivery blockers and recommended next steps

- Privately verify the restricted scan match; if it is a live credential, rotate it and assess history remediation. No private report was submitted, and the scan's full-history coverage is incomplete because required Git objects were unavailable.
- Fix the current Foundry Local SDK mismatch before claiming Module08 or Workshop end-to-end compatibility.
- Repair the Electron sample's dependency manifest/lockfile and missing referenced files, then run its unit and build checks.
- Port WorkshopForAgentic to current Agent Framework/Ollama APIs and run Acts 1–3, including approval gates.
- Replace or explicitly mark unverified Module01/04/05/06 API snippets as conceptual, then verify them against reachable official sources.
- Run notebook execution and dependency audits in a provisioned environment; validate Windows-only and GPU/NPU samples on supported hardware.
- Inspect Dependabot, secret-scanning, and CodeQL settings with maintainer permissions; add CodeQL only after repository owners decide the policy.
- This report accompanies the review PR. End-to-end and private follow-up limitations above remain explicit and require maintainer attention.
