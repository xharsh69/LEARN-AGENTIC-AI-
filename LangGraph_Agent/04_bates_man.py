from langgraph.graph import StateGraph , START , END
from langchain_groq import ChatGroq
from dotenv import load_dotenv 
from typing import TypedDict , Optional
from pydantic import BaseModel


load_dotenv()


class Bates_man(TypedDict):
    run : int 
    balls : int
    fours : int
    sixes : int

    sr: float 
    bpb: float 
    boundry_percent: float 
    summry: str 

graph = StateGraph(Bates_man)


def claclute_sr(state:Bates_man) -> Bates_man :

    sr = (state["run"]*state["balls"])/100

    return {"sr": sr}

def claclute_bpb(state:Bates_man) -> Bates_man :

    bpb = state["balls"]/(state["fours"]+state["sixes"])

    return {"bpb" : bpb}

def claclute_b_p(state:Bates_man) -> Bates_man :

    boundry_percent= ((state["fours"]+state["sixes"])/state["run"])*100

    return {"boundry_percent": boundry_percent }

def summry(state:Bates_man) -> Bates_man :

    summry = f"""
            Runs Scored : {state["run"]}
            Strike Rate : {state["sr"]}
            Balls Per Boundary : {state["bpb"]}
            Boundary Percentage : {state["boundry_percent"]}
            Balls Faced : {state["balls"]}
            """
    return {"summry" :summry}

graph.add_node("claclute_sr" , claclute_sr)
graph.add_node("claclute_bpb" , claclute_bpb)
graph.add_node("claclute_b_p" , claclute_b_p)
graph.add_node("summry" , summry)


graph.add_edge(START , "claclute_sr")
graph.add_edge(START , "claclute_bpb")
graph.add_edge(START , "claclute_b_p")

graph.add_edge("claclute_sr" , "summry")
graph.add_edge("claclute_bpb" , "summry")
graph.add_edge("claclute_b_p" , "summry")
graph.add_edge("summry" , END)

workflow = graph.compile()

intial_state = {"run": 75,
        "balls": 42,
        "fours": 6,
        "sixes": 5}

final_state = workflow.invoke(intial_state)

print(final_state)



