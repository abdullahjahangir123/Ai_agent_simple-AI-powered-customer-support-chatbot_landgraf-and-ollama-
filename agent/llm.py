import ollama

MODEL = "phi3"   # tumhara downloaded model

def chat(prompt):
    res = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return res["message"]["content"]