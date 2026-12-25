# Projeto ZANE
## Documento de arquitetura, requisitos e planejamento

**Nome do projeto:** ZANE  
**Nome do assistente:** Zane  
**Categoria:** Assistente pessoal inteligente, automação residencial e controle computacional  
**Versão:** 1.0 — Planejamento inicial  
**Status:** Em planejamento. Nenhuma implementação iniciada.

---

## 1. Visão geral

O Projeto ZANE tem como objetivo desenvolver um assistente pessoal inteligente, com identidade própria, interface visual, comunicação por voz, memória persistente e capacidade de interagir com dispositivos residenciais e com um computador Windows.

O sistema utilizará inicialmente o NVIDIA Nemotron por meio de uma API em nuvem, priorizando a modalidade gratuita quando disponível. A gratuidade, os limites de uso e a disponibilidade do serviço poderão mudar; por isso, a arquitetura deverá permitir substituir o modelo ou o provedor.

A infraestrutura principal ficará hospedada no computador pessoal. Esse computador coordenará os serviços locais, os dispositivos conectados e a interface disponibilizada na rede doméstica.

O Zane será independente da Alexa como plataforma. Um Echo Dot poderá ser utilizado como terminal de áudio se houver uma integração tecnicamente viável. Um tablet Android será o painel visual principal.

**Objetivo final:** possuir um assistente acessível por voz e por interface web, capaz de conversar, compreender solicitações, controlar dispositivos residenciais autorizados e executar tarefas permitidas no computador.

## 2. Objetivos e princípios

### Objetivos funcionais

- Conversar com o Zane por voz.
- Reconhecer fala em português brasileiro.
- Gerar respostas faladas.
- Apresentar um rosto robótico animado.
- Sincronizar a animação da boca com a fala.
- Permitir acesso ao painel por vários dispositivos autorizados.
- Controlar dispositivos residenciais pelo Home Assistant.
- Executar tarefas autorizadas no Windows.
- Manter memória persistente e configurações locais.

### Princípios arquiteturais

1. Separar inteligência, orquestração, voz, interface e execução de tarefas.
2. Manter o servidor central independente dos terminais de áudio e vídeo.
3. Não expor chaves de API no navegador ou no tablet.
4. Manter memória e configurações fora do provedor de IA.
5. Aplicar permissões explícitas às ferramentas disponíveis ao modelo.
6. Exigir confirmação para operações sensíveis ou destrutivas.
7. Prever falhas de internet, API, servidor e dispositivos.
8. Não presumir compatibilidade de hardware sem validação.

## 3. Arquitetura geral

O computador Windows será o servidor central. O Home Assistant OS poderá ser executado em uma máquina virtual. Os demais serviços — orquestrador, interface web, banco de dados e agente Windows — poderão rodar no Windows ou em ambientes isolados, conforme a decisão técnica da implementação.

O Nemotron será o mecanismo de interpretação e planejamento. O orquestrador local validará as solicitações e encaminhará as operações aos serviços apropriados.

### Diagrama conceitual

```mermaid
flowchart TD
    U["Usuário"] --> A["Terminal de áudio"]
    A --> V["Serviço de voz: STT"]
    V --> O["Orquestrador local"]
    O <--> N["Nemotron em nuvem"]
    O <--> M["Memória local"]
    O --> H["Home Assistant"]
    O --> W["Agente Windows"]
    O <--> I["Servidor da interface"]
    I --> T["Tablet Android / navegador"]
    H --> D["Dispositivos residenciais"]
    W --> PC["Windows"]
    V --> S["Síntese de voz: TTS"]
    S --> A
```

O diagrama representa a arquitetura lógica. O fluxo de áudio final dependerá do terminal escolhido e da integração disponível.

## 4. Inteligência artificial — NVIDIA Nemotron

O Nemotron será o modelo de linguagem inicial do Zane.

### Responsabilidades

- Interpretar solicitações em linguagem natural.
- Manter o contexto necessário à conversa.
- Formular respostas.
- Selecionar ferramentas disponíveis quando necessário.
- Interpretar resultados das ferramentas e produzir uma resposta final.

### Fluxo de uma solicitação

1. O usuário fala ou digita uma solicitação.
2. O serviço de voz converte o áudio em texto, se aplicável.
3. O orquestrador envia o contexto necessário ao Nemotron.
4. O modelo responde ou solicita uma ferramenta.
5. O orquestrador valida a ferramenta, os argumentos e as permissões.
6. O serviço correspondente executa a operação.
7. O resultado é devolvido ao modelo.
8. O Zane formula a resposta.
9. A resposta é apresentada em texto e/ou áudio.

