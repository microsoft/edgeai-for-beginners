# Scripts do Workshop

Este diretório contém scripts de automação e suporte usados para manter a qualidade e a consistência dos materiais do Workshop.

## Conteúdo

| Arquivo | Finalidade |
|------|---------|
| `lint_markdown_cli.py` | Verifica cercas de código Markdown para bloquear padrões obsoletos de comandos da CLI do Foundry Local. |
| `export_benchmark_markdown.py` | Executa um benchmark de latência com vários modelos e gera relatórios em Markdown + JSON. |

## 1. Verificador de padrões da CLI no Markdown

`lint_markdown_cli.py` verifica todos os arquivos não traduzidos `.md` quanto a padrões não permitidos da CLI do Foundry Local **dentro de blocos de código cercados** (``` ... ```). A prosa informativa ainda pode mencionar comandos obsoletos para fins de contexto histórico.

### Padrões obsoletos (Bloqueados dentro de cercas de código)

O verificador bloqueia padrões obsoletos da CLI. Use alternativas modernas.

### Substituições obrigatórias
| Obsoleto | Use no lugar |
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
| 0 | Nenhuma violação detectada |
| 1 | Um ou mais padrões obsoletos encontrados |

### Execução local
Na raiz do repositório (recomendado):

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
Isso bloqueia commits que introduzam padrões obsoletos.

### Integração com CI
Um workflow do GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) executa o verificador em cada push e pull request para as branches `main` e `Reactor` . Os jobs com falha devem ser corrigidos antes do merge.

### Adicionar novos padrões obsoletos
1. Abra `lint_markdown_cli.py`.
2. Acrescente uma tupla `(regex, suggestion)` à `DEPRECATED` lista. Use uma string raw e inclua `\b` limites de palavra quando apropriado.
3. Execute o verificador localmente para confirmar a detecção.
4. Faça commit e push; a CI aplicará a nova regra.

Exemplo de adição:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Permitir menções explicativas
Como apenas blocos de código cercados são verificados, você pode descrever comandos obsoletos com segurança no texto narrativo. Se *precisar* mostrá-los dentro de uma cerca para comparação, adicione um bloco cercado **sem** crases triplas ((por exemplo, com indentação ou citação)) ou reescreva-os em forma de pseudocódigo.

### Ignorar arquivos específicos (Avançado)
caminhos contendo (caminhos que contenham `translations`).

### Solução de problemas
| Problema | Causa | Resolução |
|-------|-------|-----------|
| O verificador sinaliza uma linha que você atualizou | Regex abrangente demais | Restrinja o padrão com um limite de palavra adicional (`\b`) ou âncoras |
| A CI falha, mas a execução local passa | Versão diferente do Python ou alterações não confirmadas | Execute localmente novamente, verifique se a árvore de trabalho está limpa e confira a versão do Python do workflow (3.11) |
| Precisa ignorar temporariamente | Correção emergencial | Aplique a correção logo depois; considere usar uma branch temporária e enviar um PR de acompanhamento (evite adicionar opções para ignorar verificações) |

### Justificativa
Manter a documentação alinhada à *atual* interface estável da CLI evita atritos no workshop, reduz a confusão dos alunos e centraliza a medição de desempenho por meio de scripts Python mantidos, em vez de subcomandos da CLI que divergem com o tempo.

---
Mantido como parte do conjunto de ferramentas de qualidade do workshop. Para melhorias (por exemplo, sugestões de correção automática ou geração de relatórios HTML), abra uma issue ou envie um PR.

## 2. Script de validação de exemplos

`validate_samples.py` valida todos os arquivos de exemplo Python quanto à sintaxe, às importações e à conformidade com as boas práticas.

### Uso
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

### O que ele verifica
- ✅ Sintaxe Python válida
- ✅ Importações obrigatórias presentes
- ✅ Implementação do tratamento de erros (modo verboso)
- ✅ Uso de dicas de tipo (modo verboso)
- ✅ Docstrings de funções (modo verboso)
- ✅ Links de referência do SDK (modo verboso)

### Variáveis de ambiente
- `SKIP_IMPORT_CHECK=1` - Ignorar validação de importações
- `SKIP_SYNTAX_CHECK=1` - Ignorar validação de sintaxe

### Códigos de saída
- `0` - Todos os exemplos passaram na validação
- `1` - Um ou mais exemplos falharam

## 3. Executor de testes dos exemplos

`test_samples.py` executa testes smoke em todos os exemplos para verificar se são executados sem erros.

### Uso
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

### O que ele testa
- ✅ O exemplo pode ser executado sem erros em tempo de execução
- ✅ A saída obrigatória é gerada
- ✅ Tratamento adequado de erros em caso de falha
- ✅ Desempenho (tempo de execução)

### Variáveis de ambiente
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modelo a ser usado nos testes
- `TEST_TIMEOUT=30` - Tempo limite por exemplo, em segundos

### Falhas esperadas
Alguns testes podem falhar se dependências opcionais não estiverem instaladas (por exemplo, `ragas`, `sentence-transformers`). Instale com:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Códigos de saída
- `0` - Todos os testes passaram
- `1` - Um ou mais testes falharam

## 4. Exportador Markdown de benchmarks

Script: `export_benchmark_markdown.py`

Gera uma tabela de desempenho reproduzível para um conjunto de modelos.

### Uso
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Saídas
| Arquivo | Descrição |
|------|-------------|
| `benchmark_report.md` | Tabela Markdown (média, p95, tokens/seg., primeiro token opcional) |
| `benchmark_report.json` | Array de métricas brutas para comparação de diferenças e histórico |

### Opções
| Sinalizador | Descrição | Padrão |
|------|-------------|---------|
| `--models` | Aliases de modelos separados por vírgula | (obrigatório) |
| `--prompt` | Prompt usado em cada rodada | (obrigatório) |
| `--rounds` | Rodadas por modelo | 3 |
| `--output` | Arquivo de saída Markdown | `benchmark_report.md` |
| `--json` | Arquivo de saída JSON | `benchmark_report.json` |
| `--fail-on-empty` | Saída diferente de zero se todos os benchmarks falharem | desativado |

Variável de ambiente `BENCH_STREAM=1` adiciona a medição da latência do primeiro token.

### Observações
- Reutiliza `workshop_utils` para inicialização consistente do modelo e armazenamento em cache.
- Se executado a partir de um diretório de trabalho diferente, o script tenta caminhos alternativos para localizar `workshop_utils`.
- Para comparação de GPU: execute uma vez, habilite a aceleração pela configuração da CLI, execute novamente e compare os arquivos JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->