from pydantic import BaseModel, Field
from typing import List

class ChatRequest(BaseModel):
    """
    Represents the request model for a user's question to the Q&A bot.
    """
    document_id: str = Field(
        ...,
        description="The unique ID of the document to query against.",
        example="doc_1a2b3c4d5e"
    )
    question: str = Field(
        ...,
        description="The user's natural language question about the PRD.",
        example="Does the auth system use OAuth 2.0 or a standard email & password?"
    )


class ChatResponse(BaseModel):
    """
    Represents the response model from the Q&A bot, containing the answer
    and its source references from the PRD.
    """
    answer: str = Field(
        ...,
        description="The generated, natural language answer to the user's question.",
        example="The authentication system is specified to use OAuth 2.0 for user sign-in."
    )
    source_references: List[str] = Field(
        ...,
        description="A list of direct text snippets from the PRD that support the answer, providing source grounding.",
        example=[
            "Section 4.2 states: The system will implement OAuth 2.0 for third-party authentication to ensure secure and standard-based user login."
        ]
    )