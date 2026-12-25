# Status de implementação do ZANE

**Versão do protótipo:** 0.1.0  
**Data do primeiro corte:** 25/12/2026

## Implementado no repositório

- API local FastAPI.
- Painel web responsivo.
- Rosto robótico em CSS com estados visuais.
- Autenticação HTTP Basic para painel e endpoints privados.
- Adaptador para NVIDIA NIM Chat Completions.
- Histórico conversacional persistido em SQLite.
- Rotas para saúde, status, histórico, conversa e limpeza do histórico.
- Testes automatizados da persistência.
- Workflow GitHub Actions para executar os testes.
- Arquivo .env.example e instruções para Windows.

## Limitações conhecidas

O protótipo ainda não é um assistente de voz completo. Não há captação de áudio, wake word, STT, TTS ou sincronização da boca com áudio real. O indicador de fala da interface é apenas visual.

Home Assistant, Echo Dot e agente Windows não estão conectados. O modelo não dispõe de ferramentas e não executa ações. O histórico utiliza uma única conversa padrão, não uma arquitetura multiusuário.

## Próximas prioridades

1. Validar a execução local e a chave NVIDIA.
2. Melhorar sessões, tratamento de erros e limites de contexto.
3. Implementar comunicação em tempo real para o painel.
4. Projetar e testar STT/TTS.
5. Criar a camada de ferramentas e permissões.
6. Integrar Home Assistant inicialmente em modo de leitura.
7. Projetar o agente Windows isolado, com operações allowlist e auditoria.

## Segurança atual

A autenticação HTTP Basic protege rotas privadas, mas o tráfego HTTP não cifra as credenciais. O servidor deve permanecer em localhost ou em rede doméstica confiável. Não expor o serviço à internet. Antes de acesso remoto, será necessário HTTPS e autenticação mais robusta.

O arquivo .env contém segredos e não deve ser enviado ao GitHub. O banco SQLite fica na pasta data/, excluída do versionamento.
