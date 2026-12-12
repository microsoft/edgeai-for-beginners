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
- Python compilation, Workshop validation, notebook JSON parsing, and static notebook code-cell syntax checks passed. Workshop validation passed 8/8 samples; the current helper and CLI tests pass 7/7.
- Bounded Windows revalidation on the updated SDK code confirmed the helper, five Workshop flows, Module08 samples 05/10, and the remote-endpoint policy checks; two missing-dependency and uncached-model limits remain.
- A targeted Windows check on exact head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` passed the corrected session04 notebook setup and a local inference assertion; this does not establish full notebook execution.
- An isolated Windows smoke test with Foundry Local SDK 2.5.0 passed in-process chat/streaming and localhost HTTP chat/SSE using the current `qwen3-0.6b` catalog alias. This did not validate the course samples end to end.
- Headless execution was attempted for 13 notebooks on the predecessor PR revision; none completed end to end. Failures stopped at missing configuration, SDK imports, dependencies, a missing helper import, or a test-harness guard.
- Ollama, Agent Framework, cloud, GPU/NPU, and complete notebook execution remain unvalidated. The Electron app also cannot be clean-installed because its lockfile is missing.
- Migrated the Module08 and Workshop examples from the legacy Foundry Local Python API to SDK 2.5.0, aligned OpenAI requirements, explicitly started the optional web service before reading its endpoint, and corrected the Workshop router import. Bounded updated-head Windows checks confirmed the helper and several sample flows; remaining limits are recorded in Phase 4.
- Replaced GitHub Models guidance with Microsoft Foundry guidance and removed unverified cloud model IDs from deployment examples. Cloud examples remain placeholders unless public lifecycle evidence proves the exact GA model/version/offer/region will not be deprecated before 2027-08-12; a later retirement date alone is insufficient.
- The user confirmed the strict eight-month gate requires explicit evidence that a cloud offer won't be deprecated before 2027-08-12. No exact qualifying GA offer was verified; the evaluated candidate doesn't establish that runway, so no concrete cloud model is recommended and deployment IDs remain placeholders.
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
- Updated the Module08 chat application's Chainlit requirement to 2.12.0; static source review found no use of the changed MCP configuration paths.
- Migrated Module08 and Workshop Python examples and notebooks to Foundry Local SDK 2.5.0, which uses the `foundry_local_sdk` package and in-process inference by default. Aligned OpenAI requirements, explicitly started the optional web service before using its bound URL, used resolved model IDs for HTTP requests, surfaced request failures, and fixed the Workshop session06 router import path.
- Replaced the retired GitHub Models walkthrough with Microsoft Foundry project/client guidance and a deployment-name placeholder. Examples require checking the exact GA model/version/offer/region lifecycle; they do not treat a later retirement date as proof of a later deprecation date.
- Updated runnable Ollama tags against the official tag pages and added a warning that hosted Phi-4 Managed Compute offers retire before the cloud-model cutoff. Local/open-weight availability is treated separately from cloud retirement.
- Clarified that Chainlit all-interface binding is a deployment configuration that requires network controls.
- Corrected stale relative links in the Module07, Workshop, and WorkshopForAgentic English guides.

### Significant findings still requiring work

These are static-analysis findings; not every external source was reachable, and uncertain claims are marked as such.

| Area | Finding | Severity | State / evidence |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0 uses `foundry_local_sdk`, requires `openai>=2.24.0`, configures the optional web service with `Configuration.WebService`, requires explicitly starting that service before reading bound URLs, and HTTP inference needs the resolved model variant ID rather than the catalog alias. The old code used legacy imports and pins; samples 05/06 also suppressed a 404 and exited successfully. | High | SDK migration, dependency alignment, `WebService` configuration, explicit startup, visible request failures, and the router-path fix are implemented. The [tagged SDK 2.5.0 configuration source](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) confirms the constructor. Windows evidence on predecessor PR head `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` confirmed the migration issues; revalidation on the updated head is pending. |
| Electron sample 08 | `electron-builder@28.3.2` does not exist in npm metadata; `package-lock.json` is missing, and README/scripts reference paths absent from the sample directory. | High | Unresolved. `npm ci` cannot proceed without a lockfile; no dependency installation/build was possible. |
| WorkshopForAgentic | Several examples use outdated Microsoft Agent Framework APIs and older Ollama client parameters; package versions and runtime requirements are inconsistent. | High | Unresolved; package install and end-to-end Ollama/DevUI tests were not available. |
| Module01 | Static review found outdated or unsupported PyTorch quantization, DirectML, OpenVINO, TensorRT, Qualcomm, and Windows API snippets. | Medium–High | Unresolved. Vendor documentation was unreachable for some claims; review evidence and confidence are recorded in the source audit notes. |
| Module04 | Olive, OpenVINO, MLX, and Qualcomm QNN lessons include deprecated or unsupported commands, flags, package extras, and APIs. | High | Unresolved; current docs and dependencies could not be fully obtained or run. |
| Module05 | The distillation example uses an unsupported Azure ML entry point; Olive fine-tuning examples contain unverified commands and configs. | Medium–High | Unresolved; several examples need replacement or explicit pseudocode labels. |
| Module06 | Some Agent Framework/MCP examples and transport terminology still need review; cloud examples require an exact provider/model lifecycle check. | High | Foundry Local SDK examples were updated and the DashScope model is now a placeholder requiring a published qualifying lifecycle date. MCP/version and remaining Agent Framework claims still need verification. |
| Links and sources | A local path check covered 312 internal Markdown/notebook links and 7 local image paths; no targets were missing after the relative-link fixes. Heading-fragment validation and reliable checks of many Learn, Hugging Face, Ollama, vendor, and MCP URLs remain incomplete because of network restrictions. | N/A | Do not infer a 404 from an unavailable host. Recheck external links and heading fragments from a network that can reach the sources. |

The fixes do not establish that every snippet or runtime is current. The table below separates cloud retirement commitments from local/open-model catalog availability; an absent retirement date is not a guarantee of continued availability.

## Model inventory and lifecycle

Inventory checked 2026-12-12 across English documentation, samples, notebooks, and configuration. The eight-month cloud cutoff is 2027-08-12. Hosted Phi-4 Managed Compute offers with earlier announced retirement dates are not recommended for new cloud deployments. Other cloud examples use deployment placeholders, not selected model IDs. A current catalog snapshot was also checked for every runnable Foundry Local alias listed below. Catalog presence establishes availability in that snapshot, not an eight-month lifecycle guarantee.

| Model names, aliases, and IDs remaining | Provider and use | Availability evidence as of 2026-12-12 | Lifecycle and decision |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute offers; also discussed as local/open-weight model families | [Microsoft Foundry retirement schedule](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule), checked 2026-12-12; the lesson distinguishes hosted offers from local weights | The four hosted offers are listed for retirement on 2027-01-17, before the cutoff. The date does not apply to local/open-weight copies. Do not select these hosted offers for new cloud deployments. |
| `your-deployment-name` (including former `gpt-4` examples); Foundry project endpoint and OpenAI-compatible resource endpoint | Microsoft Foundry cloud examples | Current Foundry project/client and OpenAI-compatible endpoint guidance in [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), checked 2026-12-12 | Placeholder only; no cloud model ID is selected. The strict deprecation cutoff is confirmed, and no exact qualifying GA offer was verified to remain non-deprecated through 2027-08-12. GitHub Models retired 2026-07-30; no runnable GitHub Models ID remains. |
| `DASHSCOPE_MODEL` with `qwen_dashscope` provider | Alibaba Cloud Model Studio/DashScope example in Module06 | Provider configuration remains; no concrete model ID is hard-coded. See the [Alibaba Cloud Model Studio deprecation schedule](https://www.alibabacloud.com/help/en/model-studio/model-depreciation), checked 2026-12-12 | No specific model was verified or selected. Require explicit provider lifecycle evidence that the exact model will not be deprecated before 2027-08-12; a later retirement date alone is insufficient. No cloud call was made. |
| Foundry Local aliases: `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`; resolved variant `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI, local inference examples | Every runnable alias was matched to a non-archived chat-completion artifact in the [Foundry Local on Azure Local catalog snapshot](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md), snapshot date 2026-12-09 (219 entries). The Windows SDK 2.5.0 runtime independently listed 51 models and resolved `qwen3-0.6b` to `qwen3-0.6b-generic-cpu:4`; the other aliases were not individually queried on that desktop runtime. | The Azure Local snapshot confirms catalog entries, not desktop SDK availability on every device. No published per-model retirement schedule or eight-month guarantee was found. Prose-only names include `Phi-4`, bare `deepseek-r1`, and `llama-3.2`; `phi-4-mini-cpu` appears only as a negative example. These are not documented as runnable Foundry Local aliases. |
| Ollama local tags: `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`; prose/example names include `phi3`, `gemma3`, `llama3`, `mistral`, and `codellama` | Ollama local models across Modules03/06 and WorkshopForAgentic | Official [Ollama tag pages](https://ollama.com/library) were checked 2026-12-12; the exact TinyLlama tag was corrected to a currently listed tag. Direct page fetch was unavailable in the Linux validation environment. | Ollama's [model lifecycle guidance](https://docs.ollama.com/cloud/model-lifecycle), checked 2026-12-12, says cloud retirements do not affect local models and lists no scheduled cloud retirements. No per-tag retirement dates are published; current library listing is not a lifecycle guarantee. |
| Custom Ollama Modelfile names: `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | User-created local names, not upstream model IDs | Created from local Modelfiles in the English examples | No upstream retirement date applies to a user-created name; check the underlying model and source separately. |
| Hugging Face/open-weight IDs: `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`, and the `mnist-12` ONNX model | Local/self-hosted or browser examples in Modules02–06, Module08, Workshop, and WorkshopForAgentic | The repository references these IDs; official [Hugging Face model cards](https://huggingface.co/models) and specific linked cards were checked 2026-12-12 where reachable. Some model hosts could not be fetched directly. | No published retirement dates were found in the cited model-card metadata. Availability must be checked at use time; this does not establish an eight-month guarantee. |

Model names appearing only as family prose, negative examples, or user-supplied custom Ollama Modelfile names are not treated as selected deployments. No cloud model was inference-tested; cloud authentication availability was not verified.

### Cloud lifecycle cutoff check

The [official Microsoft retirement schedule](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) distinguishes the deprecation field from the retirement date. The candidate `gpt-4.1-nano` version `2025-04-14` is listed as GA in the [Foundry model catalog](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure), and the [region-availability table](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) lists Global Standard availability in East US 2. Its lifecycle row says deprecation is **“No earlier than 2027-04-14”** and retirement is **2028-04-13**. The retirement date is after the cutoff, but the earliest published deprecation date is before it; therefore, this candidate does not prove that the model will remain non-deprecated through 2027-08-12. Per the user's confirmed policy, it is not selected. Deployment name/resource settings remain placeholders.

The [retirement schedule](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) lists `gpt-oss-120b` version `1` as GA with a 2027-09-15 retirement, while the [Microsoft Foundry model catalog](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) labels the offer Preview. Because these official pages disagree on lifecycle status, it is excluded as a recommendation.

### Foundry Local alias catalog cross-check

The 2026-12-09 Azure Local catalog snapshot contains these current CPU chat-completion artifacts for all 13 runnable Foundry Local aliases in the English-source inventory. The snapshot is a registry/catalog reference for Foundry Local on Azure Local; it is not a promise that every artifact appears on every Foundry Local SDK 2.5.0 desktop device. Exact runtime availability remains hardware/catalog-dependent.

| Runnable alias | Listed CPU model variant |
|---|---|
| `qwen3-0.6b` | `qwen3-0.6b-generic-cpu:4` |
| `qwen3-1.7b` | `qwen3-1.7b-generic-cpu:2` |
| `phi-4-mini` | `Phi-4-mini-instruct-generic-cpu:5` |
| `phi-3.5-mini` | `Phi-3.5-mini-instruct-generic-cpu:2` |
| `qwen2.5-0.5b` | `qwen2.5-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-1.5b` | `qwen2.5-1.5b-instruct-generic-cpu:4` |
| `qwen2.5-7b` | `qwen2.5-7b-instruct-generic-cpu:4` |
| `qwen2.5-14b` | `qwen2.5-14b-instruct-generic-cpu:4` |
| `qwen2.5-coder-0.5b` | `qwen2.5-coder-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-coder-7b` | `qwen2.5-coder-7b-instruct-generic-cpu:4` |
| `gpt-oss-20b` | `gpt-oss-20b-generic-cpu:1` |
| `deepseek-r1-7b` | `deepseek-r1-distill-qwen-7b-generic-cpu:4` |
| `mistral-7b-v0.2` | `mistralai-Mistral-7B-Instruct-v0-2-generic-cpu:3` |

## Phase 4: sample and notebook validation

Statuses distinguish static validation from an actual runtime test. `🔒` means runtime validation was blocked by the required local service, credentials, hardware, or platform. `❌` means a documented clean install/build cannot currently complete.

The Windows notebook runs used isolated processes and explicit environment setup; notebook package-install cells were skipped after those isolated installs. The validator did not alter saved Foundry settings or the default model cache.

| Sample or notebook group | Status | Commands/evidence and limits |
|---|---|---|
| Module07 platform examples | 🔒 Needs platform validation | Documentation only in this checkout; no Windows project was found to build. Windows ML/Phi Silica execution was unavailable on Linux. |
| Module08 sample 01 | ✅ Original script passed; notebook pending | On Windows at `f55fc4844a2d2b516176afbae08904bfebb9746c`, original-script HTTP inference returned 200 using resolved variant `qwen3-0.6b-generic-cpu:4`; deliberate 404 failure exited nonzero. The notebook still requires a configured HTTP endpoint. |
| Module08 sample 02 | ✅ Original script passed; notebook pending | On Windows at `f55fc4844a2d2b516176afbae08904bfebb9746c`, original-script HTTP inference and streaming passed using resolved variant `qwen3-0.6b-generic-cpu:4`; deliberate 404 failure exited nonzero. |
| Module08 sample 03 | 🔒 Not run | Interactive CLI model operations; no model discovery or benchmark run. |
| Module08 sample 04 | 🔒 Package availability blocker | Chainlit was updated to 2.12.0, but its `literalai` dependency could not be installed in the isolated validation environment. The updated SDK integration has not had a clean install or runtime check. |
| Module08 sample 05 | ✅ Passed, including failure path | On Windows at `e9febb0fe11e78186cc88ca80d44ff93ebb75acc`, real 404 failure now exits nonzero as intended. Three successful calls had passed on the predecessor validation head. |
| Module08 sample 06 | ✅ Original script passed; notebook pending | On Windows at `f55fc4844a2d2b516176afbae08904bfebb9746c`, real HTTP inference passed with the resolved variant and deliberate 404 failure exited nonzero. The notebook isolation guard remains a harness limitation. |
| Module08 sample 07 | 🔒 Package availability blocker | Requirements were aligned with SDK 2.5.0; dependency installation was blocked in the validation environment, so direct API, streaming, and SDK calls were not tested. |
| Module08 sample 08 (Electron) | 🔒 Not run; clean install unverified | JavaScript SDK 2.0.0/runtime 2.5.0 guidance and code were updated. Node/npm installation and runtime checks were not authorized; the missing `package-lock.json` still prevents a reproducible clean install, and the Electron builder manifest issue remains unresolved. |
| Module08 sample 09 | ❌ Blocked by incomplete agentic_system package | On Windows at `f55fc4844a2d2b516176afbae08904bfebb9746c`, SDK/OpenAI imports succeeded but the sample stopped at missing `agentic_system.base_agent`. The checked-out package also lacks additional modules imported by its orchestrator; this requires a broader implementation and is not represented as an SDK failure. |
| Module08 sample 10 | ✅ Passed, including cleanup and failure path | On Windows at `e9febb0fe11e78186cc88ca80d44ff93ebb75acc`, `SimpleFoundryTool` returned nonempty text on HTTP 200 and a structured failure on HTTP 404; both subprocesses exited cleanly without the prior atexit exception. |
| Workshop Python sessions 01–06 (8 scripts) | ⚠️ Partial runtime validation | Windows at `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` confirmed real 200 inference for sessions 01, 03, 04, 05, and 06 pipeline; session01 also streamed. Direct helper and general router checks passed. Session02 RAG scripts were blocked by missing `sentence_transformers`. Session06 router returned its retained-model summary but exited nonzero when uncached specialized aliases were selected; the download guard prevented extra model downloads. |
| Module08 notebooks (5 attempted) | ⚠️ Static checks only; no updated-head execution | On predecessor head `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`, headless `nbconvert` attempted 13 notebooks with zero end-to-end passes. The first failures were missing `BASE_URL`, Chainlit, legacy SDK imports, or the test-harness guard. The notebooks have since been migrated and syntax-checked, but no current-head inference or full execution has been demonstrated. |
| Workshop notebooks (8 selected cells, plus targeted session04 recheck) | ⚠️ Selected setup checks only; no full notebook execution | On `e9febb0fe11e78186cc88ca80d44ff93ebb75acc`, selected setup checks passed for sessions 01, 03, 05, and 06 pipeline; session01 included real chat/streaming, and the pipeline probe used the original chat function. Both session02 RAG notebooks stopped at missing `sentence_transformers`. Session04 cell 15 raised `NameError` because it unpacked away the client before reading `client.base_url`. On exact head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`, original session04 cells 7/9/13/15 passed through `nbconvert`; the client is bound and endpoint setup completes. A bounded assertion through the original notebook `run()` returned HTTP 200, nonempty greeting text, and 28 total tokens with the retained model variant. Session06 router initialized its retained model, then the guard rejected uncached `phi-4-mini` before download. This is selected-cell and targeted-flow evidence only, not full notebook execution. |
| WorkshopForAgentic Act 1 notebooks (4) | 🔒 Not executed | Static syntax checks passed; Windows predecessor checks launched first code cells, which stopped on missing dependencies. Ollama model download and current Agent Framework behavior were not verified. |
| WorkshopForAgentic Acts 2–3 | 🔒 Needs Ollama / Agent Framework / audio runtime | Python compilation passed; workflows, DevUI, speech generation, and human approval gates were not run. Static review found incompatible API usage. |
| Modules 03–06 inline code | 🔒 Not executed | Markdown snippets were reviewed statically only. No dedicated executable test harness was found. |

### Windows runtime evidence

The original Windows checks were performed on frozen predecessor PR head `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`. The environment used Windows, Python **3.13.14**, Foundry Local SDK **2.5.0**, OpenAI SDK **3.65.0**, and a read-only inspection of CLI **0.14.0**. CLI help confirmed `model info`, `model download`, and `model unload`; this was not command execution. **2/2 mocked utility tests**, the **8/8 static validator**, AST checks for **53 Python files**, and syntax checks for **17 notebooks** passed. The separate headless `nbconvert` run attempted 13 notebooks and had zero end-to-end passes; the table above records the blockers. In a Foundry Local SDK 2.5.0 smoke test, in-process chat/streaming and localhost HTTP chat/SSE passed with alias `qwen3-0.6b`, resolved to `qwen3-0.6b-generic-cpu:4` (593 MB, CPU, not marked deprecated; 51 models were listed in that runtime catalog). SDK 2.5.0 requires `openai>=2.24.0`; the Workshop's old OpenAI pin and older sample-specific SDK pins were incompatible and are now aligned. The app, cache, and log paths were isolated; saved Foundry settings and the default cache were unchanged.

A separate Windows check on PR head `f55fc4844a2d2b516176afbae08904bfebb9746c` confirmed real HTTP 200 inference for original Module08 samples 01/02/05/06 with exact resolved variant `qwen3-0.6b-generic-cpu:4`; sample 02 streaming and three sample 05 calls also passed. Deliberate 404s were visibly nonzero for samples 01/02/06; sample 05 printed the failure but exited 0, so its error path was corrected and then passed on `e9febb0fe11e78186cc88ca80d44ff93ebb75acc`. Sample 09 passed SDK/OpenAI imports but stopped on missing `agentic_system.base_agent`; related package modules are also absent, so it remains blocked. Sample 10 returned nonempty text on HTTP 200 and an explicit error on 404, then raised an atexit RuntimeError because its cleanup ran after SDK shutdown; its cleanup was corrected and then passed on `e9febb0fe11e78186cc88ca80d44ff93ebb75acc`. The corrected `Configuration.WebService` helper also passed Windows revalidation. No inference claim applies to helper-dependent Workshop flows on `f55fc484`. No Ollama, cloud, Node/npm, or Windows project build ran under the user's Python-only validation choice.

Bounded Windows revalidation on `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` confirmed successful helper initialization using `Configuration.WebService(urls=...)`; real HTTP 200 inference passed for Workshop sessions 01/03/04/05/06 pipeline, with session01 streaming. Session02 remained blocked by missing `sentence_transformers`. The session06 router's general summary used the retained model, while selected uncached specialized models were rejected by the download guard. Seven direct endpoint-policy cases passed (remote HTTP rejected, HTTPS accepted syntactically, and loopback HTTP allowed); no remote endpoint request was made. Module08 sample05's HTTP 404 now exits nonzero; sample10's HTTP 200 and structured 404 probes both exited cleanly with no atexit exception. The eight selected notebook setup checks on this head were not full notebook executions; their outcomes are recorded above. On exact current head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`, original session04 cells 7/9/13/15 passed through `nbconvert`; endpoint setup completed with the returned client bound. A bounded assertion through the notebook's original `run()` returned HTTP 200, nonempty greeting text, and 28 total tokens using the retained model variant. This targeted success does not imply full notebook execution or change the remaining blockers. All owned resources were stopped/closed and unloaded; no private Python processes remained. Transient SDK/Jupyter state was cleaned, with no installs, model downloads, source/public changes, or saved-setting/default-cache changes.

Additional verification:

- Static JSON/code-cell syntax check: 17 notebooks and 148 ordinary Python code cells; IPython magics were excluded from AST parsing.
- `node --check Module08/samples/08/electron.js`: passed; this does not replace dependency installation or Electron tests.
- `python Workshop/scripts/lint_markdown_cli.py --verbose`: passed over 97 Markdown files after migrating remaining Module08 examples to `foundry run` and `foundry server status`. Focused CLI-linter and Workshop utility tests pass **7/7**; Workshop sample validation passed **8/8**. The latest local check parsed all Workshop notebook JSON and **61** Python code cells after excluding notebook shell/line magics.
- Required package installation was blocked by package availability in the validation environment; no internal package-source details are included. The focused Windows environment confirmed Foundry Local SDK 2.5.0 requires `openai>=2.24.0`, and requirements are now aligned. `pip-audit` is unavailable; `npm audit --omit=dev` could not run because the Electron lockfile is missing; no .NET project files were found for `dotnet list package --vulnerable`.
- The Linux environment lacked `foundry`, `ollama`, and `jupyter`/`nbconvert`; Windows provided the isolated SDK and notebook checks described above. No .NET project files were found. Azure CLI was not installed, so cloud authentication was not verified and no cloud test was run. GPU and NPU validation were unavailable.

## Phase 5: security review

| ID | Area | Finding | Severity | CVE or CWE | Fix | Disclosure route |
|---|---|---|---|---|---|---|
| S1 | Restricted security follow-up | A redacted scan found a potential credential-pattern match in accessible history. Validity and impact are unconfirmed; details are withheld. | High (provisional; private verification required) | Withheld | Verify privately; revoke/rotate if valid and assess history remediation. No public details or credential values are included. | Private reporting route; no report was submitted. |
| S2 | Local server exposure | Several local examples previously bound to all interfaces. | Low | CWE-668 | Changed local defaults to loopback; cloud-container examples retain container binding and now require authenticated, access-controlled ingress. | Public documentation fix |
| S3 | Chainlit dependency | The prior declared release was affected by private dependency alerts; details are withheld. | High (alert details withheld) | Withheld | Updated the declared release to 2.12.0; clean installation and runtime validation remain blocked by package availability in the test environment. | Public dependency update; advisory details remain private |
| S4 | RAG evaluation dependency | A low-severity advisory has no patched upstream release; details are withheld. | Low | Withheld | No unverified version was guessed. Keep the synthetic, text-only flow and avoid the affected processing path pending maintainer review. | Private maintainer follow-up |
| S5 | Workshop remote endpoint | Non-loopback HTTP endpoints could send prompts and responses without transport encryption. | Medium | CWE-319 | The helper now requires HTTPS except for localhost/loopback; a focused unit test verifies rejection of remote HTTP. Windows revalidation remains pending. | Fixed in this PR |

The redacted scan attempted all six local refs and the sparse working tree. At scan time it covered seven branch-only commits, but stopped before completing the full history because 2,785 Git objects were missing; sparse-excluded and ignored worktree files were not scanned. The two later follow-up commits were separately scanned in their changed files with Gitleaks and produced no matches. The checkout is non-shallow with 656 commits reachable from `origin/main`, but this is not complete secret-scan coverage. This finding requires private verification; the private advisory/report endpoint was unavailable, so no report was submitted. The coordinator confirmed Dependabot alerts and security updates, secret scanning, and push protection are enabled; no open secret-scanning alerts were returned. Alert specifics remain private, and no unpatched dependency version was guessed. This is not a claim that every dependency or sample is secure: `pip-audit`, `npm audit`, and .NET vulnerability checks were not completed. A CodeQL workflow was not found in the checked workflow set, although the PR's CodeQL status check passed. No credential values or locations are reproduced here.

The focused read-only code review identified S5. The current source change applies the HTTPS requirement, and a regression test plus seven Windows endpoint-policy cases passed; no remote endpoint request was made and the final mitigation has not been independently re-reviewed. The historical match and incomplete dependency audits remain unresolved.

## Phase 6: new-finding triage

| ID | Module or path | Finding | Category / label | Severity | Decision | Linked issue or PR |
|---|---|---|---|---|---|---|
| T1 | English documentation and Workshop notebooks | Stale Foundry Local CLI commands and fixed endpoint assumptions | Content error / `documentation` | High | Fix in this branch; remaining old SDK/API usage needs a focused follow-up | #214 is related to Module06; no direct match for most paths |
| T2 | Module02 and introduction | Incorrect model identifiers, unsupported model claims, and unsourced quantitative claims | Content error / `documentation` | Medium–High | Fixes applied; uncertain claims are qualified or removed | None identified |
| T3 | Workshop/scripts | Validation scripts had syntax/import/status/output handling defects | Broken sample / `bug` | Medium | Fix in this branch; validator passes 8/8 | None identified |
| T4a | Module08 samples 01–07 and 09–10 | Foundry Local Python SDK calls do not consistently match the declared dependency versions | Broken sample / `bug` | High | Filed approved issue [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219); document supported versions and migrate or pin affected samples. | No direct match; #214 concerns a translation report |
| T4b | WorkshopForAgentic Acts 1–3 | Agent Framework and Ollama examples use inconsistent or outdated APIs and dependencies | Broken sample / `bug` | High | Filed approved issue [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223); align package versions, APIs, and setup instructions before claiming end-to-end support. | None identified |
| T5 | Module08 sample 08 | Declared Electron builder version is invalid, the lockfile is absent, and README/script paths are missing | Broken sample / `bug` | High | Filed approved issue [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224); repair the manifest and referenced files, then validate install/build/tests. | None identified |
| T8 | Dependencies | One private alert has no patched release; package/advisory details are withheld here | Security / private | Low (alert metadata) | Record for maintainers; no version change was made without an upstream fix. | Private Dependabot alert |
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
- Review the private dependency alert with no patched version and identify a supported mitigation before changing its requirement.
- This report accompanies the review PR. End-to-end and private follow-up limitations above remain explicit and require maintainer attention.
