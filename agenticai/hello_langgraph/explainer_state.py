
from langgraph.graph import StateGraph
from langgraph.graph import START, END

from typing import Annotated, TypedDict
import operator
import time


class OperationState(TypedDict):
    a: int
    b: int
    result: Annotated[list[int], operator.add]


# Node functions (outside the class)
def add(state: OperationState) -> OperationState:
    time.sleep(2)
    return {
        "result": [state['a'] + state['b']]
    }


def multiply(state: OperationState) -> OperationState:
    time.sleep(2)  # Simulating a delay for the operation
    return {
        "result": [state['a'] * state['b']]
    }

def subtract(state: OperationState) -> OperationState:
    time.sleep(2) # Simulating a delay for the operation
    return {
        "result": [state['a'] - state['b']]
    }


state_graph = StateGraph(OperationState)

# Defining nodes

state_graph.add_node("add", add)
state_graph.add_node("multiply", multiply)
state_graph.add_node("subtract", subtract)

# Defining edges for direction 

state_graph.add_edge(START, "add")
state_graph.add_edge(START, "multiply")
state_graph.add_edge(START, "subtract")
state_graph.add_edge("add", END)
state_graph.add_edge("multiply", END)
state_graph.add_edge("subtract", END)


# Compile the graph

graph = state_graph.compile()

if __name__ == "__main__":
    result = graph.invoke(OperationState(a=5, b=3))
    print(result)
