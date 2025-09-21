from crewai import Task
from agents import Router_Agent, Task_Executor_Agent, Writer_Agent

# Define the task that uses both agents
router_task = Task(
    description="Analyze the user query '{query}' and determine which specific tool should be used. "
    "Available tools and their use cases: "
    "- text2image: for generating images from text descriptions "
    "- text2speech: for converting text to speech "
    "- image2text: for describing images based on text prompts "
    "- web_search: for searching current information and answering general questions "
    "Return the exact tool name that should be used.",
    expected_output="Tool name: text2image, text2speech, image2text, or web_search",
    agent=Router_Agent,
)

retriever_task = Task(
    description=("Execute the specific tool requested by the Task Router. "
                 "Use the tool name provided by the router to perform the appropriate action: "
                 "- text2image: Generate an image using the text2image tool with the query as prompt "
                 "- text2speech: Convert the query text to speech using the text2speech tool "
                 "- image2text: Describe the image using the image2text tool with the provided image URL and query "
                 "- web_search: Search the web using the web_search tool with the qeury "
                 "Query: {query}, Image URL: {image_url}"),
    expected_output=(
        "The result of executing the specific tool requested by the Task Router."),
    agent=Task_Executor_Agent,
    context=[router_task],
)

writing_task = Task(
    description="Generate high-quality written content based on the user's request: {query}. "
                "If the request involves generating an image, converting text to speech, describing an image, "
                "or searching the web, provide a brief summary of the results obtained from those tools. "
                "Focus on clarity, coherence, and creativity to produce content that meets the user's needs.",
    expected_output="A Markdown well-written response or content based on the user's request.",
    agent=Writer_Agent,
    context=[retriever_task],
)
