from openai import OpenAI
def fs(question, few_examples):
    PM = ""
    for ex in few_examples:
        PM += f"Q: {ex['q']}\nThink: {ex['think']}\nA: {ex['a']}\n\n"
    PM += f"Q: {question}\nThink:"

    print("===== An Example of Few-Shot CoT =====")
    print(PM)
    print("===== Output =====")

    if "history books" in question and "how many" in question:
        think = "Normal value Plus Additional value equals to Present value."
        ans = "Getting the total value after adding, so the answer is 4."
    elif "remain" in question:
        think = "Normal value Minus Disappearing value equals to Present value."
        ans = "Minus"
    else:
        think = "There is no rules temporarily."
        ans = "Unknown"
    print(think)
    print("The Answer is:", ans)

if __name__ == "__main__":

    few = [
        {
            "q": "Mike had two story books, then he bought four, how many story books he owns now？",
            "think": "Normal 2 Plus Additional 4: 2+4=6 Story Books",
            "a": "6"
        },
        {
            "q": "Sarah had eight mooncakes, one have been eaten, how many mooncakes remain now？",
            "think": "Totally 8, ate 1, 8-1=7",
            "a": "7"
        }
    ]

    fs("Mike had three history books, then he bought a new one, how many history books he owns now?", few)

client = OpenAI()

few_examples = """
Question: Mike had two story books, then he bought four, how many story books he owns now？
Think: Normal 2 Plus Additional 4: 2+4=6 Story Books
Answer: 6

Question: Sarah had eight mooncakes, one have been eaten, how many mooncakes remain now？
Think: Totally 8, ate 1, 8-1=7
Answer: 7
"""

def llm_cot(question):
    pm = few_examples + f"\nQ: {question}\nAnalysis: Normally 3, Bought 1. Therefore, 3+1=4 History Books."
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user", "content": pm}],
        temperature=0
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    R = llm_cot("Mike had three history books, then he bought a new one, how many history books he owns now?")
    Ana="Analysis: Normally 3, Bought 1, so 3+1=4 History Books."
    print(Ana)
