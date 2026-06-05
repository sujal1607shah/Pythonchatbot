from groq import Groq

client = Groq(api_key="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")

def generate_response(prompt):
    chat_completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=300
    )
    return chat_completion.choices[0].message.content

if __name__ == "__main__":
    print("Groq Chatbot started. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Closing chat...")
            break

        bot_response = generate_response(user_input)
        print("Bot:", bot_response)
