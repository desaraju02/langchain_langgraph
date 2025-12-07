from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
import os
from dotenv import load_dotenv
load_dotenv()


os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
parser = StrOutputParser()

from langchain_core.prompts import ChatPromptTemplate
generic_template = "Translate the following English text to {language}"
prompt_template = ChatPromptTemplate.from_messages([
    ("system", generic_template), ("user", "{text}")
])

chain = prompt_template | llm | parser
# result = chain.invoke({"language": "Marathi", "text": "Good morning, have a nice day!"})
# print(result)

## App Definition
app = FastAPI(
    title="LangChain Server",
    version="1.0",
    description="A Simple API server using Langchain runnable interfaces"
)

# Adding chain routes
add_routes(
    app,
    chain,
    path='/chain'
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="localhost",port=8000)