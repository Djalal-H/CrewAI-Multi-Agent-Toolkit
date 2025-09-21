import gradio as gr
import sys
import os
from crewai import Crew, Process
from agents import Router_Agent, Task_Executor_Agent, Writer_Agent
from tasks import router_task, retriever_task, writing_task
import traceback


class AgenticToolsSystem:
    def __init__(self):
        self.crew = None
        self.initialize_crew()
    
    def initialize_crew(self):
        """Initialize the CrewAI crew."""
        try:
            self.crew = Crew(
                agents=[Router_Agent, Task_Executor_Agent, Writer_Agent],
                tasks=[router_task, retriever_task, writing_task],
                process=Process.sequential,
                verbose=True,
                memory=False,
                embedder={
                    "provider": "huggingface",
                    "config": {
                        "model": "BAAI/bge-small-en-v1.5"  
                    }
                }
            )
            return "✅ Crew initialized successfully!"
        except Exception as e:
            error_msg = f"❌ Error creating crew: {str(e)}"
            print(error_msg)
            return error_msg
    
    def process_query(self, query: str, image_url=None, progress=gr.Progress()):
        """Process user query through the crew workflow."""
        if not query or not query.strip():
            return "❌ Please enter a valid query."
        
        if not self.crew:
            return "❌ Crew not initialized. Please restart the application."
        
        try:
            progress(0.1, desc="Preparing workflow...")
            
            # Clean up inputs
            query = query.strip()
            image_url = image_url.strip() if image_url else ""
            
            progress(0.3, desc="Starting crew workflow...")
            
            # Prepare inputs for the crew
            inputs = {
                "query": query,
                "image_url": image_url
            }
            
            progress(0.5, desc="Executing tasks...")
            
            # Execute the crew workflow
            result = self.crew.kickoff(inputs=inputs)
            
            progress(1.0, desc="Complete!")
            
            if result:
                return f"✅ **Result:**\n\n{result}"
            else:
                return "❌ No result generated from the workflow."
                
        except Exception as e:
            error_msg = f"❌ Error during workflow execution:\n\n{str(e)}\n\n**Traceback:**\n{traceback.format_exc()}"
            print(error_msg)
            return error_msg


# Initialize the system
system = AgenticToolsSystem()


def create_interface():
    """Create the Gradio interface."""
    
    # Custom CSS for better styling
    css = """
    .banner {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .capabilities {
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #007bff;
        margin: 10px 0;
    }
    .result-box {
        border: 1px solid #ddd;
        border-radius: 8px;
        padding: 15px;
        background: #f9f9f9;
        margin-top: 10px;
    }
    """
    
    with gr.Blocks(css=css, title="Agentic Tools System", theme=gr.themes.Soft()) as interface:
        
        # Header
        gr.HTML("""
        <div class="banner">
            <h1>🤖 AGENTIC TOOLS SYSTEM</h1>
            <p>Powered by CrewAI - Multi-Agent Workflow System</p>
        </div>
        """)
        
        # Capabilities info
        gr.HTML("""
        <div class="capabilities">
            <h3>🚀 Available Capabilities:</h3>
            <ul>
                <li>📸 <strong>Text to Image Generation</strong> - Create images from text descriptions</li>
                <li>🔊 <strong>Text to Speech Conversion</strong> - Convert text to audio</li>
                <li>🖼️ <strong>Image Analysis & Description</strong> - Analyze and describe images</li>
                <li>🔍 <strong>Web Search & Information Retrieval</strong> - Search and retrieve information</li>
            </ul>
        </div>
        """)
        
        with gr.Row():
            with gr.Column(scale=2):
                # Input section
                with gr.Group():
                    gr.Markdown("### 📝 Input Your Query")
                    query_input = gr.Textbox(
                        label="Query",
                        placeholder="Enter your request here... (e.g., 'Generate an image of a sunset', 'Search for latest AI news', 'Describe this image')",
                        lines=3,
                        max_lines=5
                    )
                    
                    image_url_input = gr.Textbox(
                        label="Image URL (Optional)",
                        placeholder="Provide image URL if you want to analyze an image...",
                        lines=1
                    )
                    
                    with gr.Row():
                        submit_btn = gr.Button("🚀 Process Query", variant="primary", size="lg")
                        clear_btn = gr.Button("🗑️ Clear", variant="secondary")
            
            with gr.Column(scale=1):
                # Quick examples
                gr.Markdown("### 💡 Quick Examples")
                examples = [
                    "Generate an image of a futuristic city",
                    "Convert this text to speech: Hello world",
                    "Search for the latest news about artificial intelligence",
                    "Describe the image at the provided URL"
                ]
                
                for example in examples:
                    gr.Button(example, variant="outline", size="sm").click(
                        lambda x=example: x, 
                        outputs=query_input
                    )
        
        # Output section
        with gr.Group():
            gr.Markdown("### 📋 Results")
            output_display = gr.Markdown(
                value="Ready to process your queries! Enter a query above and click 'Process Query'.",
                label="Output"
            )
            
        
        # Status section
        with gr.Group():
            gr.Markdown("### 📊 System Status")
            status_display = gr.Markdown(
                value=system.initialize_crew(),
                label="Status"
            )
        
        # Event handlers
        def process_and_update(query, image_url):
            if not query or not query.strip():
                return "❌ Please enter a valid query."
            
            result = system.process_query(query, image_url)
            return result
        
        def clear_inputs():
            return "", "", "Ready to process your queries! Enter a query above and click 'Process Query'."
        
        # Button events
        submit_btn.click(
            fn=process_and_update,
            inputs=[query_input, image_url_input],
            outputs=output_display,
            show_progress=True
        )
        
        clear_btn.click(
            fn=clear_inputs,
            outputs=[query_input, image_url_input, output_display]
        )
        
        # Enter key handler
        query_input.submit(
            fn=process_and_update,
            inputs=[query_input, image_url_input],
            outputs=output_display,
            show_progress=True
        )
        
        # Footer
        gr.HTML("""
        <div style="text-align: center; margin-top: 30px; padding: 20px; border-top: 1px solid #eee;">
            <p><em>🤖 Agentic Tools System - Transforming queries into actions through intelligent agents</em></p>
        </div>
        """)
    
    return interface


def main():
    """Main function to launch the Gradio interface."""
    try:
        print("🚀 Starting Gradio Agentic Tools System...")
        
        # Create and launch the interface
        interface = create_interface()
        
        # Launch with configuration
        interface.launch(
            server_name="0.0.0.0",  # Allow access from any IP
            server_port=7860,       # Default Gradio port
            share=False,            # Set to True if you want a public link
            debug=False,            # Set to True for debugging
            show_error=True,        # Show detailed error messages
            quiet=False             # Set to True to reduce console output
        )
        
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user.")
    except Exception as e:
        print(f"❌ Critical error: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        sys.exit(1)


if __name__ == "__main__":
    main()