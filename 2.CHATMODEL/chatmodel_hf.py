from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

kwargs = {
    "max_new_tokens" : 100 
}

llm =HuggingFaceEndpoint (
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task= "text-generation",
    **kwargs

)

model =ChatHuggingFace      (llm=llm)

result = model.invoke("what is the capital of indaia")

print(result.content)