from app.services.llm_service import LLMService

class SummaryAgent:
    def __init__(self):
        self.llm_service = LLMService()

    def generate_summary(self, text):
        prompt = f"Please provide a concise summary of the following text:\n\n{text}"
        summary = self.llm_service.get_completion(prompt)
        return summary
