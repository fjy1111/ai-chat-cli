import requests
url="http://127.0.0.1:11434/api/chat"
messages=[{
    "role":"system",
    "content":"你是一名严格的面试官"
}
]
print("欢迎使用本地ai助手")
print("输入exit可以退出程序")
print("-"*50)
while True:
    user_input=input("你：")
    if user_input=="exit":
        print("程序已经退出")
        break
    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )
    data={
        "model":"gemma3:1b",
        "messages":messages,
        "stream":False
    }
    respose=requests.post(url,json=data)
    result=respose.json()
    ai_reply=result["message"]["content"]
    print("ai:",ai_reply)
    messages.append(
        {
            "role":"assistant",
            "content":ai_reply
        }
    )
