# 🤖 Python Expert Agent - LangChain & Gemini

Este repositório contém um agente de IA especialista em Python desenvolvido com **LangChain** e **LangGraph**, integrado ao modelo **Gemini (Google GenAI)**. O agente possui uma estratégia avançada de **RAG (Retrieval-Augmented Generation)** local, permitindo que ele consulte e analise documentos internos (`.pdf`, `.txt`, `.md`, `.docx`) divididos em chunks estruturados antes de formular respostas precisas e econômicas em tokens.

---

## 🛠️ Tecnologias e Dependências

---

## 🚀 Funcionalidades Principais

* 🧠 **Agente Especialista:** Configurado sob um rigoroso *System Prompt* focado em precisão, concisão e respostas otimizadas para economia de tokens.
* 🔍 **RAG Local Avançado (Tool Calling):** Execução obrigatória da ferramenta de busca local antes de qualquer resposta.
* 📄 **Leitura Multi-Formato:** Suporte nativo para extração de texto de arquivos PDF, Word (`.doc`, `.docx`), Markdown e Texto Puro.
* ✂️ **Lógica de Chunks Dinâmica:** Divisão inteligente de conteúdo em pedaços de tamanho controlado (`chunk_size: 2000`) com sobreposição (`overlap: 200`) para preservar o contexto sem truncar palavras.
* 💾 **Memória Volátil:** Utiliza `InMemorySaver` do LangGraph para persistência de estado e contexto de conversação por sessão (`user_id`).
* 🎯 **Saída Estruturada:** Retornos padronizados utilizando `dataclasses` para mapear estritamente a resposta, amostra de código e as fontes utilizadas.

---

## 📂 Estrutura do Projeto

```text
├── docs/                  # Diretório contendo os documentos locais (PDFs, DOCX, TXT)
├── config.env             # Arquivo de configuração de variáveis de ambiente
├── main.py                # Código-fonte principal do agente
└── README.md              # Documentação do projeto

```

---

## 🔧 Configuração e Instalação

### 1. Pré-requisitos

Certifique-se de ter o Python 3.10 ou superior instalado em sua máquina.

### 2. Instalação das Dependências

Instale os pacotes necessários utilizando o gerenciador de pacotes de sua preferência:

```bash
pip install langchain langchain-google-genai langgraph python-docx pypdf python-dotenv

```

### 3. Variáveis de Ambiente

Crie um arquivo na raiz do projeto chamado `config.env` e adicione suas credenciais da API da Google:

```env
GEMINI_API_KEY=seu_token_aqui

```

---

## 💡 Como Funciona o Fluxo do Agente

1. **Entrada do Usuário:** O agente recebe a dúvida técnica sobre Python junto com o contexto do `user_id`.
2. **Ativação da Tool:** O agente obrigatoriamente aciona a função `search_local_docs`.
3. **Varredura e Chunking:** O script lê o diretório `./docs`, filtra palavras-chave relevantes dentro dos fragmentos gerados e extrai o contexto limitando o abuso de tokens.
4. **Formatação Estrita:** O Gemini processa o contexto e retorna a estrutura exata definida na classe `ResponseFormat`:
* `answer`: Explicação concisa de até duas sentenças.
* `code_sample`: Código limpo em Python 3.10+ (ou string vazia se irrelevante).
* `sources`: Lista exata dos arquivos lidos.



---

## 👥 Créditos e Revisão

* **Desenvolvedor:** Daniel Amarante

