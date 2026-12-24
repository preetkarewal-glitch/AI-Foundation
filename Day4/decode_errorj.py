import json
# data='{"name":"preet","age":}'
# result = json.loads(data)
# print(result)

try:
    data= '{"name":"preet","age":19}'
    result = json.loads(data)
    print(result)

except json.JSONDecodeError:
    print("Invalid Json format!")
