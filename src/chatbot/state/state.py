from typing_extensions import TypedDict
from typing import Annotated, List
from langgraph.graph.message import add_messages

class State(TypedDict):
    """
    It represents the structure of the graph state
    """
    messages: Annotated[List, add_messages]