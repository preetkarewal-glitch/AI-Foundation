import json
chat_history=[
    {"role":"user","content":"Hello!"},
    {"role":"assistant","content":"hi there! how can i help you ?"}
]
with open("chat_history.json","w") as file:
    json.dump(chat_history,file,indent=2)

# json.load
with open("chat_history.json") as file:
    loaded_history=json.load(file)
    print(loaded_history[0]["content"]) # output:hello    