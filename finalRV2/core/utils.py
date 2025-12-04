import os
from google import genai


class GeminiChatBot:
    """
    Simple wrapper around Gemini API for Q&A on Electrical Machines.
    Expects GEMINI_API_KEY in environment (or passed into genai.Client()).
    """

    def __init__(self, model_name: str = "gemini-2.5-flash"):
        # If GEMINI_API_KEY is set, this works automatically.
        # Alternatively:
        # self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.client = genai.Client()
        self.model_name = model_name

        self.system_prompt = (
            "You are an expert tutor in Electrical Machines for B.Tech students. "
            "Answer questions ONLY from topics like DC machines, induction motors, "
            "synchronous machines, transformers, and basic electrical machine principles. "
            "Explain clearly and concisely, with equations and bullet points where useful. "
            "Keep answers exam-oriented and textbook-correct."
        )

    def ask(self, question: str) -> str:
        question = (question or "").strip()
        if not question:
            return "Please enter a valid question about Electrical Machines."

        prompt = (
            f"{self.system_prompt}\n\n"
            f"User question: {question}\n\n"
            f"Answer in a clear, structured manner:"
        )

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )
        except Exception as e:
            return f"Error contacting Gemini API: {e}"

        #Correctly extract just the answer text
        answer = ""

        # New SDK: response.text is usually a string property
        text_attr = getattr(response, "text", None)

        if isinstance(text_attr, str):
            answer = text_attr
        elif callable(text_attr):
            # Some versions expose .text() as a method
            answer = text_attr()
        else:
            # Fallback: manually join candidate parts
            try:
                if getattr(response, "candidates", None):
                    parts = response.candidates[0].content.parts
                    answer = "".join(
                        getattr(p, "text", "") for p in parts
                    )
            except Exception:
                answer = ""

        answer = (answer or "").strip()
        if not answer:
            return "I couldn't generate an answer just now. Please try rephrasing your question."

        return answer
