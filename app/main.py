import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import chainlit as cl
from app.agents.pdf_agent import PDFAgent
import os

# Create a directory to store uploaded files
if not os.path.exists("data/uploads"):
    os.makedirs("data/uploads")

@cl.on_chat_start
async def start():
    # Instantiate the agent
    agent = PDFAgent()
    cl.user_session.set("agent", agent)

    # Welcome message
    await cl.Message(
        content="Welcome! Please upload a PDF file to get started.",
    ).send()

@cl.on_message
async def main(message: cl.Message):
    agent = cl.user_session.get("agent")

    # Check for file uploads
    if message.elements:
        for element in message.elements:
            if "pdf" in element.mime:
                file_path = f"data/uploads/{element.name}"
                with open(file_path, "wb") as f:
                    f.write(element.content)

                # Process the PDF
                summary, mcqs = agent.process_pdf(file_path)

                # Display the results
                if summary and mcqs:
                    await cl.Message(content=f"**Summary:**\n{summary}").send()
                    await cl.Message(content=f"**MCQs:**\n{mcqs}").send()
                else:
                    await cl.Message(content="Sorry, I couldn't process the PDF.").send()
                return

    # If no file is uploaded
    await cl.Message(content="Please upload a PDF file.").send()
