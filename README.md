# ZANE

**Zane** é um projeto de assistente pessoal inteligente com interface visual própria, interação por voz, automação residencial e execução controlada de tarefas em um computador Windows.

> **Status:** planejamento e documentação. A implementação ainda não começou.

## Visão do projeto

A proposta é manter a infraestrutura e os dados principais localmente, utilizando o NVIDIA Nemotron em nuvem como modelo de linguagem inicial. O Home Assistant será responsável pela automação residencial; um serviço próprio fará a orquestração; um agente local, com permissões limitadas, poderá executar tarefas no Windows; e uma aplicação web apresentará o rosto animado do Zane em um tablet Android ou em outros dispositivos da rede.

O Echo Dot poderá funcionar como terminal de áudio caso o modelo e o firmware sejam compatíveis com a solução escolhida. O projeto não dependerá exclusivamente dele.

## Objetivos

- Conversar com o Zane por voz.
- Utilizar o Nemotron como inteligência central inicial.
- Responder por áudio em português.
- Exibir um rosto robótico animado em uma interface web.
- Sincronizar a animação da boca com a fala.
- Acessar o painel por tablet Android, celular ou computador.
- Controlar dispositivos residenciais por meio do Home Assistant.
- Executar tarefas autorizadas no Windows por meio de um agente local.
- Manter memória e configurações persistentes localmente.
- Permitir substituir modelos e terminais sem reconstruir o sistema.

## Documentação

- [Arquitetura e planejamento](docs/ARQUITETURA-E-PLANEJAMENTO.md)

## Princípios de arquitetura

1. **Separação de responsabilidades:** IA, voz, automação, interface e agente Windows serão componentes distintos.
2. **Servidor central:** os serviços locais serão coordenados pelo computador principal.
3. **Terminais substituíveis:** Echo e tablet serão interfaces, não o núcleo do sistema.
4. **Memória local:** dados persistentes não dependerão exclusivamente do provedor de IA.
5. **Segurança por padrão:** ferramentas terão permissões específicas e operações sensíveis exigirão confirmação.
6. **Tolerância a falhas:** indisponibilidade da API não deverá impedir todas as funções locais.

## Tecnologias candidatas

- NVIDIA Nemotron / API NVIDIA
- Home Assistant OS
- VirtualBox ou hipervisor equivalente
- Whisper para reconhecimento de fala
- Piper para síntese de voz
- Aplicação web (HTML, CSS, JavaScript ou framework)
- WebSocket para atualização em tempo real
- SQLite inicialmente
- Agente local para Windows

As escolhas são provisórias e serão validadas durante o planejamento técnico.

## Estado atual

| Área | Estado |
|---|---|
| Conceito e objetivos | Definidos inicialmente |
| Arquitetura geral | Proposta |
| Hardware do servidor | Pendente de levantamento |
| Echo Dot | Modelo e firmware a validar |
| Tablet Android | Compra planejada |
| Integração Nemotron | Pendente |
| Interface visual | Não iniciada |
| Automação residencial | Não iniciada |
| Agente Windows | Não iniciado |
| Memória persistente | Não iniciada |

## Próxima etapa

Levantar as especificações do computador, definir orçamento e validar a compatibilidade do terminal de voz antes de realizar compras ou iniciar modificações em dispositivos.

Consulte [o documento completo de arquitetura e planejamento](docs/ARQUITETURA-E-PLANEJAMENTO.md).
