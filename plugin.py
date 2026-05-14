from langchain_huggingface import ChatHuggingFace ,HuggingFaceEmbeddings
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Literal,Optional
from pydantic import BaseModel, Field



load_dotenv()

llm = HuggingFaceEmbeddings(
    re
    
)

model = ChatHuggingFace(llm=llm)