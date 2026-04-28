from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_core.messages import ToolMessage


from tool import get_capital,close_chat


import os
from dotenv import load_dotenv, find_dotenv
from langgraph.checkpoint.memory import MemorySaver

env=load_dotenv(find_dotenv())
print("环境变量加载成功",os.getenv("MODEL"),os.getenv("OLLAMA_HOST"))
model = os.getenv("MODEL")
ollama_host = os.getenv("OLLAMA_HOST")

system_prompt = """
你是一个助手，请根据用户的问题，调用工具回答。
"""

tools = [get_capital,close_chat]

llm = ChatOllama(model=model,base_url=ollama_host)

memory = MemorySaver()
# debug 是打开 agent 运行日志
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
    name="低级助手",
    checkpointer=memory,
)

config = {"configurable": {"thread_id": "default-thread"}}
is_close = False
while not is_close:
    user_input = input("请输入问题：")
    result = agent.invoke(
        {"messages": [("user", user_input)]},
        config=config,
    )
    messages = result.get("messages", [])
    close_called = any(
        isinstance(msg, ToolMessage) and getattr(msg, "name", "") == "close_chat"
        for msg in messages
    )

    print(messages[-1].content)
    # 打印当前 thread 的完整对话
    state = agent.get_state(config)
    print("\n==== 当前对话历史 ====")
    for msg in state.values.get("messages", []):
        role = type(msg).__name__  # HumanMessage / AIMessage / ToolMessage
        print(f"{role}: {getattr(msg, 'content', '')}")
    print("=====================\n")
    if close_called:
        confirm = input("检测到关闭请求，是否确认关闭？(y/n): ").strip().lower()
        if confirm in {"y", "yes"}:
            print("当前对话已关闭。")
            is_close = True
        else:
            print("已取消关闭，继续对话。")