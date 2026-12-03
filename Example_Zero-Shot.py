def zs(question: str, model_func):
    prompt = f"""Question: {question}
Let's think step by step."""
    return model_func(prompt)

def mock_llm(prompt: str) -> str:
    return """Two hamburgers per box; Totally three boxes.
2*3=6
Thus, there are totally six hamburgers.
"""

if __name__ == "__main__":
    P = "If there are two hamburgers in a box, there are three boxes, how many hamburgers in total?"
    R = zs(P, mock_llm)
    print(P,R)
