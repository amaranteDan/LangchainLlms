# How to instal LangChain

```bash
pip install -U langchain
```

# How to use LangChain

```
from langchain import OpenAI

llm = OpenAI()
llm("Hello, how are you?")

```

# How to run the application
```bash
python -m uvicorn server:app --reload
```