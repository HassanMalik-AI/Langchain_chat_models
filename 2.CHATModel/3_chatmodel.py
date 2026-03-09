from langchain_google_genai import GoogleGenAI
from dotenv import load_dotenv
load_dotenv()
input_prompt = input("Enter a prompt: {}")
model = GoogleGenAI(model="", temperature=0.9)
response = model.invoke(input_prompt)
print(response.content)