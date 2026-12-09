
from typing import Literal

from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


# 1. Define the structured output schema
class UserIntent(BaseModel):
    intent: Literal[
        "question",
        "research",
        "calculation",
        "other"
    ] = Field(description="Category of the user's query")

    topic: str = Field(
        description="Main topic of the user's request"
    )

    requires_tool: bool = Field(
        description="Whether an external tool is genuinely required"
    )

    reason: str = Field(
        description="Brief explanation for selecting this intent"
    )


# 2. Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# 3. Configure structured output using JSON mode
structured_llm = llm.with_structured_output(
    UserIntent,
    method="json_mode"
)


# 4. Get user input
query = input("Enter your query: ")


# 5. Invoke the model
try:
    response = structured_llm.invoke(
        f"""
        Classify the following user query.

        Rules:
        - question: General information or explanations.
        - research: Requires external research or current information.
        - calculation: Requires mathematical calculation.
        - other: Anything outside these categories.

        Set requires_tool to true only when an external
        tool is genuinely needed.

        Return a valid JSON object matching this schema:
        {{
            "intent": "question",
            "topic": "main topic",
            "requires_tool": false,
            "reason": "Brief explanation"
        }}

        User query: {query}
        """
    )

    # 6. Display the result
    print("\nStructured Response:")
    print(response)

    print("\nDictionary Output:")
    print(response.model_dump())

except Exception as e:
    print(f"\nError: {type(e).__name__}: {e}")
