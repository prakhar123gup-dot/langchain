from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task= "text genration"


) 

model =ChatHuggingFace(llm=llm)

parser = StrOutputParser()

prompt = PromptTemplate(
    template ="write a joke {topic} ",
    input_variables=["topic"]

)
chain = RunnableSequence(prompt,model ,parser)

print(chain.invoke({'topic':'AI'}))

