# Demonstração do WebGPU + ONNX Runtime

Esta demonstração mostra como executar modelos de IA diretamente no navegador usando WebGPU para aceleração de hardware e ONNX Runtime Web.

## O que esta demonstração apresenta

- **IA no navegador**: Execute modelos inteiramente no navegador
- **Aceleração por WebGPU**: Inferência acelerada por hardware, quando disponível
- **Privacidade em primeiro lugar**: Nenhum dado sai do seu dispositivo
- **Sem instalação**: Funciona em qualquer navegador compatível
- **Alternativa automática**: Usa a CPU como alternativa se o WebGPU não estiver disponível

## Requisitos

**Compatibilidade com navegadores:**
- Chrome/Edge 113+ com WebGPU habilitado
- Verificar o status do WebGPU: `chrome://gpu`
- Habilitar o WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Como executar a demonstração

### Opção 1: Servidor local (Recomendado)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opção 2: Live Server do VS Code

1. Instale a extensão "Live Server" no VS Code
2. Clique com o botão direito `index.html` → "Abrir com o Live Server"
3. A demonstração abre automaticamente no navegador

## O que você verá

1. **Detecção do WebGPU**: Verifica a compatibilidade do navegador
2. **Carregamento do modelo**: Baixa e inicializa o classificador MNIST
3. **Execução da inferência**: Executa uma previsão com dados de exemplo
4. **Métricas de desempenho**: Exibe o tempo de carregamento e a velocidade de inferência
5. **Exibição dos resultados**: Confiança da previsão e resultados brutos

## Desempenho esperado

| Provedor de execução | Carregamento do modelo | Inferência | Observações |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Acelerado por hardware |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Alternativa por software |

## Solução de problemas

**WebGPU não disponível:**
- Atualize para o Chrome/Edge 113+
- Habilite o WebGPU em `chrome://flags`
- Verifique se os drivers da GPU estão atualizados
- A demonstração usará a CPU automaticamente como alternativa

**Erros de carregamento:**
- Certifique-se de que está servindo por HTTP (não por file://)
- Verifique a conexão de rede para baixar o modelo
- Verifique se o CORS não está bloqueando o modelo ONNX

**Problemas de desempenho:**
- O WebGPU oferece um ganho significativo de velocidade em relação à CPU
- A primeira execução pode ser mais lenta devido ao download do modelo
- As execuções seguintes usam o cache do navegador

## Integração com o Foundry Local

Esta demonstração do WebGPU complementa o Foundry Local, apresentando:

- **Inferência no cliente** para máxima privacidade
- **Recursos offline** quando a internet não estiver disponível  
- **Implantação na borda** para ambientes com recursos limitados
- **Arquiteturas híbridas** combinando inferência local e no servidor

Para aplicações em produção, considere:
- Usar o Foundry Local para inferência no servidor
- Usar o WebGPU para pré-processamento no cliente/pós-processamento
- Implementar roteamento inteligente entre inferência local/e remota

## Detalhes técnicos

**Modelo utilizado:**
- Classificador de dígitos MNIST (formato ONNX)
- Entrada: imagens em tons de cinza de 28x28
- Saída: distribuição de probabilidade de 10 classes
- Tamanho: ~500 KB (download rápido)

**ONNX Runtime Web:**
- Provedor de execução WebGPU para aceleração por GPU
- Provedor de execução WASM como alternativa para CPU
- Otimização automática e otimização do grafo

**APIs do navegador:**
- WebGPU para acesso ao hardware
- Web Workers para processamento em segundo plano (aprimoramento futuro)
- WebAssembly para computação eficiente

## Próximas etapas

- Experimente com modelos ONNX personalizados
- Implemente o envio e a classificação de imagens reais
- Adicione inferência em fluxo para modelos maiores
- Integre com a câmera/entrada de microfone

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->