print("=== AI CLI Assistant (type /help for commands,/exit to quit)===\n")
message_count=0
while True:
    raw_input =input("You:")
    cleaned=raw_input.strip()

    # skip empty input without counting them
    if not cleaned:
        continue
    command=cleaned.lower()
    # route slash commands 
    if command=="/exit":
        print(f"Bot: session ended after {message_count}message.goodbye!")
        break
    elif command =="/help":
        print("Bot:commans->/help,/clear,/stats,/exit") 
    elif command=="/clear":
        message_count=0
        print("Bot:[session counter reset]") 
    elif command =="/stats":
        print(f"Bot: you have sent {message_count}message this session.")
        
    else:
        message_count +=1
        # basic keyword routing(placeholder before day 5 llm api)
        if "python" in command:
            print("Bot: python is the #1 language for AI engineering.")
        elif "hello" in command or "hi" in command:
            print("Bot: hello! ask me a question or type /help.") 
        else:
            print(f"Bot: recevied '{cleaned}'.(live llm coming on day5!)")           
