from langchain.chat_models import init_chat_model 
from dotenv import load_dotenv
import os
load_dotenv()



llm= init_chat_model(model="google_genai:gemini-3.1-flash-lite")

model_name = os.getenv("MODEL_PROVIDER")
model = init_chat_model(model=f"{model_name}:{os.getenv('MODEL_NAME')}")

response = model.invoke("What is captial of france")
print(response.text)