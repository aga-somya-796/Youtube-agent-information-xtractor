from agno.agent import Agent

from agno.models.groq import Groq

from dotenv import load_dotenv

from agno.tools.duckduckgo import DuckDuckGoTools

load_dotenv()
def build_Agent():
    return Agent(
        model = Groq(id="qwen/qwen3.8-27b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        instructions="You are a geopolitics Expert ",
        add_datetime_to_context=True
    )

Groq_Agent = build_Agent()

Groq_Agent.print_response("what is the Current Status of Iran War ?")