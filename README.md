# ZANE

**Zane** é um assistente pessoal em desenvolvimento, com interface visual própria, conversa por IA, memória local e futuras integrações de voz, automação residencial e tarefas autorizadas no Windows.

> **Status atual:** protótipo de software 0.1.0 implementado. As integrações de voz, Echo Dot, Home Assistant e agente Windows ainda não estão ligadas.

## O que já funciona no código

- Backend local em FastAPI.
- Interface web responsiva com rosto robótico animado e estados de conversa.
- Conversa por texto com NVIDIA NIM / modelos Nemotron via API compatível com OpenAI Chat Completions.
- Histórico persistente local em SQLite.
- Autenticação HTTP Basic para o painel e rotas privadas.
- Indicadores de configuração dos componentes.
- Testes automatizados do armazenamento e pipeline GitHub Actions.

A chave NVIDIA fica no servidor, em arquivo .env não versionado. O modelo padrão configurado é um identificador inicial; confirme no catálogo NVIDIA qual modelo está habilitado para sua conta e atualize NVIDIA_MODEL se necessário.

## Estrutura

| Caminho | Responsabilidade |
|---|---|
| backend/app/main.py | API, autenticação e rotas |
| backend/app/llm.py | Adaptador NVIDIA NIM |
| backend/app/storage.py | Persistência SQLite |
| web/ | Painel web e rosto animado |
| tests/ | Testes automatizados |
| docs/ | Arquitetura, execução e roadmap |
| .env.example | Modelo de configuração |

## Executar localmente

Consulte [Guia de execução local](docs/EXECUCAO-LOCAL.md).

Resumo no Windows:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edite .env: chave NVIDIA e credenciais próprias
uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

Acesse http://127.0.0.1:8000. O navegador solicitará as credenciais configuradas no .env.

## Documentação

- [Arquitetura e planejamento original](docs/ARQUITETURA-E-PLANEJAMENTO.md)
- [Execução local](docs/EXECUCAO-LOCAL.md)
- [Status de implementação](docs/STATUS-IMPLEMENTACAO.md)
- [Roadmap técnico](docs/ROADMAP-TECNICO.md)

## O que ainda não funciona

- Microfone, wake word, STT e TTS.
- Sincronização labial com áudio real.
- Integração com Echo Dot.
- Home Assistant e dispositivos residenciais.
- Agente Windows e execução de tarefas no PC.
- Multiusuário e sessões separadas.
- Acesso remoto seguro com HTTPS.

O modelo ainda não possui ferramentas conectadas e não consegue executar ações no PC ou na residência. A interface deixa isso explícito.

## Segurança

- Nunca versionar .env ou compartilhar chaves.
- Não expor o protótipo diretamente à internet.
- HTTP Basic sobre HTTP não cifra credenciais: use somente em rede doméstica confiável.
- Para acesso fora da rede local, implementar HTTPS e autenticação mais robusta.
- O futuro agente Windows deverá usar operações allowlist, permissões mínimas, confirmações e auditoria; não será permitido shell arbitrário solicitado pelo modelo.

## Princípios

1. Separação entre modelo, orquestração, interface, memória e integrações.
2. Terminais substituíveis: Echo e tablet não são o núcleo.
3. Dados persistentes locais e sob controle do usuário.
4. Nenhuma ação sensível sem validação e autorização.
5. Componentes locais devem informar claramente falhas de internet ou API.
