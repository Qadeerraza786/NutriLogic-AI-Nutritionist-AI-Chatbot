# ============================================================================
# LLM (LARGE LANGUAGE MODEL) INTEGRATION MODULE
# ============================================================================
# This module handles communication with Groq API to get AI responses.
# Uses Llama 3.3 70B model for nutrition-focused conversations.
# ============================================================================

# Import os for accessing environment variables
import os
# Import Groq client library for API communication
from groq import Groq
# Import dotenv to load API key from .env file
from dotenv import load_dotenv

# ============================================================================
# ENVIRONMENT SETUP
# ============================================================================
# Load environment variables from .env file
# This reads GROQ_API_KEY from .env file
load_dotenv()

# ============================================================================
# GROQ CLIENT INITIALIZATION
# ============================================================================
# Create Groq API client instance
# Retrieves API key from environment variable GROQ_API_KEY
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ============================================================================
# GET AI RESPONSE
# ============================================================================
def get_response(messages):
    """
    Calls Llama-3.3-70b via Groq API to generate AI response.
    
    Args:
        messages (list): Full conversation history in format:
            [
                {"role": "system", "content": "..."},
                {"role": "user", "content": "..."},
                {"role": "assistant", "content": "..."},
                ...
            ]
    
    Returns:
        Stream: Streaming response object from Groq API
    
    Raises:
        Exception: Re-raises any API errors for handling in app.py
    
    Model Configuration:
        - Temperature: 0.4 (lower = more deterministic, fact-based)
        - Max tokens: 1024 (response length limit)
        - Top-p: 0.4 (nucleus sampling parameter)
        - Stream: True (enables real-time typewriter effect)
    """
    try:
        # Create chat completion request to Groq API
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Llama 3.3 70B model name
            messages=messages,                   # Full conversation history for context
            temperature=0.4,                    # Low temperature for factual responses
            max_tokens=1024,                    # Maximum response length
            top_p=0.4,                         # Nucleus sampling parameter
            stream=True                         # Enable streaming for real-time display
        )
        # Return streaming response object
        return completion
    except Exception as e:
        # Re-raise exception so app.py can handle it
        raise e
