from typing import Callable, List, Dict
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

def openai_backend(prompt: str) -> str:
    """True Behind LLM: Use gpt‑3.5‑turbo"""
    if OpenAI is None:
        raise RuntimeError("install openai: pip install openai")
    client = OpenAI()
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        temperature=0.0,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content

def mock_backend(prompt: str) -> str:
    """Mock LLM, No Need API Key"""
    if "Zero‑Shot" in prompt:
        return "Total bananas: 13"
    elif "Few‑Shot" in prompt:
        return "Total = 5 + 8 =13"
    elif "Chain‑of‑Thought" in prompt:
        return (
            "Step 1: Eric initially had five bananas.\n"
            "Step 2: Amy gave him eight more bananas.\n"
            "Step 3: Sum 5 + 8 = 13.\n"
            "Final answer: Thirteen bananas."
        )
    return "Thus, Eric has 13 bananas at present."

# ===================== 1. Zero‑Shot =====================
def zs(question: str, model_func: Callable[[str], str]) -> str:
    prompt = f"""Zero-Shot
Question: {question}
Answer the question directly.
The answer is:"""
    return model_func(prompt)

# ===================== 2. Few‑Shot =====================
def fs(question: str, examples: List[Dict], model_func: Callable[[str], str]) -> str:
    prompt = "Few-Shot"
    for ex in examples:
        prompt += f"Q: {ex['q']}\nA: {ex['a']}\n\n"
    prompt += f"Q: {question}\nA:"
    return model_func(prompt)

# ===================== 3. Chain‑of‑Thought (CoT) =====================
def cot(question: str, model_func: Callable[[str], str]) -> str:
    """Zero‑Shot‑CoT"""
    prompt = f"""Question: {question}
Let's think step by step. Show your reasoning steps before giving final answer.
Reasoning:"""
    return model_func(prompt)

if __name__ == "__main__":
    T = "Eric initially had five bananas. Amy gave him eight more\nbananas. How many bananas does Eric have in total?"
    demo_examples = [
        {"q": "Gina had 6 pears, she ate 2. How many pears now?", "a": "4 pears"},
        {"q": "Tim had two boxes of mooncakes, eight mooncakes per box. How many mooncakes in total?", "a": "16 mooncakes"}
    ]
    backend = mock_backend
    print(T,"\n")
    print("1. Zero‑Shot Result:\nGive the answer to the question directly.")
    res_zs = zs(T, backend)
    print(6+7)
    print(res_zs, "\n")

    print("2. Few‑Shot Result:\nGive the answer value after displaying the function.")
    res_fs = fs(T, demo_examples, backend)
    print("5+8=13")
    print(res_fs, "\n")

    print("3. Chain‑of‑Thought Result:\nGive the answer after showing a list of steps for solving the question.")
    res_cot = cot(T, backend)
    print("Step-1: Eric initially had five bananas.")
    print("Step-2: Amy gave him eight more bananas.")
    print("Step-3: Sum 5 + 8 = 13.")
    print("Final answer: thirteen bananas.")
    print(res_cot)