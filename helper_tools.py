import replicate
from langchain_community.tools.tavily_search import TavilySearchResults


def web_search(query: str) -> str:
    webSearch = TavilySearchResults()

    response = webSearch.invoke({"query": query})

    return response


def text2speech(text: str) -> str:
    try:
        # Function logic here
        output = replicate.run(
            "cjwbw/seamless_communication:668a4fec05a887143e5fe8d45df25ec4c794dd43169b9a11562309b2d45873b0",
            input={
                "task_name": "T2ST (Text to Speech translation)",
                "input_text": text,
                "input_text_language": "English",
                "max_input_audio_length": 60,
                "target_language_text_only": "English",
                "target_language_with_speech": "English"
            }
        )
        return output["audio_output"]
    except Exception as e:
        if "Billing required" in str(e) or "402" in str(e):
            return f"Text-to-speech service requires billing setup. Please visit https://replicate.com/account/billing to set up billing. Error: '{e}'"
        else:
            return f"Error in text-to-speech conversion: {str(e)}"


def text2image(text: str) -> str:
    try:
        # Function logic here
        output = replicate.run(
            "black-forest-labs/flux-kontext-pro",
            input={
                "steps": 28,
                "prompt": text,
                "lora_url": "",
                "control_type": "depth",
                "lora_strength": 1,
                "output_format": "jpg",
                "guidance_scale": 2.5,
                "output_quality": 100,
                "negative_prompt": "low quality, ugly, distorted, artefacts",
                "control_strength": 0.45,
                "depth_preprocessor": "DepthAnything",
                "soft_edge_preprocessor": "HED",
                "image_to_image_strength": 0,
                "return_preprocessed_image": False
            }
        )
        print(output)
        return output
    except Exception as e:
        if "Billing required" in str(e) or "402" in str(e):
            return f"Image generation service requires billing setup. Please visit https://replicate.com/account/billing to set up billing. Error: '{e}'"
        else:
            return f"Error in image generation: {str(e)}"


def image2text(image_url: str, prompt: str) -> str:
    try:
        # Function
        output = replicate.run(
            "adirik/flux-cinestill:216a43b9975de9768114644bbf8cd0cba54a923c6d0f65adceaccfc9383a938f",
            input={
                "image": image_url,
                "top_p": 1,
                "prompt": prompt,
                "max_tokens": 1024,
                "temperature": 0.2
            }
        )
        return "".join(output)
    except Exception as e:
        if "Billing required" in str(e) or "402" in str(e):
            return f"Image analysis service requires billing setup. Please visit https://replicate.com/account/billing to set up billing. Image URL: {image_url}, Error: '{e}'"
        else:
            return f"Error in image analysis: {str(e)}"
