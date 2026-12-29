import os 
from groq import (
    Groq,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIStatusError
)
from dotenv import load_dotenv
try:
    load_dotenv()
    client=Groq(api_key=os.getenv("GROQ_API_KEY"))
    history=[]
    print("AI Chatbot Started!")
    print("Type 'exit' to quit.\n")
    while True:
        user_input=input("you: ")
        if user_input.lower()=="exit":
            print("Chatbot: Goodbye!")
            break
        history.append(
            {
                "role":"user",
                "content":user_input
            }
        )
        response=client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=history,
            stream=True
        )
        answer=""
        print("Bot: ", end="", flush=True)
        for chunk in response:
            c=chunk.choices[0].delta.content
            if c:
                print(c, end="", flush=True)
                answer += c
        print()
        history.append(
            {
                "role":"assistant",
                "content":answer
            }
        )
except AuthenticationError:
    print("\nInvalid API key. Please check your credentials.")

except RateLimitError:
    print("\nAPI usage limit reached. Please try again later.")

except APIConnectionError:
    print("\nUnable to connect. Check your internet connection.")

except APIStatusError as e:
    print(f"\nGroq API error: {e.status_code}")

except Exception as e:
    print("\nUnexpected error:", e)
        
