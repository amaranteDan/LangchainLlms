# Build a imagem
docker build -t langchain-app .

# Compactar a imagem
docker save -o agent-app.tar agent-app && gzip agent-app.tar

# Executar container
docker run -p 8000:8000 --env-file config.env agent-app

## Configurando a rede
- docker run -p 8000:8000 --hostname python-agent --network bridge --env-file config.env agent-app
- Ou crie uma rede custom para usar DNS interno:
docker network create minha-rede
docker run -p 8000:8000 --hostname python-agent --network minha-rede --env-file config.env agent-app
- Depois edite o hosts do host (opcional):
# No Windows (PowerShell como admin)
"172.17.0.2 python-agent" | Out-File -Append -Encoding ASCII C:\Windows\System32\drivers\etc\hosts

Ran command: `source ./.venv/Scripts/activate`
Ran command: `which python`
Ran command: `pip list`
Ran command: `uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload`
Ran command: `uvicorn main.main:app --host 0.0.0.0 --port 8000 --reload`
Listed directory LangchainLlms
Viewed server.py:1-40
Viewed guia.md:1-17
Viewed main.py:1-22
Listed directory static

Para rodar a parte web deste projeto, você deve utilizar o arquivo **`server.py`**, que é o servidor web estruturado com **FastAPI**, em vez do `main.py` (que é a interface de linha de comando interativa).

Como o seu ambiente virtual (`.venv`) já está ativado e as dependências instaladas, você tem duas formas principais de iniciar o servidor:

### Opção 1: Executar o script diretamente com Python
O arquivo `server.py` já possui a inicialização do Uvicorn configurada internamente. Basta rodar:

```bash
python server.py
```

### Opção 2: Executar o Uvicorn via linha de comando (com live reload)
Se você preferir habilitar o recarregamento automático do servidor sempre que alterar o código, execute:

```bash
uvicorn server:app --reload
```

---

### Acessando a aplicação
Após iniciar o servidor por qualquer um dos comandos acima, abra o navegador e acesse:

* **Página inicial do chat:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/) (que serve o arquivo `static/index.html`)
* **Documentação interativa da API (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)