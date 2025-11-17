from src.chatbot.ui.streamlitui.loadui import LoadStreamlitUi
import streamlit as st 
from src.chatbot.LLMS.groq_llm import GroqLLM
from src.chatbot.graph.graph import GraphBuilder
from src.chatbot.ui.streamlitui.display_result import DisplayResultStreamlit

def load_langgraph_agenticai_app():
    """"
    ergergh
    """

    ui = LoadStreamlitUi()
    user_input = ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from the UI")
        return
    
    user_message = st.text_input("Enter your message")

    if user_message:
        try:
            #configure the LLM
            llm_config = GroqLLM(user_controls_input=user_input)
            model = llm_config.get_groq_model()

            if not model:
                st.error("LLM Model cound not be initialised")
                return
            
            #initailise and setup the graph based on use case
            usecase = user_input.get("selected_usecase")

            if not usecase:
                st.error("No usecase selected")
                return
            
            #graph builder =
            graph_builder  = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultStreamlit(usecase,graph,user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: Graph setup failed : {e}")
                return
            
        except Exception as e:
            st.error(f"Error: Graph builder setup failed - {e}")
            return


     
