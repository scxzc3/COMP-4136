from openai import OpenAI
def cot_infer(question, few_examples):
    prompt = ""
    for ex in few_examples:
        prompt += f"Q: {ex['q']}\nThink: {ex['think']}\nA: {ex['a']}\n\n"
    prompt += f"Q: {question}\nThink:"

    print("===== An Example of Few-Shot CoT =====")
    print(prompt)
    print("===== Output =====")

    if "story books" in question and "how many" in question:
        think = "Normal value Plus Additional value equals to Present value."
        ans = "Getting the total value after adding"
    elif "remain" in question:
        think = "Normal value Minus Disappearing value equals to Present value."
        ans = "Minus"
    else:
        think = "There is no rules temporarily."
        ans = "Unknown"
    print(think)
    print("A:", ans)

if __name__ == "__main__":

    few = [
        {
            "q": "Mike had two story books, he also bought four, how many story books he owns now？",
            "think": "Normal 2 Plus Additional 4: 2+4=6 Story Books",
            "a": "6"
        },
        {
            "q": "Sarah had eight mooncakes, one have been eaten, how many mooncakes remain now？",
            "think": "Totally 8, ate 1, 8-1=7",
            "a": "7"
        }
    ]

    # 新问题，走CoT推理
    cot_infer("Mike had two story books, he also bought four, how many story books he owns now?", few)

client = OpenAI()

few_examples = """
Q: Mike had two story books, he also bought four, how many story books he owns now？
Think: Normal 2 Plus Additional 4: 2+4=6 Story Books
A: 6

Q: Sarah had eight mooncakes, one have been eaten, how many mooncakes remain now？
Think: Totally 8, ate 1, 8-1=7
A: 7
"""

def llm_cot(question):
    prompt = few_examples + f"\nQ: {question}\nThink:"
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user", "content": prompt}],
        temperature=0
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    res = llm_cot("Mike had two story books, he also bought four, how many story books he owns now?")
    print("Think:" + res)
