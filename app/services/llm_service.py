from ollama import chat

# Template for LLM prompt
PROMPT_TEMPLATE = """
You are a technical expert. Answer the following question concisely and clearly.

Question:
{question}
"""

async def get_answer(question: str, model: str = "mistral:latest") -> dict:
    """
    Sends a question to the local LLM (Ollama/Mistral) and returns the response.
    Handles exceptions gracefully and returns a clean dictionary.
    """
    prompt = PROMPT_TEMPLATE.format(question=question)

    try:
        # Call the Ollama chat function
        response = chat(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )

        # Extract the actual text from the response
        if hasattr(response, "message") and hasattr(response.message, "content"):
            answer_text = response.message.content
        else:
            answer_text = str(response)

        return {
            "answer": answer_text,
            "prompt_used": prompt,
            "model_used": model
        }

    except Exception as e:
        # Return the error as part of the response instead of raising 500
        return {
            "answer": f"Internal error: {e}",
            "prompt_used": prompt,
            "model_used": model
        }
