
from langchain.tools import tool
from langchain.messages import AIMessage, SystemMessage, HumanMessage
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from utils import get_default_model
import time


# 1. Define tools
@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    time.sleep(1)
    return f"Weather in {city} is sunny today"


@tool
def get_capital(country: str) -> str:
    """Get the capital city of a country."""
    time.sleep(1)
    return f"The capital of {country} is Paris"


@tool
def get_currency(country: str) -> str:
    """Get the currency of a country."""
    time.sleep(1)
    return f"The currency of {country} is Euros"


tools = [get_weather, get_capital, get_currency]


# 2. Initialize LLM
llm = get_default_model()


# 3. Bind tools to LLM
llm_with_tools = llm.bind_tools(tools)


# 4. Define chat node
def chat(state: MessagesState) -> MessagesState:
    time.sleep(1)

    response = llm_with_tools.invoke(state["messages"])

    return {"messages": [response]}


# 5. Create ToolNode
tool_node = ToolNode(tools)


# 6. Create StateGraph
graph_state = StateGraph(MessagesState)


# 7. Add nodes
graph_state.add_node("chat", chat)
graph_state.add_node("tools", tool_node)


# 8. Define edges
graph_state.add_edge(START, "chat")

graph_state.add_conditional_edges(
    "chat",
    tools_condition
)

graph_state.add_edge("tools", "chat")


# 9. Compile graph
graph = graph_state.compile()


# 10. Execute graph
if __name__ == "__main__":
    result = graph.invoke({
        "messages": [
            HumanMessage(
                content="What is the capital of France and how is the weather there?"
            )
        ]
    })

    print(result["messages"][-1].content)
