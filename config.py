import os
from pathlib import Path
from dotenv import load_dotenv
BASE_DIR =Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / "env"
APP_VERSION=os.getenv("APP_VERSION","0.1.0")
load_dotenv(dotenv_path=ENV_PATH,encoding="utf-8")
def get_bool_env(name,default=False):
    value=os.getenv(name)
    if value is None:
        return default
    return value.lower() in ["true","1","y","yes"]



def get_int_env(name,default):
    value=os.getenv(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        print(f"警告：{name}不是整数，已使用默认值{default}")
        return default
def get_path_env(name,default):
    value=os.getenv(name,default)
    path=Path(value)
    if not path.is_absolute():
        path=BASE_DIR / path
    return path

OLLAMA_URL=os.getenv("url","http://localhost:11434/api/chat")
MODEL_NAME=os.getenv("model_name","gemma3:1b")
REQUEST_TIMEOUT=get_int_env("REQUEST_TIMEOUT",60)
SYSTEM_PROMPT=os.getenv("SYSTEM_PROMPT","你是一名耐心的大模型应用开发导师，请用中文回答问题。")
HISTORY_FILE=get_path_env("HISTORY_FILE","data/chat_history.json")
HISTOTY_DIR=get_path_env("HISTORY_DIR","data/history")
LOG_FILE=get_path_env("LOG_FILE","logs/app.log")
AUTO_SAVE=get_bool_env("AUTO_SAVE",True)
