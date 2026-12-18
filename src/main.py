from assistant import generate_response
from prompt import summarize_text
from prompt import question_text
from prompt import translate_text
from prompt import rewrite_text
from prompt import proofreading_text
from prompt import structured_text

def main():
    print("AI text assistant")
    print("1. summarize the text" )
    print("2. Ask question about the text")
    print("3. Translate the text")
    print("4. Rewrite your sentence professionally")
    print("5  Proofread the text")
    print("6 convert the text into valid json")
    print("choose an option (1-6)")
    option=int(input())
    if option in [1,2,3,4,5,6]:
        text=input("Enter the text: ")
        if option==1:
            prompt=summarize_text(text)
        elif option==2:
            question=input("Enter your question")
            prompt=question_text(text,question)
        elif option==3:
            language=input("Enter the language ")
            prompt=translate_text(text,language)
        elif option==4:
            prompt=rewrite_text(text)
        elif option==5:
            prompt=proofreading_text(text)
        elif option==6:
            prompt=structured_text(text)
    else:
        print("Please enter the correct option")
        return
        

    answer=generate_response(prompt)
    print("AI Response:" + answer)

if __name__ == "__main__":
    main()