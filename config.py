import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from crewai import LLM


#load env variables

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
REPLICATE_API_KEY = os.getenv("REPLICATE_API_TOKEN")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


#initialize LLM

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
)

print("Config loaded successfully.\n")
print(f'LLM Model: {llm.model}')