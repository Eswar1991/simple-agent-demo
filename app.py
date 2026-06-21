from agents.chat_agent import run_chat_agent

# ── Toggle process logs on/off ────────────────────────────────────────────────
SHOW_PROCESS_LOGS = True
# ─────────────────────────────────────────────────────────────────────────────

def run_demo(prompt: str):
    result = run_chat_agent(prompt)

    print(f"Agent: {result['answer']}")

    if SHOW_PROCESS_LOGS:
        print("\nProcess Logs:")
        for line in result["process_log"]:
            print(f"  {line}")

def main():
    print("=== Simple Direct Agent Demo ===")
    print("Type your question and press Enter. Type 'quit' to exit.\n")

    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not prompt:
            continue

        if prompt.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        run_demo(prompt)

if __name__ == "__main__":
    main()
