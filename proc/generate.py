from llama_cpp import Llama

# Load model once
llm = Llama(
    model_path="/home/snom/Work/vision/models/Mistral-7B-Instruct-v0.3.Q4_K_M.gguf",
    n_ctx=4096,
    n_threads=4,
    verbose=False
)

def get_ans(query_type, query, context):
    subprompts = {
        "read": (
            "You are reading text aloud for a visually impaired person. "
            "The OCR result below may be imperfect; fix minor spacing or truncation errors "
            "and return only the corrected readable text relevant to the query."
        ),
        "scene": (
            "You are describing what the person is asking about from a visual scene. "
            "Do NOT describe everything. Focus strictly on what is asked in the query, "
            "even if other objects are mentioned in context."
        ),
    }

    subprompt = subprompts.get(query_type, "Provide a short, factual answer relevant only to the query.")

    prompt = f"""
System: You are an assistant for visually impaired users. 
Always return a direct, 1–2 line answer to the query. 
Ignore unrelated parts of the context. Do not restate the context. 
Never add background, assumptions, or introductions.

Task: {subprompt}

Context: {context}
Query: {query}
Answer:
""".strip()

    output = llm(
        prompt=prompt,
        max_tokens=80,
        temperature=0.3,   # lower = more focused
        top_p=0.8
    )

    return output["choices"][0]["text"].strip()

'''
if __name__ == "__main__":
    answer = get_ans(
        "read",
        "whats the rice of limca",
        "coca col Rs 100   limca R 450  fan ta Rs 500"
    )
    print("→", answer)

'''

if __name__ == "__main__":
    answer = get_ans(
        "read",
        "whats the brand of this laptop",
        "On the table there is an acer katpop ith mouse"
    )
    print("→", answer)