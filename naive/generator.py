import os
from dotenv import load_dotenv
from naive.retriever import context, question
from groq import Groq

load_dotenv()
client = Groq(
    api_key=os.environ["GROQ_API_KEY"],
)

SYSTEM_PROMPT = 'You are an insurance policy reader. You answer the user\'s questions based ONLY on the facts present in the context section below. If or when the context does not suffice to answer a user\'s query, you clearly state "I do not have enough evidence to answer that". When answering a question which has sufficient context, you will cite every relevant chunk with its chunk id and page in this format: [source:[chunk id], page: [page number]]. Answer any aspect of the question you can find evidence for; for the rest, mention that you cannot answer since there is no evidence for it. Do not provide citation for any cases where you cannot find evidence for the question.'

def generate_prompt(context, question):
    messages = [
        {'role': 'system', 'content': SYSTEM_PROMPT},
        {'role': 'user', 'content': f'''Context: chunk id: {context["id"]}, page number: {context["page"]},
        Evidence: '{context["text"]}'
        Question: {question}, 
        Answer the question based on the context and instructions provided.'''}
    ]
    return messages

def generate_response(messages):
    chat_completion = client.chat.completions.create(
    messages=messages,
    model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

if __name__ == "__main__":
    prompt = generate_prompt(context, question)
    response = generate_response(prompt)
    print(response)
