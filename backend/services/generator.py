import aysncio
import logging

from sqlmodel import Session,select
from database import engine
from models import Job,Thumbnail
from services.openai_service import generate_thumbnail
from services.imagekit_service import upload_file

logger = logging.getLogger(__name__)

STYLES ={
    "bold_dramatic":("create a bold and dramatic thumbnail with high contrast and vibrant colors, emphasizing the subject's features and expressions.","cinematic lighting, dramatic shadows, intense color grading","the person's face should be the focal point, with a strong sense of depth and emotion"),
    "clean_minimalist":("create a clean and minimalist thumbnail with a focus on simplicity and clarity, using a limited color palette and negative space.","soft lighting, subtle gradients, minimalistic design elements","the person's face should be clearly visible and well-lit, with a sense of calm and elegance"),
    "vibrant_energetic":("create a vibrant and energetic thumbnail with bright colors and dynamic composition, conveying a sense of excitement and movement.","high saturation, dynamic angles, energetic color schemes","the person's face should be expressive and lively, capturing their energy and enthusiasm"),
}

STYLE_ORDER = {
    "bold_dramatic",
    "clean_minimalist",
    "vibrant_energetic"
}


async def generate_single_thumbnail(thumbnail_id:str, prompt:str, headshot_url:str):
    with Session(engine) as session:
        thumb = session.get(Thumbnail, thumbnail_id)
        thumb.status = "generating"
        style_name = thumb.style_name
        session.add(thumb)
        session.commit()

    style_prompt= STYLES[style_name]
    try:
        image_byte = await generate_thumbnail(prompt, style_prompt, headshot_url)
        with Session(engine) as session:
            thumb = session.get(Thumbnail, thumbnail_id)
            thumb.status = "uploading"
            job_id = thumb.job_id
        url=upload_file(
            file_bytes=image_byte,
            file_name=f"{thumbnail_id}.png",
            folder=f"thumbnails/{job_id}",
            content_type="image/png"
        )
        with Session(engine) as session:
            thumb = session.get(Thumbnail, thumbnail_id)
            thumb.imagekit_url = url
            thumb.status = "uploaded"
            session.add(thumb)
            session.commit()
        logger.info(f"Thumbnail {thumbnail_id} generated and uploaded successfully.")

    except Exception as e:
        logger.error(f"Error generating thumbnail {thumbnail_id}: {e}")
        with Session(engine) as session:
            thumb = session.get(Thumbnail, thumbnail_id)
            thumb.status = "failed"
            thumb.error_message = str(e)[:500]
            session.add(thumb)
            session.commit()