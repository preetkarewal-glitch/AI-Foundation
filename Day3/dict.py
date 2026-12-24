message={
    "role":"user",
    "content":"Explain python  lists in one sentence."
}
print(message["role"])         # output:user
print(message.get("tokens",0)) # safe lookup:returns 0 if "tokens" doest exit
message["tokens"]=12             # adds a new key value pair
print(message.get("tokens",0))