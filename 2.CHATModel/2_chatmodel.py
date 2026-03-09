from langchain.anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
input_prompt = input("Enter a prompt: {}")

model = Anthropic(model="", temperature=0.9, max_tokens=10)
response = model.invoke({"input": input_prompt})
print(response.content)