### Requisitos e limitações

- Começar com a API NVIDIA/Nemotron, se houver acesso gratuito disponível.
- Manter a integração com o modelo isolada atrás de uma camada de provedor.
- Guardar a chave de API exclusivamente no servidor.
- Implementar limites, timeouts, tratamento de erros e observabilidade.
- Não depender de gratuidade ou disponibilidade ilimitada.
- Não enviar dados pessoais desnecessários ao provedor.
- Prever um modo degradado quando a API estiver indisponível.

O processamento do modelo será em nuvem inicialmente. Portanto, não é necessário dimensionar o computador para executar localmente o Nemotron. STT, TTS, memória e automações poderão funcionar localmente, conforme os recursos disponíveis.

## 5. Infraestrutura central — Windows

O computador existente será utilizado inicialmente como servidor.

### Organização proposta

- **Windows:** sistema operacional principal.
- **Hipervisor:** VirtualBox ou alternativa compatível.
- **Home Assistant OS:** máquina virtual dedicada à automação residencial.
- **Orquestrador:** serviço próprio que conecta IA e ferramentas.
- **Servidor web:** entrega da interface visual.
- **Banco de dados:** memória e configurações.
- **Agente Windows:** execução de tarefas autorizadas no computador.

O Home Assistant OS deve ser tratado como um sistema dedicado à automação, não como um ambiente genérico para executar programas Windows. O agente Windows deverá funcionar no próprio Windows, separado da VM.

### Requisitos operacionais

- Computador ligado durante o período em que o Zane deverá estar disponível.
- Rede local estável.
- Endereço reservado ou estável para o servidor.
- Backup das configurações e da memória.
- Recursos suficientes para Windows, VM e serviços adicionais.

O dimensionamento depende de CPU, RAM, armazenamento e uso simultâneo. Os requisitos mínimos do Home Assistant não representam o total necessário para todo o projeto.

## 6. Comunicação por voz

O sistema de voz será dividido em componentes independentes.

### 6.1. Palavra de ativação

O objetivo é permitir chamar o assistente pelo nome **“Zane”**.

A detecção poderá ocorrer no próprio terminal ou em um serviço local. A viabilidade depende do hardware e da integração selecionada. Não se deve presumir que qualquer Echo modificado continuará oferecendo o mecanismo original de wake word.

### 6.2. Reconhecimento de fala — STT

STT (Speech-to-Text) converte áudio em texto.

Candidato inicial: Whisper ou outro mecanismo compatível com o Home Assistant.

A escolha deverá considerar idioma, latência, qualidade, consumo de recursos e privacidade.

### 6.3. Síntese de voz — TTS

TTS (Text-to-Speech) converte texto em áudio.

Candidato inicial: Piper, com voz em português brasileiro disponível e adequada. A voz poderá ser substituída posteriormente sem alterar o modelo de linguagem.

### 6.4. Entrada e saída de áudio

O sistema deverá identificar separadamente:
- Qual terminal capturou a solicitação.
- Qual terminal deverá reproduzir a resposta.
- Qual painel visual deverá acompanhar a conversa.

A arquitetura deverá permitir adicionar outro microfone ou alto-falante se o Echo não for viável.

## 7. Terminal de áudio — Amazon Echo Dot

O Echo Dot é uma possibilidade de terminal de áudio, não um requisito estrutural do Zane.

O projeto comunitário **echo-dot-assist** pretende transformar modelos Echo compatíveis em satélites de voz conectados ao Home Assistant. A compatibilidade é restrita a modelos e versões específicas e pode mudar com novas versões do projeto.

### Modelos a avaliar

- **Echo Dot de 2ª geração:** aparece entre os modelos documentados pelo projeto.
- **Echo Dot de 3ª geração:** também aparece entre os modelos documentados, sujeito às condições específicas de hardware e firmware.
- **Echo Dot de 5ª geração:** não deve ser considerado compatível sem validação explícita e procedimento comprovado para essa geração.

A presença de um modelo na lista não garante que qualquer unidade, revisão ou firmware seja compatível.

### Riscos

A integração pode exigir procedimentos experimentais, intervenção no dispositivo, alteração de firmware e apagamento de dados. Há risco de inutilizar o aparelho e de perder funções originais. Não realizar modificações antes de verificar a documentação atual, a revisão exata do hardware e os riscos.

### Decisão provisória

Investigar primeiro Echo Dot de 2ª ou 3ª geração, sem compra até validar a compatibilidade da unidade específica. Manter um terminal de áudio alternativo como plano de contingência.

