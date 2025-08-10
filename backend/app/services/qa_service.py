from app.schemas.chat import ChatResponse
from app.core.config import settings
from google.generativeai import Client

class QAService:
    def __init__(self):
        self.client = Client(api_key=settings.GEMINI_API_KEY)

    def answer_question(self, question: str, context_data: List[ExtractedSection]) -> ChatResponse:
        """Answers a question based on the context data."""
        context_text = "\n".join([section.source_text for section in context_data])  # Create a context string
        prompt = (
            f"You are a helpful assistant analyzing a Product Requirements Document. "
            f"Based ONLY on the following context, answer the user's question.\n\n"
            f"Context: {context_text}\n\n"
            f"User Question: {question}"
        )

        response = self.client.generate(prompt=prompt, max_tokens=150)  # Adjust token limit as needed
        answer = response.text

        return ChatResponse(
            answer=answer,
            source_references=[context_text]  # Include context for verification
        )
