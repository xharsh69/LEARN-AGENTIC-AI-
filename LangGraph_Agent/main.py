
from typing import TypedDict

from langgraph.graph import StateGraph, START, END


# 1. Define the graph state
class AgentState(TypedDict):
    query: str
    answer: str


# 2. Create a node
def agent_node(state: AgentState):

    query = state["query"]

    return {
        "answer": f"You asked: {query}"
    }


# 3. Create the graph
builder = StateGraph(AgentState)

# 4. Add node
builder.add_node("agent", agent_node)

# 5. Connect nodes
builder.add_edge(START, "agent")
builder.add_edge("agent", END)

# 6. Compile graph
graph = builder.compile()


# 7. Execute graph
response = graph.invoke({
    "query": "What is Agentic AI?",
    "answer": ""
})

print(response)
