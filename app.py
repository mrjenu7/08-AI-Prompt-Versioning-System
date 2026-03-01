import json
from datetime import datetime

PROMPT_FILE = "prompts.json"

def load_prompts():
    try:
        with open(PROMPT_FILE, "r") as file:
            return json.load(file)
    except:
        return []

def save_prompt(prompt):
    prompts = load_prompts()

    version = len(prompts) + 1

    prompts.append({
        "version": version,
        "prompt": prompt,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(PROMPT_FILE, "w") as file:
        json.dump(prompts, file, indent=4)

    return version

def simulate_ai(prompt):
    return f"Response for prompt v{len(load_prompts())}: {prompt}"

while True:
    user_prompt = input("Enter prompt: ")

    if user_prompt.lower() == "exit":
        break

    version = save_prompt(user_prompt)

    response = simulate_ai(user_prompt)

    print(f"Saved as version: {version}")
    print("AI:", response)