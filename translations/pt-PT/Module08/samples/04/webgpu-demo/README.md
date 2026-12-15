# Demonstração de WebGPU + ONNX Runtime

Esta demonstração mostra como executar modelos de IA diretamente no browser, utilizando WebGPU para aceleração por hardware e ONNX Runtime Web.

## O que esta demonstração mostra

- **IA no browser**: Executar modelos inteiramente no browser
- **Aceleração WebGPU**: Inferência acelerada por hardware, quando disponível
- **Privacidade em primeiro lugar**: Nenhum dado sai do seu dispositivo
- **Sem instalação**: Funciona em qualquer browser compatível
- **Alternativa automática**: Utiliza a CPU como alternativa se o WebGPU não estiver disponível

## Requisitos

**Compatibilidade com browsers:**
- Chrome/Edge 113+ com WebGPU ativado
- Verificar o estado do WebGPU: `chrome://gpu`
- Ativar o WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Executar a demonstração

### Opção 1: Servidor local (Recomendado)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opção 2: Live Server do VS Code

1. Instale a extensão «Live Server» no VS Code
2. Clique com o botão direito `index.html` → «Abrir com o Live Server»
3. A demonstração abre automaticamente no browser

## O que verá

1. **Deteção do WebGPU**: Verifica a compatibilidade do browser
2. **Carregamento do modelo**: Transfere e inicializa o classificador MNIST
3. **Execução da inferência**: Executa uma previsão com dados de exemplo
4. **Métricas de desempenho**: Apresenta o tempo de carregamento e a velocidade de inferência
5. **Apresentação dos resultados**: Confiança da previsão e resultados em bruto

## Desempenho esperado

| Fornecedor de execução | Carregamento do modelo | Inferência | Notas |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Acelerado por hardware |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Alternativa por software |

## Resolução de problemas

**WebGPU não disponível:**
- Atualize para o Chrome/Edge 113+
- Ative o WebGPU no `chrome://flags`
- Verifique se os controladores da GPU estão atualizados
- A demonstração utilizará automaticamente a CPU como alternativa

**Erros de carregamento:**
- Certifique-se de que está a servir através de HTTP (e não de file://)
- Verifique a ligação à rede para transferir o modelo
- Verifique se o CORS não está a bloquear o modelo ONNX

**Problemas de desempenho:**
- O WebGPU proporciona um aumento significativo da velocidade em relação à CPU
- A primeira execução poderá ser mais lenta devido à transferência do modelo
- As execuções seguintes utilizam a cache do browser

## Integração com o Foundry Local

Esta demonstração de WebGPU complementa o Foundry Local, mostrando:

- **Inferência do lado do cliente** para máxima privacidade
- **Capacidades offline** quando não há acesso à Internet  
- **Implementação na periferia da rede** para ambientes com recursos limitados
- **Arquiteturas híbridas** que combinam inferência local e no servidor

Para aplicações de produção, considere:
- Utilizar o Foundry Local para inferência do lado do servidor
- Utilizar o WebGPU para pré-processamento do lado do cliente/pós-processamento
- Implementar encaminhamento inteligente entre inferência local/e remota

## Detalhes técnicos

**Modelo utilizado:**
- Classificador de dígitos MNIST (Formato ONNX)
- Entrada: imagens em escala de cinzentos de 28x28
- Saída: distribuição de probabilidades em 10 classes
- Tamanho: ~500 KB (transferência rápida)

**ONNX Runtime Web:**
- Fornecedor de execução WebGPU para aceleração por GPU
- Fornecedor de execução WASM como alternativa por CPU
- Otimização automática e otimização do grafo

**APIs do browser:**
- WebGPU para acesso ao hardware
- Web Workers para processamento em segundo plano (melhoria futura)
- WebAssembly para computação eficiente

## Próximos passos

- Experimente com modelos ONNX personalizados
- Implemente o carregamento e a classificação de imagens reais
- Adicione inferência em fluxo para modelos maiores
- Integre com a câmara/e o microfone

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->