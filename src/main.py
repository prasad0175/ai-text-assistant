from assistant import generate_response
from prompt import summarize_text

text=input("Enter the text you want to summarize")
prompt=summarize_text(text)
answer=generate_response(prompt)
print("AI Response:" + answer)