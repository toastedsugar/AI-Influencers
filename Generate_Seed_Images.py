import Seed_Prompt

 # 15-20 different scenarios to generate seed images
variations = [
    "front view, neutral expression, studio lighting",
    "3/4 view, slight smile, natural light",
    "side profile, looking away, soft light",
    "looking up, happy expression, bright light",
    "close-up portrait, serious, dramatic light",
]

# Use IP adapter to train each base seed using each variation
for variation in variations:
        image = replicate.run(
            "zsxkib/instant-id",
            input={
                "image": seed_ref,  # Use seed as reference
                "prompt": f"photo of person, {variation}",
                "ip_adapter_scale": 0.7,  # Not too strong
                "num_outputs": 1
            }
        )
        expanded_dataset.append(image)
