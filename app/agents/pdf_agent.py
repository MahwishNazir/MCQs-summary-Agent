from app.services.pdf_processor import process_pdf
from app.agents.summary_agent import SummaryAgent
from app.agents.mcq_agent import MCQAgent

class PDFAgent:
    def __init__(self):
        self.summary_agent = SummaryAgent()
        self.mcq_agent = MCQAgent()

    def process_pdf(self, file_path):
        chunks = process_pdf(file_path)
        if chunks:
            text = " ".join(chunks)
            summary = self.summary_agent.generate_summary(text)
            mcqs = self.mcq_agent.generate_mcqs(text)
            return summary, mcqs
        return None, None
