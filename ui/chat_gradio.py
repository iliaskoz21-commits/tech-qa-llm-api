import gradio as gr
import requests

# URL of the FastAPI backend
API_URL = "http://127.0.0.1:8000/api/ask"

def ask_question(question, model):
    """
    Sends the question to the FastAPI backend and returns the answer.
    """
    try:
        response = requests.post(API_URL, json={"question": question, "model": model})
        if response.status_code == 200:
            return response.json()["answer"]
        else:
            return f"Error {response.status_code}: {response.text}"
    except Exception as e:
        return f"Exception: {e}"

# Dropdown with available models
MODEL_OPTIONS = ["mistral:latest", "llama2"]

# Create Gradio interface
iface = gr.Interface(
    fn=ask_question,
    inputs=[
        gr.Textbox(label="Question", placeholder="Type your technical question here..."),
        gr.Dropdown(MODEL_OPTIONS, label="Model")
    ],
    outputs="text",
    title="Tech QA LLM Chat",
    description="Ask technical questions to a local LLM (Mistral/Ollama)."
)

if __name__ == "__main__":
    # Launch the Gradio UI in the browser
    iface.launch()
