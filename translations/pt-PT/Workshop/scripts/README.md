# Scripts do Workshop

Este diretório contém scripts de automatização e suporte utilizados para manter a qualidade e a consistência dos materiais do Workshop.

## Conteúdo

| Ficheiro | Finalidade |
|------|---------|
| `lint_markdown_cli.py` | Analisa blocos de código Markdown para impedir padrões de comandos obsoletos da CLI Foundry Local. |
| `export_benchmark_markdown.py` | Executa um benchmark de latência com vários modelos e gera relatórios em Markdown + JSON. |

## 1. Linter de padrões da CLI em Markdown

`lint_markdown_cli.py` analisa todos os ficheiros não traduzidos `.md` em busca de padrões não permitidos da CLI Foundry Local **dentro de blocos de código delimitados** (``` ... ```). O texto explicativo pode ainda mencionar comandos obsoletos por contexto histórico.

### Padrões obsoletos (Bloqueados dentro de blocos de código delimitados)

O linter bloqueia padrões obsoletos da CLI. Em vez disso, utilize alternativas modernas.

### Substituições obrigatórias
| Obsoleto | Utilizar em alternativa |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | script de benchmark + ferramentas do sistema (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Códigos de saída
| Código | Significado |
|------|---------|
| 0 | Não foram detetadas violações |
| 1 | Foi encontrado um ou mais padrões obsoletos |

### Execução local
A partir da raiz do repositório (recomendado):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook de pré-commit (Opcional)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Isto bloqueia commits que introduzam padrões obsoletos.

### Integração CI
Um workflow do GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) executa o linter em cada push e pull request para `main` e `Reactor` ramos. Os trabalhos com falhas têm de ser corrigidos antes da integração.

### Adicionar novos padrões obsoletos
1. Abra `lint_markdown_cli.py`.
2. Acrescente um tuplo `(regex, suggestion)` à `DEPRECATED` lista. Utilize uma expressão regular literal e inclua `\b` limites de palavra, quando apropriado.
3. Execute o linter localmente para verificar a deteção.
4. Faça commit e push; a CI aplicará a nova regra.

Adição de exemplo:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Permitir menções explicativas
Como só são aplicadas regras aos blocos de código delimitados, pode descrever comandos obsoletos com segurança no texto narrativo. Se *tiver mesmo de* os mostrar dentro de um bloco de código delimitado para contraste, adicione um bloco delimitado **sem** três plicas invertidas (por exemplo, com indentação ou entre aspas) ou reescreva-os em pseudocódigo.

### Ignorar ficheiros específicos (Avançado)
Se necessário, coloque exemplos antigos num ficheiro separado fora do repositório ou mude a extensão enquanto estiver a redigir. As exclusões intencionais de cópias traduzidas são automáticas para (caminhos que contenham `translations`).

### Resolução de problemas
| Problema | Causa | Resolução |
|-------|-------|-----------|
| O linter assinala uma linha que atualizou | Expressão regular demasiado abrangente | Restrinja o padrão com um limite de palavra adicional (`\b`) ou âncoras |
| A CI falha, mas localmente passa | Versão diferente do Python ou alterações não confirmadas | Volte a executar localmente, certifique-se de que a árvore de trabalho está limpa e verifique a versão do Python do workflow (3.11) |
| Necessidade de contornar temporariamente | Correção urgente | Aplique a correção imediatamente a seguir; considere utilizar um ramo temporário e abrir um PR de seguimento (evite adicionar opções para contornar a verificação) |

### Justificação
Manter a documentação alinhada com a *atual* interface estável da CLI evita fricções no workshop, previne confusões entre os participantes e centraliza a medição do desempenho através de scripts Python mantidos, em vez de subcomandos da CLI que vão divergindo.

---
Mantido como parte do conjunto de ferramentas de qualidade do workshop. Para melhorias (por exemplo, sugestões de correção automática ou geração de relatórios HTML), abra uma issue ou submeta um PR.

## 2. Script de validação de exemplos

`validate_samples.py` valida todos os ficheiros de exemplo Python quanto à sintaxe, às importações e à conformidade com as boas práticas.

### Utilização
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

### O que verifica
- ✅ Validade da sintaxe Python
- ✅ Presença das importações necessárias
- ✅ Implementação do tratamento de erros (modo verboso)
- ✅ Utilização de sugestões de tipo (modo verboso)
- ✅ Docstrings das funções (modo verboso)
- ✅ Ligações de referência do SDK (modo verboso)

### Variáveis de ambiente
- `SKIP_IMPORT_CHECK=1` - Ignorar validação de importações
- `SKIP_SYNTAX_CHECK=1` - Ignorar validação de sintaxe

### Códigos de saída
- `0` - Todos os exemplos passaram na validação
- `1` - Um ou mais exemplos falharam

## 3. Executor de testes de exemplos

`test_samples.py` executa testes de verificação rápida em todos os exemplos para confirmar que são executados sem erros.

### Utilização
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

### Pré-requisitos
- Serviço Foundry Local em execução: `foundry server start`
- Modelos carregados: `foundry run phi-4-mini`
- Dependências instaladas: `pip install -r requirements.txt`

### O que testa
- ✅ O exemplo pode ser executado sem erros durante a execução
- ✅ É gerada a saída necessária
- ✅ Tratamento adequado de erros em caso de falha
- ✅ Desempenho (tempo de execução)

### Variáveis de ambiente
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modelo a utilizar para os testes
- `TEST_TIMEOUT=30` - Tempo limite por exemplo, em segundos

### Falhas esperadas
Alguns testes poderão falhar se as dependências opcionais não estiverem instaladas (por exemplo, `ragas`, `sentence-transformers`). Instale com:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Códigos de saída
- `0` - Todos os testes passaram
- `1` - Um ou mais testes falharam

## 4. Exportador de benchmarks para Markdown

Script: `export_benchmark_markdown.py`

Gera uma tabela de desempenho reproduzível para um conjunto de modelos.

### Utilização
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Saídas
| Ficheiro | Descrição |
|------|-------------|
| `benchmark_report.md` | Tabela Markdown (média, p95, tokens/seg., primeiro token opcional) |
| `benchmark_report.json` | Matriz de métricas em bruto para comparação de diferenças e histórico |

### Opções
| Opção | Descrição | Predefinição |
|------|-------------|---------|
| `--models` | Aliases de modelos separados por vírgulas | (obrigatório) |
| `--prompt` | Prompt utilizado em cada iteração | (obrigatório) |
| `--rounds` | Iterações por modelo | 3 |
| `--output` | Ficheiro de saída Markdown | `benchmark_report.md` |
| `--json` | Ficheiro de saída JSON | `benchmark_report.json` |
| `--fail-on-empty` | Código de saída diferente de zero se todos os benchmarks falharem | desativado |

Variável de ambiente `BENCH_STREAM=1` adiciona a medição da latência do primeiro token.

### Notas
- Reutiliza `workshop_utils` para garantir inicialização e colocação em cache consistentes dos modelos.
- Se for executado a partir de um diretório de trabalho diferente, o script tenta caminhos alternativos para localizar `workshop_utils`.
- Para comparar GPU: execute uma vez, ative a aceleração através da configuração da CLI, volte a executar e compare as diferenças no JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->