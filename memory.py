from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

# My fav. colour is blue .
# Suggest me some cars in the range of 10-20 lakh

# Memory is not equal to Session History. Memory stores learned user facts
# Session history stores conversation messages for continuity

load_dotenv()

db = SqliteDb(db_file="agno.db")

def build_Agent():
    return Agent(
        db=db,
        model=Groq(id="qwen/qwen3.8-27b"),
        markdown=True,
        # instructions="You are a geopolitics Expert ",
        # add_datetime_to_context=True
        add_history_to_context=True,
        enable_agentic_memory=True,
    )

# update_memory_on_Run = True (1 option for long term memory)

# Agentic Memory => enable_agentic_memory = True  # Agentic full control when to create, update, delete
Groq_Agent = build_Agent()
user_id = "agarwal785@gmail.com"

Groq_Agent.print_response("HEY, I AM SOMYA AGARWAL & I AM DATA SCIENCE STUDENT",user_id=user_id)

Groq_Agent.print_response("who am I ?",user_id=user_id)

memories = Groq_Agent.get_user_memories(user_id=user_id)

print("Memory:- ")
pprint(memories)