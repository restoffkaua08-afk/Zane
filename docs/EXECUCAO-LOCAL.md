# Executar o protótipo ZANE

**Versão:** 0.1.0. Este primeiro corte contém painel web, API, conversa NVIDIA NIM e histórico SQLite.

## Implementado
- API local FastAPI e interface web responsiva.
- Rosto robótico com estados visuais.
- Autenticação HTTP Basic nas rotas privadas.
- Integração de chat NVIDIA NIM compatível com Chat Completions.
- Histórico persistente SQLite.
- Indicadores de estado, testes de armazenamento e GitHub Actions.

Ainda não há microfone, wake word, STT, TTS, sincronização labial por áudio, Home Assistant, Echo Dot ou agente Windows.

## Requisitos
Windows 10/11, Python 3.11+, internet e uma chave NVIDIA API Catalog.

## Instalação (PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite .env. Preencha NVIDIA_API_KEY, confirme que NVIDIA_MODEL está disponível para sua conta e altere ZANE_AUTH_USER e ZANE_AUTH_PASSWORD para credenciais fortes.

## Iniciar
```powershell
uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```
Abra http://127.0.0.1:8000. O navegador solicitará usuário e senha. O health check sem autenticação fica em /health.

## Acesso pelo tablet
Após configurar senha forte, para acessar na rede doméstica execute:
```powershell
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```
Consulte o IPv4 do PC com ipconfig e abra http://IP-DO-PC:8000 no tablet conectado à mesma rede. Permita no Firewall apenas em rede privada. Não configure encaminhamento de porta nem exponha o protótipo à internet.

HTTP Basic sobre HTTP não cifra credenciais. Esta configuração é apenas para rede doméstica confiável. HTTPS e autenticação mais robusta são obrigatórios antes de acesso remoto.

## Testes
```powershell
pytest -q
```

## Dados e endpoints
O banco fica em data/zane.sqlite3. Faça backup com o servidor parado.
| Método | Endpoint | Uso |
|---|---|---|
| GET | /health | Saúde da API |
| GET | /api/status | Estado dos serviços |
| GET | /api/history | Histórico |
| POST | /api/chat | Conversa com o modelo |
| DELETE | /api/history | Apagar histórico |

Rotas privadas exigem autenticação.

## Limites e segurança
O modelo recebe texto e não possui ferramentas conectadas. Não pode afirmar que ligou luzes ou alterou arquivos. O agente Windows não foi implementado; quando existir, deverá expor apenas operações permitidas, sem execução arbitrária de comandos, com confirmação e auditoria. A conversa atual utiliza uma única sessão padrão; multiusuário exige separação de sessões e permissões.
