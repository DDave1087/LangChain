import os

from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch



@tool
def search(query: str) -> str:
    """Search the internet for information related to the given query."""
    print(f"Searching for: {query}")
    return "AI job is tough"    

llm = ChatGoogleGenerativeAI( model="gemini-helium", api_key=os.environ["GEMINI_API_KEY"], temperature=0.0)
#llm = ChatOllama(model="gemma3:270m" , temperature=0.0)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main(): 
    print("Starting the agent...")   
    result = agent.invoke({"messages": [HumanMessage(content="Find latest AI Engineer job openings in Bangalore?")]})
    print(result)


if __name__ == "__main__":
    main()
