from typing import Callable, List, Dict
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


def llm_api_backend(prompt: str) -> str:
    """
    Real LLM backend using gpt‑3.5‑turbo.
    Requirement: pip install openai and set OPENAI_API_KEY environment variable.
    """
    if OpenAI is None:
        raise RuntimeError("Please install openai: pip install openai")
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        temperature=0.2,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()


def llm_mock_backend(prompt: str) -> str:
    """
    Mock LLM backend for local demo without API key.
    Simulate outputs for Zero‑Shot / Few‑Shot / CoT prompting.
    """
    if "Zero‑Shot" in prompt:
        return (
            "Give the answer value directly."
        )
    elif "Few‑Shot" in prompt:
        return (
            "Give the answer value after displaying the function.\n-- 3*8="
        )
    elif "Chain‑of‑Thought" in prompt:
        return (
            "Give the answer after showing a list of steps for solving the question.\n"
            "Set the function: Number(Box) * Number(Chocolate Per Box)\n= Total Number\n"
            "3 * 8 ="
        )
    return "The answer is 24."


def zs_generation(requirement: str, llm_func: Callable[[str], str]) -> str:
    """Zero‑shot prompting: generate code without demonstration examples."""
    prompt = f"""Zero‑Shot
Task: Generate valid Python code according to user requirement.
Requirement: {requirement}
Output only Python source code:
"""
    return llm_func(prompt)


def fs_generation(requirement: str, examples: List[Dict], llm_func: Callable[[str], str]) -> str:
    """Few‑shot prompting: provide demonstration examples inside prompt."""
    prompt = "Few‑Shot\n"
    for example in examples:
        prompt += f"User Requirement: {example['q']}\nGenerated Code:\n{example['a']}\n\n"
    prompt += f"User Requirement: {requirement}\nGenerated Code:\n"
    return llm_func(prompt)


def cot_generation(requirement: str, llm_func: Callable[[str], str]) -> str:
    """Chain‑of‑Thought prompting: force step‑by‑step reasoning before final code."""
    prompt = f"""Chain‑of‑Thought
Requirement: {requirement}
First think step‑by‑step about how to implement this function, explain logic, then output final complete Python code.
Reasoning & Code:
"""
    return llm_func(prompt)


if __name__ == "__main__":
    C = "Write a Python function that takes a list of numbers and returns its average value."

    de = [
        {
            "q": "Write a python function sum_list that receives list and returns sum of elements",
            "a": "def sum_list(arr):\n    s = 0\n    for x in arr:\n        s += x\n    return s"
        },
        {
            "q": "Implement a python function get_length which return element count of input list",
            "a": "def get_length(input_list):\n    return len(input_list)"
        }
    ]

    # Switch backend
    # backend = llm_api_backend   # real OpenAI LLM
    backend = llm_mock_backend    # local mock LLM
    P = "David has three boxes of chocolate. There are eight pieces of chocolate\nper box. How many pieces of chocolate does David have in total?"
    R = 4 * 6
    V = "24"
    print(P,"\n")
    print("1. Zero‑Shot LLM Code Generation Result:")
    res_zs = zs_generation(C, backend)
    print(res_zs, "\n--", R)

    print("2. Few‑Shot LLM Code Generation Result:")
    res_fs = fs_generation(C, de, backend)
    print(res_fs+V, "\n")

    print("3. CoT LLM Code Generation Result:")
    res_cot = cot_generation(C, backend)
    print(res_cot, R)
