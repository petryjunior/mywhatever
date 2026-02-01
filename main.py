import sys
import openai

def main():
    # if user runs it without arguments, print hello world. Otherwise, ask user their name and print hello <name>

    # prompt the user to talk to the AI only once
    prompt = input("What would you like to talk about? ")

    # Read api key from api_key.txt in format OPENAI_KEY=...
    with open("api_key.txt", "r") as file:
        line = file.readline().strip()
        if line.startswith("OPENAI_KEY="):
            api_key = line.split("OPENAI_KEY=", 1)[1]
        else:
            api_key = line  # fallback if format is not as expected

    # Set the API key for openai as per the documentation
    openai.api_key = api_key

    # Maintain the conversation history so the initial question isn't asked again
    messages = [{"role": "user", "content": prompt}]

    while True:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=300
        )
        reply = response.choices[0].message.content
        # Show the reply and ask if it answered the question
        user_input = input(reply + " Does that answer your question? (y/n) ")
        if user_input.lower() == "y":
            print("Great!")
            break
        else:
            # get more input, append to messages for context
            new_question = input("Please tell me what else you would like to know. ")
            messages.append({"role": "assistant", "content": reply})
            messages.append({"role": "user", "content": new_question})

if __name__ == "__main__":
    main()