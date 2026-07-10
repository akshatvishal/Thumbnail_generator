import base64
import openai import AsyncOpenAI

from config import OPENAI_API_KEY

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

async def generate_thumbnail(prompt: str, style_prompt:str, headshot_url:str) -> bytes:
    """use the Responses api with gpt-image-2 as a built-in imgae_generation tool.
       pass the headshot url directly as an input-image.
       returns raw png bytes"""
    
    full_prompt=(
        f"{style_prompt}\n\n"
        f"User request: {prompt}\n\n"
        "IMPORTANT: The image should be a thumbnail which MUST prominently feature the person with a headshot of the person in the provided image. "
        "shown in the provided reference headshot photo. keep their likeness accurate."
    )

    response = client.responses.create(
        model="gpt-5.5",
        tools=[{"type": "image_generation", "model": "gpt-image-2","size":"15361x1024", "quality":"high", "output_format":"png"}],
        input=[
            {
                "role": "user",
                "content":[
                    {"type": "text", "text": full_prompt},
                    {"type": "input_image", "image_url": headshot_url}
                ]
            }
        ],
    )

    for item in response.output:
        if item.type == "image_generation_call" and item.result:
            return base64.b64decode(item.result)

    raise RuntimeError("No image generated in the response.")