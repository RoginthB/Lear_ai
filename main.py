from langchain.agents import create_agent
import os
from dotenv import load_dotenv

load_dotenv()   
agent = create_agent(
    model="google_genai:gemini-2.5-flash",
    tools=[]
)

result=agent.invoke(   
    {"messages":[{"role":"user","content":"What is ai?"}]}
)

print(result)