from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model="", temperature=0.9)

response = llm.invoke("What is the capital of France?")

print(response)