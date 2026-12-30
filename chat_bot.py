from dotenv import load_dotenv
import os
from openai import OpenAI

# Import dotenv
load_dotenv()

# Groq api key
groq_api_key = os.getenv("GROQ_API_KEY")

# Load OpenAI client
llm = OpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1",
)

messages = []


def bot(user_input):
    messages.append({"role": "user", "content": user_input})

    response = llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
    )

    response_message = response.choices[0].message.content

    messages.append({"role": "assistant", "content": response_message})

    return response_message


def chat():
    while True:
        user_input = input("Ask something (type 'q' to terminate): ").strip().lower()

        if user_input == "q":
            print("Good bye!")
            break

        bot_answer = bot(user_input)
        print(bot_answer)


def main():
    chat()


if __name__ == "__main__":
    main()
