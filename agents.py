from crewai import Agent
from agentic_tools import router, task_exec
from config import llm

# Router agent

Router_Agent = Agent(
    role="Task Router",
    goal="Analyze the user's query and determine which specific tool is best suited to handle it.",

    backstory="You are an expert task router that analyzes user questions and determines the most appropriate tool to use."
    "You always route to the Task Executor agent with the specific tool name that should be used."
    "Available tools: text2image (for generating images from text), text2speech (for converting text to speech), "
    "image2text (for describing images), and web_search (for searching current information)."
    "You do not execute any tools yourself - you only determine which tool should be used and pass that information to the Task Executor.",

    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[router]
)

# Task Executor Agent
Task_Executor_Agent = Agent(
    role="Task Executor",
    goal="Execute the specific tool requested by the Task Router to complete the user's request",
    backstory=
    "You are a specialized task executor that receives tool instructions from the Task Router."
    "You take the tool name provided by the router and execute the corresponding tool with the user's question."
    "You handle text2image, text2speech, image2text, and web_search operations."
    "You focus solely on executing the requested tool and providing the results without additional explanations.",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[task_exec],
)

# writer agent
Writer_Agent = Agent(
    role="Content Writer",
    goal="Generate high-quality written content based on user prompts.",
    backstory="You are a skilled content writer who creates engaging and informative articles, blog posts, and other written materials."
    "You focus on clarity, coherence, and creativity to produce content that meets the user's needs.",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[],
)