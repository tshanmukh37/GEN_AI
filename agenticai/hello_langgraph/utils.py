from dotenv import load_dotenv
import os
from langchain_core.language_models import BaseChatModel
from langchain.chat_models import init_chat_model
load_dotenv()

def get_default_model() -> BaseChatModel:
    """This method returns the default chat model from google ai studio free tire"""

    model_name ="google_genai:gemini-3.5-flas-lite" 
    model = init_chat_model(model_name=model_name)
    return model