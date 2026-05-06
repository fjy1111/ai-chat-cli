import json
from datetime import datetime
from config import HISTORY_FILE,HISTOTY_DIR
from logger_config import get_logger
logger=get_logger(__name__)
def build_history_data(messages):
    return {
        "save_at":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "message_count":len(messages),
        "messages":messages
    }
def save_chat_history(messages,silent=False):
    HISTORY_FILE.parent.mkdir(parents=True,exist_ok=True)
    data=build_history_data(messages)
    with open(HISTORY_FILE,"w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
    logger.info(f"聊天记录已经保存到：{HISTORY_FILE}")
    if not silent:
        print(f"聊天记录已经保存到：{HISTORY_FILE}")

def save_chat_history_snapshot(messages):
    HISTOTY_DIR.mkdir(parents=True,exist_ok=True)
    timestamp=datetime.now().strftime("%Y%m%d_%H%M%S")
    snapshot_file=HISTOTY_DIR / f"chat_{timestamp}.json"
    data=build_history_data(messages)
    with open(snapshot_file,"w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
    logger.info(f"聊天记录快照已经保存到：{snapshot_file}")
    print(f"聊天记录快照已经保存到：{snapshot_file}")

def load_chat_history():
    """
    从 JSON 文件读取聊天记录。

    返回：
        如果文件存在，返回 messages 列表；
        如果文件不存在，返回 None。
    """
    logger.info(f"正在读取聊天记录文件：{HISTORY_FILE}")
    print(f"正在读取聊天记录文件：{HISTORY_FILE}")
    if not HISTORY_FILE.exists():
        logger.warnig("聊天记录文件不存在")
        print("聊天记录文件不存在")
        return None
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data,dict):
            logger.warning("聊天记录文件格式错误：最外层不是字典")
            print("聊天记录文件格式错误：最外层不是字典")
            return None
        messages=data.get("messages")
        if messages is None:
            logger.warning(f"JSON 文件中没有 messages 字段，当前字段：{list(data.keys())}")
            print("JSON 文件中没有 messages 字段")
            print(f"当前 JSON 顶层字段有：{list(data.keys())}")
            return None
        if not isinstance(messages, list):
            logger.warning("messages 字段不是列表")
            print("messages 字段不是列表，无法读取")
            return None
        logger.info("聊天记录读取成功")
        return messages
    except json.JSONDecodeError:
        logger.error("聊天记录文件不是合法 JSON")
        print("聊天记录文件格式错误，无法读取。")
        return None
    except Exception as e:
        logger.exception("读取聊天记录时发生未知错误")
        print("读取聊天记录时发生未知错误：")
        print(e)
        return None
def print_current_history(messages):
    print("\n当前对话历史")
    print("-"*50)
    for index,message in enumerate(messages,start=1):
        role=message.get("role","")
        content=message.get("content","")
        if role == "system":
            role_name = "系统"
        elif role == "user":
            role_name = "用户"
        elif role == "assistant":
            role_name = "AI"
        else:
            role_name = role
        print(f"{index}.[{role_name}] {content}")
    print("-"*50)
