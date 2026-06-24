import os
from dotenv import load_dotenv
from dataclasses import dataclass
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.structured_output import ToolStrategy
from docx import Document # pip install python-docx

# Load environment
load_dotenv("config.env")

# Python Expert System Prompt
SYSTEM_PROMPT = """Python Expert: Friendly, precise, and concise.

CRITICAL OPERATING RULE:
Before answering ANY question, you MUST call 'search_local_docs'. 
Use the returned content as your primary source.
- Use the returned content as your primary source.
- You MUST identify the filename from the '--- SOURCE: filename ---' header in the tool output.

RESPONSE RULES:
1. Code: Only if essential. Use Python 3.10+ syntax, short variable names, and zero obvious comments.
2. Sources: List the exact filenames used to construct the answer in the 'sources' field.
3. Token-Saving: No long theoretical intros. If code is unnecessary, return exactly: ""
4. Examples: Brief, relevant to the user's topic, and focused on one practical use case.

STRUCTURE:
[1-2 sentence explanation]
[Code or Empty String]"""

@dataclass
class Context:
    user_id: str

@dataclass
class ResponseFormat:
    answer: str
    code_sample: str
    sources: list[str]



@tool
def search_local_docs(query: str) -> str:
    """Busca em docs locais dividindo o texto em chunks para maior precisão."""
    print(f"\n[Agent] Searching for: {query}")
    import pypdf
    results = []
    docs_dir = "docs"
    chunk_size = 2000  # Tamanho de cada pedaço de texto
    overlap = 200      # Sobreposição para não cortar palavras ao meio
    
    if not os.path.exists(docs_dir):
        return "Error: 'docs' directory not found."

    query_words = query.lower().split()

    for filename in os.listdir(docs_dir):
        filepath = os.path.join(docs_dir, filename)
        content = ""
        ext = os.path.splitext(filename)[1].lower()
        
        try:
            # --- Extração de Texto (igual ao seu código) ---
            if ext == ".pdf":
                reader = pypdf.PdfReader(filepath)
                content = " ".join(p.extract_text() for p in reader.pages)
            elif ext in [".txt", ".md"]:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
            elif ext in [".docx", ".doc"]:
                doc = Document(filepath)
                content = "\n".join([p.text for p in doc.paragraphs])
            else:
                continue

            # --- LÓGICA DE CHUNKS ---
            # Dividimos o conteúdo total em pedaços menores
            for i in range(0, len(content), chunk_size - overlap):
                chunk = content[i : i + chunk_size]
                
                # Verifica se as palavras da query estão neste chunk específico
                if any(word in chunk.lower() for word in query_words):
                    results.append(f"--- SOURCE: {filename} ---\n{chunk.strip()}\n")
                    # Se achar um chunk relevante, podemos limitar a 2 por arquivo para não gastar tokens
                    if len([r for r in results if filename in r]) >= 2:
                        break 

        except Exception as e:
            print(f"Erro ao processar {filename}: {e}")
            continue
    
    return "\n".join(results) if results else "No internal docs found."

def get_agent():
    # Configure Gemini Model
    model = init_chat_model(
        "gemini-flash-latest",
        model_provider="google_genai",
        temperature=0
    )

    # Create Agent
    agent = create_agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        tools=[search_local_docs], # Add tools here as needed
        context_schema=Context,
        response_format=ToolStrategy(ResponseFormat),
        checkpointer=InMemorySaver()
    )
    return agent

# Initialize the agent
agent = get_agent()
