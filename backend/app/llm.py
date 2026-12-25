import os
import httpx

SYSTEM_PROMPT = """Você é Zane, um assistente pessoal em português brasileiro.
Responda de forma clara, objetiva e técnica. Nesta versão você apenas conversa:
não afirme que executou ações em dispositivos, arquivos ou no computador.
Você não possui ferramentas conectadas. Se uma solicitação depender de uma
integração ainda não implementada, explique isso sem inventar resultados.
"""

class ModelNotConfiguredError(RuntimeError):
    pass

class ModelRequestError(RuntimeError):
    pass

async def generate_reply(history):
    api_key = os.getenv("NVIDIA_API_KEY", "").strip()
    if not api_key:
        raise ModelNotConfiguredError("Configure NVIDIA_API_KEY no arquivo .env.")
    base_url = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1").rstrip("/")
    model = os.getenv("NVIDIA_MODEL", "nvidia/nemotron-3-nano-30b-a3b")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend({"role": m["role"], "content": m["content"]}
                    for m in history if m["role"] in {"user", "assistant"})
    payload = {"model": model, "messages": messages,
               "max_tokens": int(os.getenv("NVIDIA_MAX_TOKENS", "700")),
               "temperature": 0.6, "stream": False}
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(90, connect=15)) as client:
            response = await client.post(base_url + "/chat/completions",
                headers={"Authorization": "Bearer " + api_key}, json=payload)
            response.raise_for_status()
            answer = response.json()["choices"][0]["message"]["content"]
            if not isinstance(answer, str) or not answer.strip():
                raise ModelRequestError("O modelo retornou uma resposta vazia.")
            return answer.strip()
    except httpx.HTTPStatusError as exc:
        raise ModelRequestError("API NVIDIA HTTP " + str(exc.response.status_code) + ": " + exc.response.text[:400]) from exc
    except (httpx.HTTPError, KeyError, IndexError, ValueError) as exc:
        raise ModelRequestError("Não foi possível obter uma resposta válida do Nemotron.") from exc
