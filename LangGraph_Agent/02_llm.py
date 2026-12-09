from langgraph.graph import StateGraph , START , END
from langchain_groq import ChatGroq
from dotenv import load_dotenv 
from typing import TypedDict


load_dotenv()

class llmstate(TypedDict):
    qns : str
    ans : str


graph = StateGraph(llmstate)

def qnstion(state:llmstate) -> llmstate:
    qns = input("enter you query:")

    state["qns"] = qns

    return state

def anstion(state:llmstate) -> llmstate:
    
    model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=1
    )

    q = state["qns"]

    result = model.invoke(q)
    state["ans"] = result.content

    return state

graph.add_node("Q" , qnstion)
graph.add_node("A" , anstion)

graph.add_edge(START , "Q")
graph.add_edge("Q" , "A")
graph.add_edge("A" , END)

work_flow=graph.compile()

result = work_flow.invoke({})

print(result["ans"])






