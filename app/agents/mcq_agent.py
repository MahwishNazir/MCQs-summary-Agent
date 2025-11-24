from app.services.llm_service import LLMService

class MCQAgent:
    def __init__(self):
        self.llm_service = LLMService()

    def generate_mcqs(self, text):
        prompt = f"Based on the following text, generate 3 multiple-choice questions with 4 options each. Indicate the correct answer for each question:\n\n{text}"
        mcqs = self.llm_service.get_completion(prompt)
        return mcqs
