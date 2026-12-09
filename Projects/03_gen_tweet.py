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

class Feedback(BaseModel):
    feedback : str = Field(description="give the feedback for this tweet")
    evaluation : Literal["approved" , "need_improvement"]

class TweetState(TypedDict):
    topic : str
    tweet: str
    evaluation : Literal["approved" , "need_improvement"]
    feedback : str
    iteration : int  
    max_iteration : int
    tweet_history : Annotated[list[str] , operator.add]
    feedback_history : Annotated[list[str] , operator.add]


graph = StateGraph(TweetState)  

def generate_tweet(state:TweetState) -> TweetState:
    topic = state["topic"]
    prompt = f"""Generate an engaging, natural, and impactful tweet about: {topic}. Use a strong hook, simple language, and a conversational tone. Keep it concise, avoid AI-style wording, and make it ready to post on X."""
    response = model.invoke(prompt)

    return {"tweet" : response.content , "tweet_history": [response.content]}

def evaluate_tweet(state: TweetState) -> TweetState:
    tweet = state["tweet"]

    prompt = f"""Act as a strict professional X (Twitter) content critic.
    Evaluate the tweet's hook, engagement, clarity, originality,
    relevance, readability, grammar, and audience appeal.

    Give honest and actionable feedback.
    Return approved or need_improvement.

    Tweet: {tweet}"""

    stcr_model = model.with_structured_output(Feedback)
    response = stcr_model.invoke(prompt)

    return {
        "feedback": response.feedback,
        "evaluation": response.evaluation,
        "feedback_history" : [response.feedback]
    }

def check_tweet(state:TweetState) -> Literal["post", "optimize"]:
    evaluation = state["evaluation"]
    
    

    if evaluation == "approved":
        return "post"
    if state["iteration"] >= state["max_iteration"]:
        return "post"
    else:
        return "optimize"

def optimize_tweet(state :TweetState):
    tweet = state["tweet"]
    feedback = state["feedback"]
    prompt = f"""Improve the tweet based on the reviewer's feedback. Fix the identified issues while maintaining the original topic, meaning, and tone. Return only the final improved tweet.
    Tweet: {tweet}
    Feedback: {feedback}"""
    response = model.invoke(prompt).content
    iteration = state["iteration"] +1
    return {
    "tweet": response,
    "iteration": iteration
    }

def post_tweet(state :TweetState):
    
    return {"tweet": state["tweet"]}



graph.add_node("generate", generate_tweet)
graph.add_node("evaluate", evaluate_tweet)
graph.add_node("optimize", optimize_tweet)
graph.add_node("post", post_tweet)


graph.add_edge(START, "generate")
graph.add_edge("generate", "evaluate")

graph.add_conditional_edges(
    "evaluate",
    check_tweet,
    {
        "post": "post",
        "optimize": "optimize"
    }
)

graph.add_edge("optimize", "evaluate")
graph.add_edge("post", END)




workflow = graph.compile()
intial_state = {"topic": "fetuar of polotics in india" , 
                "iteration" : 0,
                "max_iteration" : 5}

result = workflow.invoke(intial_state)
print(result)


