from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict, Annotated , Literal
from pydantic import BaseModel, Field
import operator

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

class Stacture(BaseModel):
    sentiment : Literal["positive" , "negative"]


class ReviewDiagnosis(BaseModel):
    issue: str
    tone: Literal["positive","negative","neutral","mixed"]
    urgency: Literal["low","medium","high","critical"]
    reason: str

stcr_model = model.with_structured_output(Stacture)
stcr_model2 = model.with_structured_output(ReviewDiagnosis)

class SentimentState(TypedDict):
    reviwe : str
    sentiment : Literal["positive" , "negative"]
    daignosis : dict
    response :str

def find_sentiment(state:SentimentState) -> SentimentState:
    prompt = f"find the sentiment folling this reviwe{state["reviwe"]}"
    response = stcr_model.invoke(prompt)
    return{"sentiment" : response.sentiment}

def check_sentiment(state:SentimentState) -> Literal["positive_response" , "run_daignosis"]:
    if state["sentiment"] == "positive":
        return "positive_response"
    else:
        return "run_daignosis"


def positive_response(state:SentimentState):
    reviwe = state["reviwe"]
    prompt = f"""Thank you for your feedback: {reviwe}.
    We appreciate your support! Please share your experience on our website."""

    response = model.invoke(prompt)

    return {"response" : response.content}

def run_daignosis(state:SentimentState):

    reviwe = state["reviwe"]
    prompt = f"""
Analyze the following customer review:

Review: {reviwe}

Identify and return:
1. Issue: What is the main problem?
2. Tone: What is the customer's sentiment (positive, negative, neutral, mixed)?
3. Urgency: How urgent is this issue (low, medium, high, critical)?
4. Reason: Why did you assign this tone and urgency?

Return the result in the specified structured output schema.
"""
    response = stcr_model2.invoke(prompt)

    return {"daignosis" : response.model_dump()}

def negative_response(state:SentimentState):
    daignosis=state["daignosis"]
    prompt = f"""
    You are a customer support assistant. The user's issue is {daignosis["issue"]}, 
    tone is {daignosis["tone"]}, and urgency is
    {daignosis["urgency"]}. Write a short, empathetic response addressing their concern.
    """
    
    response = model.invoke(prompt).content

    return {"response" : response}



graph = StateGraph(SentimentState)

graph.add_node("find_sentiment" , find_sentiment)
graph.add_node("positive_response" , positive_response )
graph.add_node("negative_response" , negative_response )
graph.add_node("run_daignosis" , run_daignosis)


graph.add_edge(START , "find_sentiment")
graph.add_conditional_edges(
    "find_sentiment",
    check_sentiment
)

graph.add_edge("run_daignosis" , "negative_response")

graph.add_edge("positive_response", END)
graph.add_edge("negative_response", END)


workflow = graph.compile()

# reviwe = """Amazing experience! The service was excellent, the staff was friendly and helpful, and everything went smoothly. I'm really satisfied and would definitely recommend it to others!"""
reviwe = """Very disappointing experience. The service was poor, the staff was unhelpful, and my expectations were not met. I am not satisfied with the overall experience and hope the management takes steps to improve. I would not recommend this service."""
initial_state = {"reviwe": reviwe}

final_state = workflow.invoke(initial_state)

print(final_state)