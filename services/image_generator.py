from diffusers import StableDiffusionPipeline
import torch
import os

# load model once
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32
)
pipe = pipe.to("cpu")  # use "cuda" if GPU available


def generate_image(prompt):
    image = pipe(prompt).images[0]

    file_path = f"static/generated_{abs(hash(prompt))}.png"
    image.save(file_path)

    return "/" + file_path