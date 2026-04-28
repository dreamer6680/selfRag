# 简单调用工具
def get_capital(country: str) -> str:
    """返回国家首都。"""
    capitals = {
        "france": "Paris",
        "china": "Beijing",
        "japan": "Tokyo",
    }
    return capitals.get(country.strip().lower(), "Unknown")

def close_chat() -> str:
    """请求关闭当前对话，由用户手动确认是否真的退出。"""
    return "请求关闭对话，请用户确认。"