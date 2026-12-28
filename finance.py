from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
from agno.agent import Agent

load_dotenv()
def build_agent():
    return Agent(
        model = Groq(id="qwen/qwen3.8-27b"),
        tools=[
            DuckDuckGoTools(),
            YFinanceTools(),
            ],
        markdown=True,
        add_datetime_to_context=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Use Given tools whenever Possible . Format your response using markdown and use tables to display data where possible."],
        debug_mode=True,
    )

agent = build_agent()

agent.print_response("Share The TATA Stock Price in INR and show the current exchange Rate")

