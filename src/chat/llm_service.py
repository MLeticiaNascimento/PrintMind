from langchain.chat_models import BaseChatModel, init_chat_model
from dotenv import load_dotenv

load_dotenv()

def load_llm() ->BaseChatModel:
    return init_chat_model(
        model="gpt-oss:20b",
        model_provider="ollama",
        base_url="http://127.0.0.1:11434",
        temperature=0.2
    )