Referências:
- [Projeto echo-dot-assist](https://github.com/Gamer92000/echo-dot-assist)
- [Guia de instalação](https://github.com/Gamer92000/echo-dot-assist/wiki/Getting-started)

## 8. Interface visual — rosto do Zane

A interface será uma aplicação web desenvolvida para o projeto e hospedada no servidor central.

### Acesso

Exemplos ilustrativos:

- `http://zane.local`
- `http://192.168.1.100:3000`

O endereço real será definido na configuração de rede. Um nome local como `zane.local` dependerá de DNS local ou mecanismo de descoberta compatível; o endereço IP reservado será a alternativa.

### Estados visuais

**Ocioso**
- Rosto em estado neutro.
- Movimentos discretos.
- Indicador de disponibilidade.

**Escutando**
- Indicador de captação de áudio.
- Animação de atenção.
- Indicação clara de microfone ativo.

**Processando**
- Animação de processamento.
- Indicador de comunicação com o modelo.

**Falando**
- Boca animada.
- Sincronização com o áudio reproduzido.
- Indicadores de reprodução.

**Erro ou desconexão**
- Estado visual de falha.
- Identificação do serviço indisponível.
- Recuperação após reconexão.

### Sincronização labial

A primeira versão poderá usar a intensidade do áudio para controlar a abertura da boca. Uma versão posterior poderá usar timestamps, fonemas ou dados de alinhamento de fala para sincronização mais precisa.

A interface deverá receber eventos do servidor, por exemplo: `idle`, `listening`, `thinking`, `speaking` e `error`.

## 9. Tablet Android e acesso multi-dispositivo

O tablet Android será o painel visual principal. Ele não precisará executar o Nemotron nem hospedar os serviços centrais.

### Requisitos desejados

- Android com navegador moderno.
- Wi-Fi.
- Tela adequada para leitura contínua.
- Desempenho suficiente para animações web.
- Alimentação elétrica adequada ao uso prolongado.
- Possibilidade de manter o navegador em modo de tela dedicada.

### Funcionamento

1. O servidor hospeda a aplicação web.
2. O tablet conecta-se à rede doméstica.
3. O navegador acessa o endereço local.
4. O servidor envia atualizações da conversa e do estado do sistema.
5. A interface apresenta o rosto e o painel.

Celulares e computadores autorizados poderão abrir o mesmo endereço. Cada navegador terá sua própria sessão visual, mas os dados serão recebidos do mesmo servidor.

WebSocket é uma opção para comunicação bidirecional e atualizações em tempo real. O sistema deverá autenticar os clientes e controlar quais dispositivos podem executar ações, não apenas visualizar o painel.

O tablet não precisa estar fisicamente conectado ao PC. A comunicação poderá ocorrer pela rede local. Uma conexão cabeada só será considerada se o tablet e os adaptadores suportarem essa configuração de maneira confiável.

## 10. Automação residencial — Home Assistant

O Home Assistant será o responsável por integrar dispositivos e executar ações residenciais.

### Funções previstas

- Ligar e desligar iluminação.
- Controlar tomadas inteligentes.
- Consultar o estado dos dispositivos.
- Executar cenas e automações.
- Consultar sensores compatíveis.
- Executar sequências autorizadas.

### Exemplo

Solicitação: “Zane, desligue as luzes da sala.”

1. A fala é reconhecida.
2. O Nemotron interpreta a intenção.
3. O orquestrador identifica a ferramenta de automação.
4. O orquestrador valida o alvo e a permissão.
5. O Home Assistant executa o serviço.
6. O resultado é verificado.
7. O Zane confirma a operação.

O modelo não deverá controlar diretamente os dispositivos. O Home Assistant será a camada de execução, estado e permissões.

## 11. Controle do Windows — agente local

Será desenvolvido um agente local para executar tarefas autorizadas no computador.

O agente será separado do modelo e do orquestrador. Ele receberá apenas operações expostas por uma API local autenticada e com permissões definidas.

### Funções candidatas

- Abrir programas instalados.
- Consultar informações do sistema.
- Pesquisar arquivos em diretórios permitidos.
- Criar documentos em pastas autorizadas.
- Editar arquivos mediante regras e confirmação.
- Organizar diretórios permitidos.
- Executar rotinas previamente configuradas.
- Auxiliar em tarefas de desenvolvimento.

### Exemplo

Solicitação: “Zane, abra o Visual Studio Code.”

1. O Nemotron identifica a intenção.
2. O orquestrador seleciona a ferramenta autorizada.
3. O agente valida o comando e a política.
4. O programa é aberto.
5. O agente retorna o resultado.
6. O Zane informa a conclusão ou a falha.

### Segurança obrigatória

- Lista explícita de ferramentas permitidas.
- Diretórios autorizados por operação.
- Separação entre leitura e escrita.
- Registro de operações.
- Confirmação antes de exclusão, instalação, sobrescrita ou alteração importante.
- Bloqueio de execução arbitrária de comandos fornecidos pelo modelo.
- Autenticação entre orquestrador e agente.
- Possibilidade de desativar o agente independentemente do restante do sistema.

## 12. Memória persistente

A memória será armazenada localmente, separada do provedor de IA.

### Categorias

**Configuração**
- Nome e identidade do assistente.
- Preferências de comunicação.
- Dispositivos e serviços configurados.

**Contexto**
- Informações fornecidas e autorizadas pelo usuário.
- Projetos em andamento.
- Preferências úteis para interações futuras.

**Histórico**
- Conversas, se o usuário habilitar.
- Tarefas executadas.
- Resultados e erros.

**Memória operacional**
- Estado dos serviços.
- Últimas operações.
- Dados temporários necessários à continuidade de tarefas.

### Requisitos

- Banco de dados local, inicialmente SQLite.
- Persistência após reinicialização.
- Consulta, correção e exclusão de informações.
- Controle sobre o que será armazenado.
- Backup e restauração.
- Proteção dos dados pessoais.

A memória deverá continuar disponível se o modelo ou o provedor forem substituídos.

## 13. Orquestrador central

O orquestrador será um serviço próprio do Zane e a principal camada de integração.

### Responsabilidades

- Receber mensagens da interface e dos serviços de voz.
- Gerenciar sessões e contexto.
- Comunicar-se com o provedor de IA.
- Expor ferramentas com schemas definidos.
- Validar argumentos e permissões.
- Encaminhar operações ao Home Assistant.
- Encaminhar tarefas ao agente Windows.
- Consultar e atualizar a memória.
- Enviar eventos para as interfaces.
- Registrar erros, latência e resultados.

O modelo não receberá acesso direto ao banco de dados, ao sistema operacional ou à rede doméstica. Ele poderá solicitar ferramentas; o orquestrador decidirá se a solicitação é válida e autorizada.

## 14. Tecnologias candidatas

| Área | Tecnologia candidata |
|---|---|
| Modelo de linguagem | NVIDIA Nemotron |
| API de IA | NVIDIA API |
| Automação residencial | Home Assistant |
| Sistema principal | Windows |
| Máquina virtual | VirtualBox ou equivalente |
| Sistema da VM | Home Assistant OS |
| Reconhecimento de voz | Whisper |
| Síntese de voz | Piper |
| Interface | HTML, CSS, JavaScript ou framework web |
| Comunicação em tempo real | WebSocket |
| Banco de dados | SQLite inicialmente |
| Agente computacional | Serviço próprio para Windows |

Essas são opções iniciais, não decisões irreversíveis. A seleção definitiva dependerá dos testes de compatibilidade, desempenho, manutenção e custo.

## 15. Segurança e privacidade

A segurança é requisito central porque o Zane terá acesso a informações pessoais, dispositivos residenciais e funções do computador.

### Regras obrigatórias

- Chaves de API somente no servidor.
- Autenticação no painel.
- Controle de acesso por dispositivo e usuário.
- Comunicação protegida quando houver tráfego fora de uma rede confiável.
- Permissões individuais para cada ferramenta.
- Confirmação para operações sensíveis.
- Registro de ações executadas.
- Backups protegidos.
- Opção para desativar a captação de áudio.
- Nenhum acesso remoto externo habilitado por padrão.
- Não expor diretamente Home Assistant ou agente Windows à internet.
- Minimizar dados enviados ao provedor de IA.

## 16. Disponibilidade e comportamento em falhas

| Situação | Comportamento esperado |
|---|---|
| Internet indisponível | Serviços locais continuam quando possível; Nemotron em nuvem fica indisponível |
| API do Nemotron indisponível | Conversa inteligente em nuvem fica suspensa; funções locais independentes podem continuar |
| PC desligado | Servidor e serviços hospedados nele ficam indisponíveis |
| Home Assistant indisponível | Automação residencial fica indisponível |
| Tablet desconectado | O assistente pode continuar funcionando sem painel |
| Echo indisponível | Outro terminal de voz poderá ser utilizado |
| Banco de dados indisponível | Memória persistente fica indisponível; o sistema deve informar a falha |

Não se promete funcionamento integral sem internet. O objetivo é preservar as funções locais que não dependem do modelo remoto.

## 17. Aquisições previstas

As compras deverão ocorrer após o levantamento do hardware existente e a validação de compatibilidade.

| Item | Prioridade | Observação |
|---|---|---|
| Echo Dot 2ª geração | Condicional | Investigar compatibilidade da unidade e firmware |
| Echo Dot 3ª geração | Condicional | Investigar compatibilidade da unidade e firmware |
| Tablet Android | Alta | Painel visual principal |
| Fonte e suporte para tablet | Alta | Uso prolongado e instalação física |
| Dispositivos inteligentes | Gradual | Comprar conforme as automações definidas |
| Microfone/alto-falante alternativo | Condicional | Plano alternativo se o Echo não for viável |

O computador existente será utilizado inicialmente. Não está prevista a compra de GPU para executar o Nemotron localmente.

## 18. Etapas de desenvolvimento

### Fase 1 — Planejamento e levantamento
- Levantar CPU, RAM, armazenamento e versão do Windows.
- Definir orçamento.
- Avaliar compatibilidade dos dispositivos.
- Definir arquitetura e tecnologias.
- Documentar riscos e custos.

### Fase 2 — Infraestrutura
- Preparar o computador.
- Configurar a máquina virtual.
- Instalar Home Assistant OS.
- Organizar a rede local.
- Definir endereços, backup e acesso.

### Fase 3 — Inteligência central
- Integrar o Nemotron.
- Criar o orquestrador.
- Implementar contexto.
- Definir ferramentas e schemas.
- Implementar tratamento de falhas.

### Fase 4 — Voz
- Configurar STT.
- Configurar TTS.
- Definir wake word.
- Integrar terminal de áudio.
- Testar latência e qualidade.

### Fase 5 — Interface visual
- Desenvolver o rosto.
- Criar estados de animação.
- Implementar sincronização labial.
- Criar painel de status.
- Disponibilizar a aplicação na rede local.

### Fase 6 — Automação residencial
- Integrar dispositivos.
- Configurar permissões.
- Implementar comandos.
- Testar estados e confirmações.

### Fase 7 — Controle Windows
- Desenvolver o agente local.
- Criar ferramentas limitadas.
- Implementar confirmações.
- Testar tarefas de baixo risco.
- Criar histórico de operações.

### Fase 8 — Memória
- Criar banco de dados.
- Implementar armazenamento persistente.
- Implementar consulta e edição.
- Criar backup e restauração.

### Fase 9 — Integração e testes
- Integrar voz, tela e inteligência.
- Sincronizar múltiplos dispositivos.
- Testar automações.
- Testar tarefas Windows.
- Testar falhas de rede e API.
- Revisar segurança e estabilidade.

## 19. Critérios de conclusão

O projeto será considerado funcional quando:

1. O usuário conseguir conversar com o Zane por voz.
2. O Nemotron interpretar solicitações.
3. O sistema responder com áudio.
4. A interface acompanhar os estados da conversa.
5. A boca acompanhar a reprodução da fala.
6. O painel funcionar no tablet Android.
7. Outros dispositivos autorizados acessarem o painel.
8. O Zane controlar dispositivos residenciais pelo Home Assistant.
9. O Zane executar tarefas autorizadas no Windows.
10. A memória persistir após reinicializações.
11. O sistema registrar operações e apresentar falhas claramente.
12. A substituição de um terminal não exigir reconstrução do núcleo.

## 20. Decisões pendentes

- Processador, RAM e armazenamento do computador.
- Versão do Windows e capacidade de virtualização.
- Modelo e firmware definitivos do Echo.
- Especificações e tamanho do tablet.
- Orçamento total.
- Primeiros dispositivos residenciais.
- Linguagem e framework do orquestrador.
- Mecanismo definitivo de memória.
- Voz e identidade sonora do Zane.
- Estratégia de acesso e autenticação na rede local.

## 21. Resultado esperado

Ao final do desenvolvimento, o Zane será um assistente pessoal com inteligência em nuvem e infraestrutura local.

O usuário poderá conversar por voz, acompanhar as respostas em uma interface visual, controlar dispositivos residenciais e solicitar tarefas no computador.

- O **Nemotron** interpretará as solicitações.
- O **orquestrador** validará e encaminhará as operações.
- O **Home Assistant** controlará a residência.
- O **agente Windows** executará tarefas autorizadas.
- O **servidor web** disponibilizará o rosto e o painel.
- O **tablet Android** será o painel visual principal.
- O **Echo Dot**, se compatível, será um terminal de áudio.
- A **memória local** manterá configurações e informações autorizadas.

# ZANE

**Um assistente pessoal, uma interface própria e uma infraestrutura independente de um único dispositivo.**

**Status atual: planejamento e documentação.**
