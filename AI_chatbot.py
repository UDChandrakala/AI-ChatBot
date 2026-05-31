questions={'hi':'hello','how are you':'iam fine ,what about you','who are you':'Iam an ai chatbot',
               'what is python':'it is a programming language','what is ai':'it is the technology used to mimic the humans'
               }



def show_welcome():
    print("Bot :Hello Iam your ai chatbot")

def get_response(user_input):
    #user_input=input("enter your question")
    if user_input in questions:
        print("Bot :",questions[user_input])
    else:
        print("Bot :I can not answer this question")

def start_chat():
    show_welcome()
    while True:
        user_input=input("you :").strip()
        if user_input in ['bye','exit','drop']:
            print('bot:bye see you again')
            exit()
        else:
            get_response(user_input)
    
while True:
    print('AI chatbot')
    print("1.welcome")
    print("2.get response")
    print("3.start chat")

    n=int(input("enter yout choice"))
    match n:
        case 1:
            show_welcome()
        case 2:
            user_input=input("Bot : enter the question").strip()
            get_response(user_input)
        case 3:
            start_chat()
        case 4:
            print('thank you')
            break
        case 5:
            print("invalid choice")