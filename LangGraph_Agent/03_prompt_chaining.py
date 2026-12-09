from langgraph.graph import StateGraph , START , END
from langchain_groq import ChatGroq
from dotenv import load_dotenv 
from typing import TypedDict

load_dotenv()

model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=1
    )

class BlogState(TypedDict):
    title : str
    outline : str
    clntent : str


graph = StateGraph(BlogState)

def create_outline(state:BlogState) -> BlogState:
    title =  state["title"]

    prompt = f"create the outline base this topic - {title}"

    outline  = model.invoke(prompt)

    state["outline"] = outline.content
    return state


def create_blog(state:BlogState) -> BlogState:
    title =  state["title"]
    outline = state["outline"]

    prompt = f"create the blog base this topic - {title} and here is outline - {outline}"

    blog  = model.invoke(prompt)

    state["blog"] = blog.content
    return state


    


graph.add_node("create_outline" , create_outline)
graph.add_node("create_blog" , create_blog)


graph.add_edge(START , "create_outline")
graph.add_edge("create_outline" , "create_blog")
graph.add_edge("create_blog" , END)


workflow = graph.compile()

intial_state = {"title":"raise of AI in india"}

final_state = workflow.invoke(intial_state)

print(final_state)

print(final_state["outline"])