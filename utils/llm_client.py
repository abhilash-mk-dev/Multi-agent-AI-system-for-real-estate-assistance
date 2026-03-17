import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import json
import re

MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"

device = "cuda" if torch.cuda.is_available() else "cpu"

print(f"Loading model on {device}...")

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# Load model
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
    device_map="auto"
)

model.eval()


def call_llm(system_prompt, user_prompt, temperature=0.0):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    # Step 1: Create formatted chat string
    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    # Step 2: Tokenize properly
    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    ).to(device)

    input_ids = inputs["input_ids"]

    with torch.no_grad():
        outputs = model.generate(
            input_ids=input_ids,
            max_new_tokens=256,
            do_sample=False
        )

    # Step 3: Slice generated tokens properly
    generated_tokens = outputs[0][input_ids.shape[-1]:]

    response = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    )

    return response.strip()


def extract_json_from_text(text: str):
    """
    Robust JSON extraction for open-source models.
    """

    # First attempt
    try:
        return json.loads(text)
    except:
        pass

    # Extract JSON block if wrapped in extra text
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            pass

    return None