import json
import requests
from config import OLLAMA_URL,MODEL_NAME,REQUEST_TIMEOUT,SYSTEM_PROMPT,AUTO_SAVE,APP_VERSION
from requests.exceptions import ConnectionError,Timeout,RequestException
from history import save_chat_history,load_chat_history,print_current_history,save_chat_history_snapshot
from logger_config import get_logger
logger=get_logger(__name__)
def create_system_messages():
    return [
        {
            "role":"system",
            "content":SYSTEM_PROMPT
        }
    ]
def chat_with_ollama(messages):
    data={
        "model":MODEL_NAME,
        "messages":messages,
        "stream":True
    }
    full_reply=""
    try:
        logger.info(f"开始请求ollama模型：{MODEL_NAME}")
        response=requests.post(OLLAMA_URL,
                              json=data,
                              stream="True",
                              timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        print("AI:",end="",flush=True)
        for line in response.iter_lines():
            if  not line:
                continue
            try:
                chunk=json.loads(line.decode("utf-8"))
            except json.JSONDecodeError:
                logger.warning("解析模型返回内容失败，已跳过一段")
                print("\n解析模型返回内容失败，已跳过这一段")
                continue
            if "error" in chunk:
                logger.error(f"模型返回错误：{chunk['error']}")
                print(f"\n模型返回错误：{chunk['error']}")
                return ""
            if "message" in chunk:
                content=chunk["message"]["content"]
                print(content,end="",flush=True)
                full_reply+=content
                if chunk.get("done") is True:
                    break
        print()
        logger.info("Ollama 回复完成")
        return full_reply
    except ConnectionError:
        logger.error("连接 Ollama 失败")
        print("\n连接 Ollama 失败。")
        print("请检查 Ollama 是否已经启动。")
        print("你可以在命令行运行：ollama serve")
        return ""
    except Timeout:
        logger.error("请求 Ollama 超时")
        print("\n请求超时。")
        print("可能是模型响应太慢，或者电脑资源占用较高。")
        return ""
    except RequestException as e:
        logger.exception("请求 Ollama 时发生错误")
        print("\n请求 Ollama 时发生错误：")
        print(e)
        return ""
def print_help():
    print("\n可用命令：")
    print("/help     查看帮助")
    print("/clear    清空当前上下文")
    print("/save     保存当前聊天记录")
    print("/load     读取上次保存的聊天记录")
    print("/history  查看当前对话历史")
    print("/exit     保存并退出程序")
    print("/snapshot  按时间保存一份聊天记录快照")
    print("/version   查看项目版本信息")
    print("-" * 50)

def main():
    messages=create_system_messages()
    logger.info("程序启动")
    print("欢迎使用本地 AI 助手 - 项目结构版")
    print(f"当前模型：{MODEL_NAME}")
    print("输入 exit 可以退出程序")
    print("-" * 50)
    while True:
        user_input=input("你：").strip()
        if not user_input:
            print("你没有内容输入，请重新输入")
            continue
        if user_input=="/help":
            print_help()
            continue
        if user_input=="/clear":
            messages=create_system_messages()
            logger.info("用户清空了当前上下文")
            print("当前上下文已清空")
            continue
        if user_input=="/save":
            save_chat_history(messages)
            continue
        if user_input == "/snapshot":
            save_chat_history_snapshot(messages)
            continue
        if user_input=="/load":
            loaded_messages=load_chat_history()
            if loaded_messages is not None:
                messages=loaded_messages
                print("已读取上次保存的聊天记录")
            else:
                print("没有找到可读取的聊天记录")
            continue
        if user_input=="/history":
            print_current_history(messages)
            continue
        if user_input == "/version":
            print(f"项目名称：AI Chat CLI")
            print(f"当前版本：{APP_VERSION}")
            print(f"当前模型：{MODEL_NAME}")
            print(f"Ollama 地址：{OLLAMA_URL}")
            continue
        if user_input == "exit":
            save_chat_history(messages)
            logger.info("程序退出")
            print("程序已退出")
            break

        messages.append({
            "role":"user",
            "content":user_input
        })
        ai_reply=chat_with_ollama(messages)
        if ai_reply:
            messages.append({
                "role":"assistant",
                "content":ai_reply
            })
            if AUTO_SAVE:
                save_chat_history(messages, silent=True)
if __name__=="__main__":
    main()




