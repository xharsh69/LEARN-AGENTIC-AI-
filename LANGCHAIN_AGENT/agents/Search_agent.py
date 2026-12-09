from langchain.agents import create_agent
from models.llm import Openai , Groq
from tools.search_tool import Searchtool
from prompts.react_prompt import search_prompt



model = Openai()
# model = Groq()
tools = [Searchtool()]
prompt = search_prompt()

def search_agent():
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=prompt
    )

    return agent

