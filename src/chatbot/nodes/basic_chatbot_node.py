from src.chatbot.state.state import State

class BasicChatbotNode():
    """
        Basic chatbot node takes the input messsgae and calls the llm and returm output to state
    """
    def __init__(self, model):
        self.llm = model

    def process(self, state:State)-> dict:
        return {"messages": [self.llm.invoke(state["messages"])]}
        