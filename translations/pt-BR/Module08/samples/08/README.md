# Exemplo de chat do Windows 11 - Foundry Local

Este exemplo em Electron oferece uma pequena interface de chat para desktop para um modelo em execução
no seu computador. O Electron combina uma interface web com um aplicativo para desktop.
Comece por aqui para explorar o carregamento de modelos, as solicitações de chat e uma ponte restrita
entre a interface e o processo principal do aplicativo.

O exemplo usa o SDK JavaScript do Foundry Local **2.5.0**. Ele inicia o serviço HTTP local opcional do SDK
e envia solicitações compatíveis com o OpenAI usando o **modelo resolvido
ID**, em vez do alias do catálogo. Ele não usa um modelo na nuvem nem exige uma chave de nuvem.

## Pré-requisitos

Use o Windows 11 em hardware x64 ou ARM64, com pelo menos 8 GB de RAM e 10 GB de espaço livre
de armazenamento. Modelos maiores exigem mais memória. É necessário ter acesso à internet para instalar
as dependências e baixar um modelo; as respostas são geradas localmente.

Instale [o Node.js 26 LTS](https://nodejs.org/en/download) com o npm **11.21.3 ou mais recente**,
e o Git. O Node.js 26.15.0 e o npm 11.21.3 foram usados nas verificações abaixo. O pacote
é compatível com o Node.js 22.12 ou mais recente, mas use uma versão LTS com suporte, não uma
versão fora de suporte. O Electron é uma dependência do projeto, então você não precisa de uma instalação
global do Electron.

Para verificações opcionais do catálogo pela linha de comando, instale o Foundry Local **2.5.0**
seguindo as instruções em [Foundry Local](https://foundrylocal.ai).
O aplicativo usa seu próprio gerenciador do SDK; iniciar um servidor da CLI separado não
configura o endpoint do aplicativo.

## Configuração e execução

Abra o PowerShell no repositório clonado e, em seguida, acesse o diretório do exemplo.
Execute os comandos seguintes nesse diretório para que eles usem o manifesto do exemplo.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` instala as versões exatas das dependências em `package-lock.json`. O
manifesto também registra a aprovação revisada do script de instalação nativa do Foundry Local
para versões recentes do npm. Este exemplo cria instaladores NSIS e executáveis portáteis,
portanto não precisa dos pacotes do instalador Squirrel do electron-builder.
O exemplo `.npmrc` configura `legacy-peer-deps=true`, o que impede o npm de instalar
esses pacotes de dependência peer não utilizados automaticamente. Execute os comandos do npm neste diretório
para que o npm use essa configuração.

Na primeira inicialização, o aplicativo baixa e carrega `qwen3-0.6b` antes de abrir a janela.
Isso pode levar vários minutos. A disponibilidade no catálogo depende do seu hardware
e pode mudar; a presença de um modelo local na lista não garante nenhuma política de ciclo de vida
ou descontinuação na nuvem.

Selecione **Modelo local** e **Carregar modelo** para trocar de modelo. Digite uma pergunta e
selecione **Enviar mensagem**. As respostas aparecem quando a geração é concluída (esta interface
não transmite os tokens em tempo real). **Nova conversa** limpa o contexto atual do chat.
Trocar de modelo também inicia uma nova conversa.

### Versões das dependências

O arquivo de bloqueio registra as versões testadas abaixo (verificadas em 13 de dezembro de 2026).
Electron e OpenAI usam intervalos com acento circunflexo no manifesto, permitindo atualizações dentro
da mesma versão principal quando você atualiza o arquivo de bloqueio deliberadamente. `npm ci`
continua usando as versões testadas.

| Pacote | Versão testada | Versão GA mais recente verificada |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [SDK JavaScript do OpenAI](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [SDK do Foundry Local](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

As versões GA mais recentes, Electron 45.7.0 e OpenAI 7.74.0, ainda não foram
validadas com este exemplo. Não são necessários pacotes de prévia. O aplicativo usa
o recurso integrado do Node.js `crypto.randomUUID()` em vez de uma dependência UUID separada.

## Como o exemplo funciona

O renderer é a página web exibida dentro do Electron. Ele não pode acessar o Node.js nem
o modelo diretamente. O script preload expõe um pequeno conjunto de métodos de
comunicação (IPC) para que a página possa solicitar o carregamento de modelos e o chat.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

O SDK resolve o alias do catálogo, baixa e carrega o modelo selecionado e
inicia seu serviço web incorporado. O processo principal passa `model.id` para o cliente OpenAI.
Os identificadores dos modelos permanecem no processo principal; somente informações serializáveis
atravessam a ponte IPC.

O SDK do OpenAI ainda é compatível com `chat.completions.create()`, que corresponde ao endpoint do
Foundry `/v1/chat/completions` Local. Atualizar o cliente não exige
que este exemplo passe a usar uma API de nuvem. `electron-store` agora expõe uma exportação
padrão ES module, acessada como `.default` pelo processo principal CommonJS.

## Desenvolvimento e empacotamento

Use o modo de desenvolvimento para abrir as ferramentas de desenvolvedor do Electron. Os testes unitários usam o executor de testes integrado do Node.js
e não exigem uma estrutura de testes separada.

```powershell
npm run dev
npm test
npm run test:smoke
```

O teste de fumaça abre o aplicativo real com um perfil de configurações temporário,
carrega o SDK nativo, verifica o catálogo e a ponte preload e sai. Ele
não baixa um modelo nem gera uma resposta, e não altera os chats salvos. Os testes unitários também enviam uma solicitação real do SDK do OpenAI a um servidor
de teste local; essa verificação não testa a inferência de modelos. Não há um comando JavaScript
de lint configurado.
Compile no Windows para os destinos do Windows, usando a mesma arquitetura da

máquina em que as dependências foram instaladas
x64 em x64, ARM64 em ARM64 (. A etapa de)instalação do SDK prepara as bibliotecas nativas para essa máquina; não reutilize o diretório
para outra arquitetura. O ícone padrão do Electron é usado;
`node_modules` não são necessários ícones personalizados nem recursos do instalador. O arquivo de aplicativo
ASAR do Electron
(está desativado neste exemplo, para que os caminhos das bibliotecas nativas do SDK apontem para) arquivos reais no disco.
A saída do instalador não tem assinatura e este exemplo educacional não inclui um serviço de publicação de atualizações

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

nem depende de um atualizador automático. Este não é um
aplicativo pronto para produção.
No Windows 11 x64, foram aprovados a instalação limpa, todos os 10 testes

de API unitários, o teste de fumaça do Electron,/o endpoint HTTP nativo, a compilação descompactada e os empacotamentos NSIS
e portátil. Após a atualização das dependências das ferramentas de compilação descrita `/v1/models` abaixo, a instalação limpa, os testes de API unitários, o teste de fumaça, a compilação
descompactada e os empacotamentos NSIS e portátil foram aprovados novamente. A compilação descompactada
continha os mesmos arquivos de antes da atualização. O download do modelo e a inferência de chat,/a instalação do executável gerado e a operação em ARM64 não
foram validados.
Substituições de dependências das ferramentas de compilação
O electron-builder 26.18.1, a versão estável mais recente, depende de versões de
e

### com avisos de segurança conhecidos. Esses pacotes são usados apenas

pelas ferramentas de compilação, não pelo aplicativo em execução. O campo
`tar`, `glob` em `minimatch` atualiza o builder para as versões mais recentes que a próxima versão principal do electron-builder
já usa: `overrides` Substituição
Efeito `package.json` Substitui
7 por

| 14.0.6 ou mais recente | Usa ASAR 4; necessário somente para compilações universais do macOS |
| --- | --- |
| `@electron/asar` `^4.3.4` | para `glob` Substitui o `glob` do builder |
| `@electron/universal` `^3.0.6` | O builder extrai as ferramentas de compilação baixadas usando |
| `minimatch` `^11.0.8` A `app-builder-lib` | entrada mantém `minimatch` 10 |
| `tar` `^8.0.2` em `app-builder-lib` | 7. O node-gyp 12.4.0, que `tar` |

o 4.2.1 usa, não consegue baixar os cabeçalhos do Node.js com `node-gyp` O node-gyp 13.2.0 adiciona suporte ao `node-gyp` 8. Quando essa versão estiver disponível, adicione uma `tar` substituição, remova a entrada
`@electron/rebuild` 7 e aumente o intervalo para corresponder ao node-gyp 13 `tar` 8.
Este exemplo usa bibliotecas nativas pré-compiladas, então o empacotamento não executa o node-gyp. `tar` Execute
`node-gyp` `^13.2.0` para verificar os avisos de segurança das dependências. Em 13 de dezembro de 2026, a auditoria completa `tar` relatou
`engines.node` 1 vulnerabilidade alta: (`^22.22.2 || ^24.15.0 || >=26.0.0`).
7.5.24, usado somente pelo

por meio do `npm audit` relatou
zero vulnerabilidades **Não execute** às cegas: isso pode alterar a cadeia de ferramentas testada. `tar` Solução de problemas e armazenamento de dados `node-gyp`
Se a inicialização falhar, o aplicativo exibirá uma caixa de diálogo de erro. Verifique a mensagem, `@electron/rebuild`. `npm audit --omit=dev` o espaço disponível em disco, o acesso à rede para o download inicial e o catálogo **de modelos. Você pode inspecionar os aliases disponíveis com**. se a
CLI opcional estiver instalada. Se o alias padrão não estiver disponível, atualize o `npm audit fix --force` padrão em

## antes da primeira inicialização.

As configurações e o histórico de conversas são armazenados pelo
em
no diretório de dados do aplicativo por usuário do Electron. Esse armazenamento não é `foundry model list` criptografado
Fechar
`model` o aplicativo descarrega o modelo atual e descarta o gerenciador do SDK. `electron.js` Não insira informações confidenciais neste exemplo educacional.

Se você já iniciou uma versão anterior, alterar o valor padrão no código-fonte não substitui `electron-store` uma seleção de modelo salva. Com o aplicativo fechado, faça backup e remova
seu arquivo **da pasta**. ou
do diretório
para redefinir as configurações

e o histórico. O nome exato da pasta depende de como o Electron foi iniciado.
A alternância para a nuvem, a exportação de conversas, os efeitos Mica, as atualizações automáticas e
os testes de ponta a ponta não estão implementados nem configurados neste exemplo. Sua `config.json` Política de Segurança de Conteúdo bloqueia conexões de rede do renderer; as solicitações ao modelo `Foundry Local Chat` são feitas somente pelo processo principal.
`foundry-local-chat-windows11` Continue aprendendo `%APPDATA%` Explore o
exemplo 09

para orquestração multiagente, ou o
exemplo 10
para integração de ferramentas. Para conhecer as APIs do SDK, consulte a
documentação do Foundry Local JavaScript SDK v2.

## x

x [x](../09/README.md) x
[x](../10/README.md) x
[x](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->