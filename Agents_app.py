
from dotenv import load_dotenv
import os
import requests
import streamlit as st

from langchain_groq import ChatGroq
from langchain.tools import tool
from tavily import TavilyClient
from langchain.agents import create_agent

load_dotenv()

st.set_page_config(
    page_title="City AI Assistant",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ City AI Assistant")
st.caption("Ask me about city weather and the latest news!")

# Check API keys
required_keys = [
    "GROQ_API_KEY",
    "OPENWEATHER_API_KEY",
    "TAVILY_API_KEY"
]

missing_keys = [
    key for key in required_keys
    if not os.getenv(key)
]

if missing_keys:
    st.error(
        "Missing API keys: " + ", ".join(missing_keys)
    )
    st.stop()


# -------------------------
# Weather Tool
# -------------------------

@tool
def get_weather(city: str) -> str:
    """Get current weather of a city in India."""

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = "https://api.openweathermap.org/data/2.5/weather"

    response = requests.get(
        url,
        params={
            "q": f"{city},IN",
            "appid": api_key,
            "units": "metric"
        },
        timeout=15
    )

    data = response.json()

    if str(data.get("cod")) != "200":
        return f"Weather error: {data.get('message')}"

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"Weather in {city}: {desc}, {temp}°C"


# -------------------------
# News Tool
# -------------------------

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

@tool
def get_news(city: str) -> str:
    """Get latest news about a city."""

    response = tavily_client.search(
        query=f"latest news in {city}",
        search_depth="basic",
        max_results=3
    )

    results = response.get("results", [])

    if not results:
        return f"No news found for {city}"

    news_list = []

    for item in results:
        title = item.get("title", "No title")
        url = item.get("url", "")
        content = item.get("content", "")

        news_list.append(
            f"Title: {title}\n"
            f"URL: {url}\n"
            f"Summary: {content[:200]}"
        )

    return "\n\n".join(news_list)


# -------------------------
# LLM and Agent
# -------------------------

@st.cache_resource
def create_city_agent():

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    agent = create_agent(
        llm,
        tools=[get_weather, get_news],
        system_prompt=(
            "You are a helpful city assistant. "
            "Use the weather tool for weather questions. "
            "Use the news tool for latest news questions. "
            "Give clear and concise answers."
        )
    )

    return agent


agent = create_city_agent()


# -------------------------
# Chat History
# -------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -------------------------
# User Input
# -------------------------

user_input = st.chat_input(
    "Ask about weather or news..."
)

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                result = agent.invoke({
                    "messages": [
                        {
                            "role": "user",
                            "content": user_input
                        }
                    ]
                })

                answer = result["messages"][-1].content

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")


# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.title("About")
st.sidebar.write(
    "This AI Agent uses Groq, Tavily "
    "and OpenWeatherMap."
)
