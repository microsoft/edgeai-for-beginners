# Exemplo de chat do Windows 11 - Foundry Local

Este exemplo Electron fornece uma pequena interface de chat para computador para um modelo executado
no seu computador. O Electron combina uma interface Web com uma aplicação para computador.
Comece aqui para explorar o carregamento de modelos, os pedidos de chat e uma ponte restrita
entre a interface e o processo principal da aplicação.

O exemplo utiliza o SDK JavaScript do Foundry Local **2.5.0**. Inicia o serviço HTTP local opcional do SDK
e envia pedidos compatíveis com OpenAI utilizando o **modelo resolvido
ID**, e não o alias do catálogo. Não utiliza um modelo na nuvem nem requer uma chave de acesso à nuvem.

## Pré-requisitos

Utilize o Windows 11 em hardware x64 ou ARM64, com pelo menos 8 GB de RAM e 10 GB de espaço livre
em disco. Os modelos maiores precisam de mais memória. É necessário acesso à Internet para instalar
dependências e transferir um modelo; as respostas são geradas localmente.

Instale o [Node.js 26 LTS](https://nodejs.org/en/download) com o npm **11.21.3 ou posterior**,
e o Git. Para as verificações abaixo, foram utilizados o Node.js 26.15.0 e o npm 11.21.3. O pacote
é compatível com o Node.js 22.12 ou posterior, mas utilize uma versão LTS suportada em vez de uma versão
cujo suporte tenha terminado. O Electron é uma dependência do projeto, pelo que não precisa de uma instalação
global do Electron.

Para verificações opcionais do catálogo através da linha de comandos, instale o Foundry Local **2.5.0**
seguindo as instruções em [Foundry Local](https://foundrylocal.ai).
A aplicação utiliza o seu próprio gestor do SDK; iniciar um servidor separado da CLI não
configura o ponto final da aplicação.

## Configurar e executar

Abra o PowerShell no repositório clonado e, em seguida, aceda ao diretório do exemplo.
Execute os comandos seguintes neste diretório para que utilizem o manifesto do exemplo.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` instala as versões exatas das dependências em `package-lock.json`. O
manifesto também regista a aprovação revista do script de instalação nativa do Foundry Local
para as versões recentes do npm. Este exemplo cria instaladores NSIS e executáveis
portáteis, pelo que não precisa dos pacotes de instalação Squirrel do electron-builder.
A configuração do exemplo `.npmrc` define `legacy-peer-deps=true`, o que impede o npm de instalar
automaticamente esses pacotes peer não utilizados. Execute os comandos npm neste diretório
para que o npm utilize essa configuração.

Na primeira inicialização, são transferidos e carregados `qwen3-0.6b` antes de a janela ser aberta.
Isto pode demorar vários minutos. A disponibilidade no catálogo depende do seu hardware
e pode mudar; a presença de um modelo local na lista não garante qualquer política de ciclo de vida
ou de descontinuação na nuvem.

Selecione **Modelo local** e **Carregar modelo** para mudar de modelo. Introduza uma pergunta e
selecione **Enviar mensagem**. As respostas são apresentadas quando a geração termina (esta interface
não transmite os tokens em fluxo contínuo). **Nova conversa** limpa o contexto de chat atual.
A mudança de modelo também inicia uma conversa nova.

### Versões das dependências

O ficheiro de bloqueio regista as versões testadas abaixo (verificadas a 13 de dezembro de 2026).
O Electron e o OpenAI utilizam intervalos com acento circunflexo no manifesto, permitindo atualizações dentro
da mesma versão principal quando atualiza deliberadamente o ficheiro de bloqueio. `npm ci`
continua a utilizar as versões testadas.

| Pacote | Versão testada | Versão GA mais recente verificada |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

As versões GA mais recentes, Electron 45.7.0 e OpenAI 7.74.0, ainda não foram
validadas com este exemplo. Não são necessários pacotes de pré-visualização. A aplicação utiliza
o módulo integrado `crypto.randomUUID()` do Node.js, em vez de uma dependência UUID separada.

## Como funciona o exemplo

O renderer é a página Web apresentada no Electron. Não pode aceder diretamente ao Node.js nem ao
modelo. O script preload expõe um pequeno conjunto de métodos de comunicação entre
processos (IPC) para que a página possa pedir o carregamento do modelo e iniciar conversas.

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

O SDK resolve o alias do catálogo, transfere e carrega o modelo selecionado e
inicia o serviço Web incorporado. O processo principal passa `model.id` ao cliente OpenAI.
Os identificadores dos modelos permanecem no processo principal; apenas informações serializáveis sobre o modelo
atravessam a ponte IPC.

O SDK OpenAI continua a suportar `chat.completions.create()`, que corresponde ao ponto final do
Foundry Local `/v1/chat/completions` . A atualização do cliente não obriga a
mudar este exemplo para uma API na nuvem. `electron-store` expõe agora uma exportação predefinida de módulo
ES, acedida como `.default` a partir do processo principal CommonJS.

## Desenvolvimento e empacotamento

Utilize o modo de desenvolvimento para abrir as ferramentas de programador do Electron. Os testes unitários utilizam o executor de testes
integrado no Node.js e não requerem uma framework de testes separada.

```powershell
npm run dev
npm test
npm run test:smoke
```

O teste de fumo abre a aplicação real com um perfil de definições temporário,
carrega o SDK nativo, verifica o catálogo e a ponte preload e termina. Não
transfere um modelo nem gera uma resposta e não altera os chats guardados.
Os testes unitários também enviam um pedido real do SDK OpenAI para um servidor de teste local; essa verificação
não testa a inferência de modelos. Não existe nenhum comando de lint de
JavaScript configurado.

Crie a compilação no Windows para os destinos Windows, utilizando a mesma arquitetura da
máquina onde instalou as dependências (x64 em x64, ARM64 em ARM64). O passo de instalação do SDK
prepara bibliotecas nativas para essa máquina; não reutilize o respetivo diretório
`node_modules` noutra arquitetura. É utilizado o ícone predefinido do Electron;
não são necessários ícones personalizados nem recursos do instalador. O arquivo de aplicação
(ASAR) está desativado neste exemplo para que os caminhos das bibliotecas nativas do SDK apontem para
ficheiros reais no disco.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

O instalador não tem assinatura e este exemplo educativo não dispõe de um serviço de
publicação de atualizações nem de uma dependência de atualização automática. Não se trata de uma
aplicação pronta para produção.

No Windows 11 x64, a instalação limpa, os 10 testes unitários da/API, o teste de fumo do Electron, o ponto final HTTP
nativo, a compilação não empacotada e ambos os tipos de empacotamento NSIS `/v1/models` e portátil foram aprovados. Após a atualização das dependências das ferramentas de compilação descrita
abaixo, a instalação limpa, os testes unitários da
API, o teste de fumo, a compilação não empacotada/e ambos os tipos de empacotamento NSIS e portátil foram aprovados novamente. A compilação não empacotada
continha os mesmos ficheiros que antes da atualização. A transferência do modelo, a inferência
do chat, a instalação do executável gerado e a execução em ARM64 não foram
validadas.
A compilação em ARM64 não foi validada.

### Substituições de dependências das ferramentas de compilação

O electron-builder 26.18.1, a versão estável mais recente, depende de versões do
`tar`, `glob` e do `minimatch` com avisos de segurança conhecidos. Estes pacotes são utilizados apenas
pelas ferramentas de compilação, não pela aplicação em execução. O campo `overrides` de
em `package.json` atualiza o builder para as versões mais recentes que a próxima versão principal do electron-builder
já utiliza:

| Substituição | Efeito |
| --- | --- |
| `@electron/asar` `^4.3.4` | Substitui `glob` 7 por `glob` 14.0.6 ou posterior |
| `@electron/universal` `^3.0.6` | Utiliza ASAR 4; necessário apenas para compilações universais do macOS |
| `minimatch` `^11.0.8` para `app-builder-lib` | Substitui a versão do `minimatch` 10 |
| `tar` `^8.0.2` do builder por `app-builder-lib` | O builder extrai as ferramentas de compilação transferidas utilizando `tar` |

A entrada `node-gyp` mantém `node-gyp` na versão `tar` 7. O node-gyp 12.4.0, que a versão
`@electron/rebuild` 4.2.1 utiliza, não consegue transferir os cabeçalhos do Node.js com `tar` 8.
O node-gyp 13.2.0 adiciona suporte para `tar` 8. Quando essa versão estiver disponível, adicione uma
`node-gyp` `^13.2.0` substituição, remova a entrada `tar` 7 e aumente o intervalo da
`engines.node` versão para corresponder ao node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Este exemplo utiliza bibliotecas nativas pré-compiladas, pelo que o empacotamento não executa o node-gyp.

Execute `npm audit` para verificar avisos de segurança nas dependências. A 13 de dezembro de 2026, a auditoria completa
identificou uma ocorrência **grave** : `tar` 7.5.24, utilizada apenas pelo `node-gyp`
através do `@electron/rebuild`. `npm audit --omit=dev` reportou **zero ocorrências**. Não execute
sem verificar `npm audit fix --force` : pode alterar a cadeia de ferramentas testada.

## Resolução de problemas e armazenamento de dados

Se a inicialização falhar, a aplicação apresenta uma caixa de diálogo de erro. Verifique a mensagem,
o espaço disponível em disco, o acesso à rede para a transferência inicial e o catálogo
de modelos. Pode inspecionar os aliases disponíveis com `foundry model list` se a
CLI opcional estiver instalada. Se o alias predefinido não estiver disponível, atualize o
`model` predefinido em `electron.js` antes da primeira inicialização.

As definições e o histórico de conversas são armazenados pelo `electron-store` no diretório de dados de aplicação por utilizador do Electron. Este armazenamento
não é **encriptado.**. Ao fechar
a aplicação, o modelo atual é descarregado e o gestor do SDK é eliminado.
Não introduza informações sensíveis neste exemplo educativo.

Se já tiver iniciado uma versão anterior, alterar o valor predefinido no código-fonte não
substitui uma seleção de modelo guardada. Com a aplicação fechada, faça uma cópia de segurança e remova
o ficheiro `config.json` da pasta `Foundry Local Chat` ou
`foundry-local-chat-windows11` do diretório `%APPDATA%` para repor as definições
e o histórico. O nome exato da pasta depende da forma como o Electron foi iniciado.

Este exemplo não implementa nem configura a mudança para a nuvem, a exportação de conversas, os efeitos Mica, as atualizações
automáticas nem os testes de ponta a ponta. A política de segurança de conteúdos
bloqueia as ligações de rede do renderer; os pedidos ao modelo
são efetuados apenas pelo processo principal.

## Continue a aprender

Explore o [exemplo 09](../09/README.md) para a orquestração multiagente, ou o
[exemplo 10](../10/README.md) para a integração de ferramentas. Para consultar as APIs do SDK, veja a
[documentação do Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->