from langgraph.graph import StateGraph , START , END
from typing import TypedDict
from pydantic import BaseModel


class Bmistate(TypedDict):
   weight_kg : float 
   height_m :float
   bmi : float
   cetegory :str

graph = StateGraph(Bmistate)

def calcluat_bmi(state:Bmistate) -> Bmistate:
    weight = state["weight_kg"]
    height = state["height_m"]

    bmi = weight / (height**2)

    state["bmi"] = round(bmi , 2)

    return state

def lebal_bmi(state:Bmistate) -> Bmistate:
    bmi = state["bmi"] 
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    state["cetegory"] = category

    return state
    

graph.add_node("calcluat_bmi" , calcluat_bmi)
graph.add_node("lebal_bmi" , lebal_bmi)

graph.add_edge(START , "calcluat_bmi")
graph.add_edge("calcluat_bmi" , "lebal_bmi")
graph.add_edge("lebal_bmi" , END)

work_flow = graph.compile()

    
   
result = work_flow.invoke({
    "weight_kg": 70.0,
    "height_m": 1.75
})

print(result)

# print(work_flow.get_graph().draw_mermaid())