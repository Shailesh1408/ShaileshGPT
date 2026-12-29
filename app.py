from agent import get_agent
from langchain_core.messages import HumanMessage

agent = get_agent("gemini-3.5-flash-lite")

config = { 

        "configurable": {
                    "thread_id": "test_thread_id",
                }
}

for message_chunk,metadata in agent.stream(
    { 'messages':[HumanMessage(content="What is the capital of Indonesia?")] },
    config=config,
    stream_mode = 'messages'):

    content = message_chunk.content

    if isinstance(content, list):
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                print(block.get("text", ""), end="", flush=True)
    elif isinstance(content, str):
        print(content, end="", flush=True)

