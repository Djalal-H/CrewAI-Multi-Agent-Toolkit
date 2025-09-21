# CrewAI Multi-Agent Multimodal Toolkit 

> A smart multi-agent system powered by CrewAI that automatically routes your requests to the right AI tool through an intuitive web interface.

## Powered By

- **CrewAI Framework** - Multi-agent orchestration
- **Llama 3.3 70B Versatile** - Advanced language model via Groq
- **Groq Inference** - Lightning-fast AI processing
- **Replicate** - Run AI with an API
- **Tavily** - Real‑time search engine for AI agents
- **Gradio** - Clean web interface

## Available Capabilities

* **Text to Image Generation** - Create images from text descriptions
* **Text to Speech Conversion** - Convert text to audio
* **Image Analysis & Description** - Analyze and describe images
* **Web Search & Information Retrieval** - Search and retrieve information

## How It Works

The system uses **three intelligent agents** working together:

### 1. Router Agent
- Analyzes your query to understand what you want
- Decides which tool is best for your request
- Routes your query to the appropriate specialist

### 2. Task Executor Agent  
- Receives the router's decision
- Executes the specific AI tool (image generation, speech, etc.)
- Handles all the technical work behind the scenes

### 3. Writer Agent
- Takes the raw results from the executor
- Formats everything into a clear, user-friendly response
- Presents the final output in an organized way


## Quick Start

1. **Install dependencies**
```bash
pip install -r requirements.txt
```

2. **Set up your API keys**
```bash
export GROQ_API_KEY="your_groq_key_here"
export REPLICATE_API_TOKEN="your_replicate_token_here"
export TAVILY_API_KEY="your_tavila_key_here"
```

3. **Run the application**
```bash
python main.py
```

4. **Open your browser** to `http://localhost:7860`

## Example Usage

Simply type natural language requests:

- *"Generate an image of a sunset over mountains"*
- *"Convert this text to speech: Welcome to our AI toolkit"*
- *"Describe what's in this image: [paste image URL]"*
- *"Search for the latest news about artificial intelligence"*

The system automatically figures out which tool to use and gives you the result!

## Configuration

The system uses **Llama 3.3 70B** through **Groq's fast inference API** for intelligent decision-making. Update `config.py`:

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.1,
    groq_api_key="your_groq_api_key"
)
```

## Project Structure

```
├── app.py              # Gradio web interface
├── main.py             # Command line interface  
├── agents.py           # Three CrewAI agents
├── tasks.py            # Agent task definitions
├── agentic_tools.py    # Router and executor tools
├── helper_tools.py     # Core AI functions
├── config.py           # Groq/Llama configuration
└── requirements.txt    # Dependencies
```

## Why This Approach?

**Traditional Way**: You decide which AI tool to use, learn different interfaces, handle errors

**Our Way**: Just describe what you want - the AI agents handle everything automatically

The **Router Agent** acts like a smart receptionist, the **Task Executor** is your specialist worker, and the **Writer Agent** is your personal assistant formatting the results.

## Tech Stack

- **Multi-Agent Framework**: CrewAI
- **Language Model**: Llama 3.3 70B Versatile
- **Fast Inference**: Groq API
- **Web Interface**: Gradio
- **Image Generation**: Replicate/Stability AI

## Getting Started

1. Clone the repository
2. Install requirements: `pip install -r requirements.txt`
3. Add your Groq and Replicate API keys
4. Run: `python app.py`
5. Open browser to localhost:7860
6. Start asking questions!

## Support

- **Issues**: GitHub Issues
- **Questions**: Create a discussion

---

**Built with CrewAI + Llama 3.3 70B + Groq for intelligent, fast AI task routing**