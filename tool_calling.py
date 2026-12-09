from langchain.tools import tool
from Model.models import Groq

llm = Groq()

@tool
def get_weather(city: str) -> str:
    """Get weather information for a city."""
    return f"The weather in {city} is 25°C."

@tool
def find_name(name: str) -> str:
    """Return a message containing the provided name."""
    return f"My name is {name}"

quary = input("enter your Quary")

llm_with_tools = llm.bind_tools([get_weather , find_name])

response = llm_with_tools.invoke(quary)

print(response.tool_calls)