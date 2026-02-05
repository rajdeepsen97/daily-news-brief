from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def summarize(text):
    if text is None:
        return ""

    prompt = "Summarize this news in one short sentence:\n" + text

    result = generator(prompt, max_new_tokens=40)

    return result[0]["generated_text"].replace(prompt, "").strip()

