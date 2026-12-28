from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.team import Team
load_dotenv()

# Single Agents hit limits Fast. Context Windows fill up , decision-making gets muddy ,debuging becomes impossible 
# 1. Specialization 2. Parallel Processing 3. Maintainablity 4. Scalablity

eng_agent = Agent(name="English Agent" , role="You answer questions in English")
chi_agent = Agent(name= "Chinese Agent", role="You answer questions in Chinese")
hindi_agent = Agent(name="Hindi Agent", role="You answer the Question in Hindi")

Team_Leader = Team(
    name="Answer & Translation Team",
    members=[eng_agent,chi_agent,hindi_agent],
    model = Groq(id="qwen/qwen3.8-27b"),
    markdown=True,
    show_members_responses=True,
    instructions="""All member agents must respond to answer the query in their specific Language. 
                    Don't call just one agent.
                    Output the response of all agents.
                 """
)

Team_Leader.print_response("What is the Capital of India?")