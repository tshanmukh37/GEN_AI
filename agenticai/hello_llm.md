**hello\_llm**







HELLO\_LLM – Project Setup Documentation

Copy these lines directly into your README.md or documentation file.



mkdir HELLO\_LLM



uv init   	Creates a new Python project with pyproject.toml.



uv python pin 3.14	Specifies the Python version for the project.



uv venv	Creates a virtual environment named .venv.



&#x20;   .venv/	Stores the project's isolated Python packages and dependencies.



&#x20;   .env	Stores actual API keys and secret environment variables.



&#x20;   .env.example	Contains sample environment variable names without actual API keys.



.python-version	Specifies which Python version the project should use.



uv add python-dotenv	Installs the package required to load environment variables from .env.



uv add langchain	Installs the LangChain library.



uv add langchain-openai	  Installs the LangChain integration for OpenAI models.



uv add langchain-google-genai	Installs the LangChain integration for Google Gemini models.



&#x20;  load\_dotenv()	Loads environment variables from the .env file into the application.



&#x20;  os.getenv()	Retrieves the value of an environment variable.



main.py	   Contains the main Python application code.



model\_interaction.py	Contains the code responsible for interacting with the LLM model.



pyproject.toml	Stores project information and required package dependencies.



uv.lock	   Stores the exact resolved package versions for reproducible installations.



README.md	Contains project documentation and setup instructions.



.gitignore	Prevents sensitive files and unnecessary folders from being uploaded to Git.



uv run main.py	Runs the main Python application using the project's environment.









Types of messages in LangChain



LangChain mainly uses these message types:

Message	Meaning	Purpose



**SystemMessage**	Instructions to AI	Defines AI behaviour.



**HumanMessage**	User message	Contains user input.



**AIMessage**	AI response	Contains the model's answer.



**ToolMessage**	Tool response	Contains the result returned by a tool.



**ChatMessage**	Custom role message	Allows a custom speaker role.







&#x20;**Anatomy of a Good Prompt**



**Component**	Explanation (Single Line)



**Role**	Defines the role or personality the AI should act as.



**Context**	Provides background information to the AI.



**Task / Instruction**	Specifies what the AI needs to perform.



**Constraints**	Defines rules, limitations, and requirements.



**Output** **Format**	Specifies how the AI should present the response.







**from langchain.chat\_models import init\_chat\_model**



**model = init\_chat\_model(**

&#x20;   **model="google\_genai:gemini-3.1-flash-lite"**

**)**



**response = model.invoke(**

&#x20;   **"what is the capital of france?"**

**)**



**response.pretty\_print()**







**init\_chat\_model()------	Initializes a chat model from the specified provider.**

**google\_genai:------	  Specifies Google Gemini as the model provider.**

**gemini-3.1-flash-lite----	Specifies the Gemini model to use.**

**response.pretty\_print()	-----Displays the AI message in a readable format.**











**Memory by Scope**



Current session = Remembers the current conversation.=>  short term 



Across sessions = Remembers information between conversations. => long term



Scratchpad = Remembers information needed while completing the current task. =>todo\_list















