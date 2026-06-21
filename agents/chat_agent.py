from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from config.prompts import SYSTEM_PROMPT
from clients.ollama_client import get_ollama_client
from tools.math_tools import local_tools, tools_map


def run_chat_agent(prompt: str) -> dict:
    """
    Full agent loop:
      1. Send user prompt to the LLM (with tools bound).
      2. If the LLM picks a valid tool → execute it → get natural answer.
      3. If the LLM hallucinates a bad tool call → fall back to direct answer.
      4. If no tool needed → return direct LLM answer.

    Returns:
        {
            "answer":      str,   # human-readable final answer
            "used_tool":   bool,  # whether a tool was actually executed
            "process_log": list   # step-by-step log lines
        }
    """
    llm = get_ollama_client()
    llm_with_tools = llm.bind_tools(local_tools)

    messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)]
    response = llm_with_tools.invoke(messages)

    process_log = []
    used_tool = False

    if response.tool_calls:
        messages.append(response)
        tool_executed = False

        for tool_call in response.tool_calls:
            name = tool_call["name"]
            args = tool_call["args"]

            if name in tools_map:
                try:
                    result = tools_map[name].invoke(args)
                    # ✅ Tool ran successfully
                    used_tool = True
                    tool_executed = True
                    process_log.append("--- [Tool Routing] Local Model Decided to Use Tools ---")
                    process_log.append(f"Tool Requested : {name}")
                    process_log.append(f"Arguments      : {args}")
                    process_log.append(f"Execution Result: {result}")

                    messages.append(
                        ToolMessage(content=str(result), tool_call_id=tool_call["id"])
                    )
                except Exception:
                    # ❌ Model hallucinated bad args — silently fall back to direct answer
                    tool_executed = False

        if tool_executed:
            # Second LLM call to get a natural language answer from the tool result
            final = llm.invoke(messages)
            answer = final.content.strip()
        else:
            # Hallucinated tool call — ask LLM directly without tools
            process_log.append("--- [Text Routing] Model Fallback (bad tool args detected) ---")
            answer = llm.invoke([SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)]).content.strip()

    else:
        process_log.append("--- [Text Routing] Local Model Responded Directly ---")
        answer = response.content.strip()

    return {
        "answer": answer,
        "used_tool": used_tool,
        "process_log": process_log,
    }
