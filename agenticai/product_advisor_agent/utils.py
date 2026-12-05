from langchain.chat_models import BaseChatModel,init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
load_dotenv

def get_model(name:str, **args:dict= None) ->BaseChatModel
    return init_chat_model(
        model = model ,
        **args
    )

def get_model_from_gcp() ->BaseChatModel:
    return init_chat_model(
        model= os.getenv('MODEL_NAME'),
        model_provider="google-genai",
        project=os.getenv('PROJECT_ID')
    )

if __name__ == "__main__":

    llm=get_model(
        model= os.getenv('MODEL_NAME'),
        model_provider="google-genai",
        project=os.getenv('PROJECT_ID')
    )
