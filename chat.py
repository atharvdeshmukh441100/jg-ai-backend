from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(
    model="deepseek/deepseek-v4-flash",
    api_key=os.environ.get("OPEN_ROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def chat (prompt, history) -> str:
    history.append({"role": "user" , "content": prompt})
    response = llm.invoke(history)
    return response.content