from crewai.tools import BaseTool
from config import llm
from helper_tools import text2image, text2speech, image2text, web_search


class RouterTool(BaseTool):
    name: str = "Router"
    description: str = "Analyzes the user's query and determines which specific tool is best suited to handle it. Always routes to the Task Executor agent with the tool name"

    def _run(self, query: str) -> str:
        prompt = f"""
        Based on the Question provided below, determine which tool should be used:
            1. text2image - for generating images from text descriptions
            2. text2speech - for converting text to speech
            3. image2text - for describing images based on text prompts
            4. web_search - for searching current information and answering general questions
            
            Question: {query}
            
            RESPONSE INSTRUCTIONS:
                - Answer with the exact tool name: text2image, text2speech, image2text, or web_search
                - Do not provide any preamble or explanations
                - If the question is about generating an image, return 'text2image'
                - If the question is about converting text to speech, return 'text2speech'
                - If the question is about describing an image, return 'image2text'
                - For all other questions, return 'web_search'

            OUTPUT FORMAT:
                text2image
            """

        response = llm.call(prompt)

        response = response.strip().lower()

        valid_tools = {"text2image", "text2speech", "image2text", "web_search"}
        if response not in valid_tools:
            return "web_search"

        return response


router = RouterTool()


class TaskExecutorTool(BaseTool):
    name: str = "Task Executor"
    description: str = "Executes the task using the specified tool and provides the result."

    def _run(self, router_response: str, query: str, img_url: str = None) -> str:
        try:
            if router_response == "text2image":
                return text2image(query)
            elif router_response == "text2speech":
                return text2speech(query)

            elif router_response == "image2text":
                if not img_url:
                    return "Error: No image URL provided for image2text tool."
                return image2text(img_url, query)
            elif router_response == "web_search":
                return web_search(query)
            else:
                return "Error: Invalid tool name provided. {router_response} is not recognized."

        except Exception as e:
            return f"Error during task execution ({router_response}): {str(e)}"


task_exec = TaskExecutorTool()
