# Roadmap técnico

## Concluído
- [x] Estrutura FastAPI.
- [x] Interface web responsiva e rosto animado.
- [x] Autenticação HTTP Basic para rotas privadas.
- [x] Adaptador NVIDIA NIM Chat Completions.
- [x] Histórico SQLite.
- [x] Endpoints de saúde, status e histórico.
- [x] Testes de persistência e limpeza.
- [x] GitHub Actions para testes.
- [x] Guia de execução local.

## Próximas entregas sem compras
1. Sessões de conversa, limites de contexto, tratamento de rate limit e exportação de dados.
2. WebSocket, eventos em tempo real e indicadores de latência.
3. Contratos tipados para ferramentas, allowlist, confirmação e auditoria.
4. Integração Home Assistant inicialmente somente leitura.
5. STT, TTS, captura e reprodução de áudio no navegador e lip sync real.
6. Agente Windows separado, com ferramentas específicas e sem shell genérico.

## Dependências externas
- CPU, RAM, armazenamento e versão do Windows do PC.
- Modelo Nemotron efetivamente habilitado na conta e limites vigentes.
- Modelo/firmware do Echo Dot, se escolhido.
- Tablet e resolução.
- Dispositivos inteligentes e protocolos.
- Estratégia de HTTPS e autenticação para acesso remoto.

Cada integração deverá ter testes isolados, documentação, tratamento de falhas e permissões mínimas. Nenhuma ferramenta será exposta ao modelo antes da validação no orquestrador.
