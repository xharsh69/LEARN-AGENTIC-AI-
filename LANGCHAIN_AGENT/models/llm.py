import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI


load_dotenv()

def Groq():
    model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=1
    )

    return model

def Openai():
    model = ChatOpenAI(
    model="auto",
    base_url=os.getenv("FREELLMAPI_BASE_URL"),
    api_key=os.getenv("FREELLMAPI_API_KEY"),
    temperature=0.7
    )

    return model


