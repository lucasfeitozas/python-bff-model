# bff-exemplo-python

BFF (Backend for Frontend) simples em FastAPI. Recebe requisições do frontend, aplica
middlewares transversais (correlation id, logging, security headers) e repassa para o
backend real através de um `BackendClient`.

## Estrutura

```
app/
  clients/        # HTTP clients para serviços downstream (o adapter fica aqui, não há pasta separada)
  middlewares/     # correlation_id, logging, security_headers
  services/        # orquestração + mapeamento entre schema do frontend e do backend
  routers/         # endpoints HTTP expostos ao frontend
  schemas/         # contratos (pydantic) usados nas rotas
  config/          # settings via env vars
  exceptions.py    # erros do domínio BFF + handler global
  dependencies.py  # injeção de dependências do FastAPI
  main.py          # monta app, middlewares e routers

mock_backend/      # backend fake, simula o serviço real que o BFF consome
tests/             # testes com o backend mockado via respx (sem subir servidor)
```

## Rodando a simulação (frontend -> BFF -> backend)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# terminal 1: sobe o backend mock na porta 9000
uvicorn mock_backend.main:app --port 9000 --reload

# terminal 2: sobe o BFF na porta 8000
uvicorn app.main:app --port 8000 --reload
```

Simulando o frontend chamando o BFF:

```bash
curl -s -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Ada Lovelace", "email": "ada@example.com"}' | jq

curl -s http://localhost:8000/users/<id-retornado-acima> | jq
```

O BFF gera (ou propaga, se o frontend enviar `X-Correlation-ID`) um id de correlação,
loga a requisição e repassa para o mock backend, retornando a resposta já no formato
esperado pelo frontend.

## Testes

```bash
pytest -v
```

## Rodando com Docker

Um único `Dockerfile` é reaproveitado pelos dois serviços (`bff` e `mock-backend`),
cada um sobrescrevendo o `command`. O `docker-compose.yml` sobe ambos na mesma rede,
com o BFF apontando para `http://mock-backend:9000`.

```bash
docker compose up --build
```

- BFF: http://localhost:8000
- Mock backend: http://localhost:9000

```bash
docker compose down
```
