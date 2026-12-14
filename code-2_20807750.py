from typing import Callable, List, Dict
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

def openai_backend(prompt: str) -> str:
    """Real LLM backend for code generation: gpt‑3.5‑turbo"""
    if OpenAI is None:
        raise RuntimeError("install openai: pip install openai")
    client = OpenAI()
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        temperature=0.2,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content

def mock_backend(prompt: str) -> str:
    """Mock LLM for code generation demo, no API‑key required.
    Simulate different outputs for Zero‑Shot / Few‑Shot / CoT prompting
    """

    if "Zero‑Shot" in prompt:
        return (
            "def calculate_average(num_list):\n"
            "    sum(num_list) / len(num_list)\n"
        )
    elif "Few‑Shot" in prompt:
        return '''def calculate_average(numbers):
        total = sum(numbers)
        count = len(numbers)
        avg = total / count
        return avg'''
    elif "Chain‑of‑Thought" in prompt:
        return (
            "Step 1: Set a function to compute the average\n"
            "Step 2: Compute sum of input question\n"
            "Step 3: Get length of input question for count\n"
            "Step 4: average = total sum / element count\n"
            "Final Code:\n"
            "def calculate_average(num_list):\n"
            "    total = sum(num_list)\n"
            "    n = len(num_list)\n"
            "    return total / n\n"
        )
    return "The value is same."

# ===================== 1. Zero‑Shot Prompting for Code Generation =====================
def zs_codegen(requirement: str, model_func: Callable[[str], str]) -> str:
    prompt = f"""Zero‑Shot
Task: Generate valid Python code according to user requirement.
Requirement: {requirement}
Output only Python source code:
"""
    return model_func(prompt)

# ===================== 2. Few‑Shot Prompting for Code Generation =====================
def fs_codegen(requirement: str, examples: List[Dict], model_func: Callable[[str], str]) -> str:
    prompt = "Few‑Shot\n"
    for ex in examples:
        prompt += f"User Requirement: {ex['q']}\nGenerated Code:\n{ex['a']}\n\n"
    prompt += f"User Requirement: {requirement}\nGenerated Code:\n"
    return model_func(prompt)

# ===================== 3. Chain‑of‑Thought Prompting for Code Generation =====================
def cot_codegen(requirement: str, model_func: Callable[[str], str]) -> str:
    """Zero‑Shot‑CoT for code generation: reasoning steps before final code"""
    prompt = f"""Chain‑of‑Thought
Requirement: {requirement}
First think step‑by‑step about how to implement this function, explain logic, then output final complete Python code.
Reasoning & Code:
"""
    return model_func(prompt)

if __name__ == "__main__":
    # Target task requirement: generate code for computing average value of number list
    t = "Write a Python function that takes a list of numbers and returns its average value."

    # Few‑shot demonstration examples: requirement‑code pairs
    demo_code_examples = [
        {
            "q": "Write a python function sum_list that receives list and returns sum of elements",
            "a": "def sum_list(arr):\n    s = 0\n    for x in arr:\n        s += x\n    return s"
        },
        {
            "q": "Implement a python function get_length which return element count of input list",
            "a": "def get_length(input_list):\n    return len(input_list)"
        }
    ]

    # Switch backend: mock_backend for local simulation; openai_backend for real LLM
    backend = mock_backend
    P="David has three boxes of chocolate. There are eight pieces of chocolate\nper box. How many pieces of chocolate does David have in total?--3*8=24"
    R=2 * 12
    sum=R
    L=len(P)
    print(P)
    print("1. Zero‑Shot Code Generation Result:")
    res_zs = zs_codegen(t, backend)
    print(res_zs, "  ",sum/L, "\n")

    print("2. Few‑Shot Code Generation Result:")
    res_fs = fs_codegen(t, demo_code_examples, backend)
    print(res_fs, "\n", "      ",sum/L, "\n")

    print("3. CoT Code Generation Result:")
    res_cot = cot_codegen(t, backend)
    print(res_cot, "  ",sum/L)