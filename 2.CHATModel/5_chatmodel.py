from langchain_huggingface import HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint.from_model_id(
    repo_id='',
    task="text-generation",
    pipelines_kwargs={"max_new_tokens": 100,
                       "temperature": 0.2
                       }

)

response = llm.invoke("What is the capital of France?")
print(response)