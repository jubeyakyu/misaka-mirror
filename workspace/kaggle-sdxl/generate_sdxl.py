"""SDXLで1枚だけ生成するKaggleバッチ用スクリプト。
モデル: stabilityai/stable-diffusion-xl-base-1.0 (CreativeML Open RAIL++-M)
実行が終わればセッションは自動で終了し、GPUは止まる。
"""
import torch
from diffusers import StableDiffusionXLPipeline

PROMPT = (
    "a gothic girl with long silver hair in a moonlit library, "
    "detailed anime illustration, soft lighting, high quality"
)
NEGATIVE = "low quality, blurry, deformed hands, extra fingers, watermark, text"
SEED = 42

pipe = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True,
).to("cuda")

generator = torch.Generator(device="cuda").manual_seed(SEED)
image = pipe(
    prompt=PROMPT,
    negative_prompt=NEGATIVE,
    width=1024,
    height=1024,
    num_inference_steps=30,
    guidance_scale=7.0,
    generator=generator,
).images[0]

image.save("/kaggle/working/output.png")
print("saved: /kaggle/working/output.png")
