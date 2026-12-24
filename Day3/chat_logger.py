# chat_logger
import json
import os
History_file="chat_history.json"
#1 load exiting history if the already exits
if os.path.exists(History_file):
    with open(History_file,"r")as f:
        chat_history=json.load(f)
    print(f"loaded{len(chat_history)}previous messages.\n")
else:
    chat_history=[]
    print("starting a fresh conversation.\n")
    print("===Presistant Ai chat logger(/history,/clear,/exit)===\n") 

while True:
    user_input=input("you:").strip()
    if not user_input:
        continue

    command=user_input.lower()
    if command== "/exit":
        print("Bot:message saved goodbye. ")
        break
    elif command=="/history":
        if not chat_history:
            print("Bot:no meassage recorded yet.")
        else:
            for mgs in chat_history:
                print(f"{mgs['role'].capitalize()}:{mgs['content']}")
        continue
    elif command =="/clear":
        chat_history=[]
        with open(History_file,"w")as f:
            json.dump(chat_history,f,indent=2)
        print("Bot:History cleared.")
        continue
    
    # placehloder reply (you will connect a live llm here on Day 5)
    bot_reply=f"I recorded your message :'{user_input}'"
    print(f"Bot:{bot_reply}")
    # append both truns to the list
    
    chat_history.append({"role":"user","content":user_input})
    chat_history.append({"role":"assistant","content":bot_reply})
    # save immediately to json
    with open(History_file,"w")as f:
        json.dump(chat_history,f,indent=2)

