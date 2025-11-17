from langgraph.graph import StateGraph, START, END
from src.chatbot.state.state import State
from src.chatbot.nodes.basic_chatbot_node import BasicChatbotNode

class GraphBuilder():
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):

        self.basic_chatbot = BasicChatbotNode(self.llm)
        self.graph_builder.add_node("chatbot",self.basic_chatbot.process())
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def setup_graph(self,usecase):
        """
        sets up the graph for the selected usecase
        """
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()
        
        return self.graph_builder.compile()

