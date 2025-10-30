from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

llm=ChatGoogleGenerativeAI(
    api_key="AIzaSyA8WBluBZqY2e0u4R-P9YAOO7EqWOn5Fj8",
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2
)

def get_weather(city: str) -> str:
    """get weather for a given city."""
    return f"its always sunny in {city}"

agent=create_react_agent(
    model=llm,
    tools=[get_weather],
    prompt="you are a helpful assistant"
)

response=agent.invoke(
    {"messages": [{"role":"user" , "content":"whats the weather in RYk."}]}
)

response