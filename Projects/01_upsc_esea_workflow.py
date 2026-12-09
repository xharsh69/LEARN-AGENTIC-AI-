
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict, Annotated
from pydantic import BaseModel, Field
import operator

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


class Evaluation(BaseModel):
    feedback: str = Field(description="Evaluation feedback")
    score: float = Field(description="Score out of 10" , gt=0)


class EssayState(TypedDict):
    essay: str

    cot_feedback: str
    cot_score: float

    dot_feedback: str
    dot_score: float

    language_feedback: str
    language_score: float

    final_feedback: str
    final_score: float

    individual_scores: Annotated[list[float], operator.add]


structured_model = model.with_structured_output(Evaluation)

graph = StateGraph(EssayState)


def cot_evaluation(state: EssayState) -> dict:
    essay = state["essay"]

    prompt = f"""
    Evaluate this essay on clarity of thought,
    logical flow and coherence.

    Essay:
    {essay}

    Give constructive feedback and a score out of 10.
    """

    response = structured_model.invoke(prompt)

    return {
        "cot_feedback": response.feedback,
        "cot_score": response.score,
        "individual_scores": [response.score]
    }


def dot_evaluation(state: EssayState) -> dict:
    essay = state["essay"]

    prompt = f"""
    Evaluate this essay on depth of thought,
    originality of ideas and analytical reasoning.

    Essay:
    {essay}

    Give constructive feedback and a score out of 10.
    """

    response = structured_model.invoke(prompt)

    return {
        "dot_feedback": response.feedback,
        "dot_score": response.score,
        "individual_scores": [response.score]
    }


def language_evaluation(state: EssayState) -> dict:
    essay = state["essay"]

    prompt = f"""
    Evaluate this essay on grammar, vocabulary,
    sentence structure and language quality.

    Essay:
    {essay}

    Give constructive feedback and a score out of 10.
    """

    response = structured_model.invoke(prompt)

    return {
        "language_feedback": response.feedback,
        "language_score": response.score,
        "individual_scores": [response.score]
    }


def final_evaluation(state: EssayState) -> dict:

    avg_score = (
        sum(state["individual_scores"])
        / len(state["individual_scores"])
    )

    final_prompt = f"""
    Evaluate this UPSC essay using the following results.

    Essay:
    {state["essay"]}

    COT Feedback: {state["cot_feedback"]}
    DOT Feedback: {state["dot_feedback"]}
    Language Feedback: {state["language_feedback"]}

    Average score: {avg_score}/10.

    Provide overall feedback and a final score out of 10.
    """

    response = structured_model.invoke(final_prompt)

    return {
        "final_feedback": response.feedback,
        "final_score": response.score
    }


graph.add_node("cot_evaluation", cot_evaluation)
graph.add_node("dot_evaluation", dot_evaluation)
graph.add_node("language_evaluation", language_evaluation)
graph.add_node("final_evaluation", final_evaluation)


graph.add_edge(START, "cot_evaluation")
graph.add_edge(START, "dot_evaluation")
graph.add_edge(START, "language_evaluation")

graph.add_edge("cot_evaluation", "final_evaluation")
graph.add_edge("dot_evaluation", "final_evaluation")
graph.add_edge("language_evaluation", "final_evaluation")

graph.add_edge("final_evaluation", END)


workflow = graph.compile()


with open("essay.txt", encoding="utf-8") as f:
    essay = f.read()


initial_state = {
    "essay": essay,
    "individual_scores": []
}

final_state = workflow.invoke(initial_state)

print(final_state)
