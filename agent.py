import subprocess
import datetime
import os

def print_header():
    print("""
========================================
🤖 AI Agent (Ollama - llama3)
System role: helpful AI assistant
Type 'exit' to stop
========================================
""")

def save_chat(conversation):
    filename = "chat.txt"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for msg in conversation:
                if msg["role"] == "system":
                    f.write(f"System: {msg['content']}\n")
                elif msg["role"] == "user":
                    f.write(f"User: {msg['content']}\n")
                else:
                    f.write(f"AI: {msg['content']}\n")
        print(f"\n💾 Chat saved to {filename}\n")
    except Exception as e:
        print(f"Error saving chat: {e}")

def build_prompt(conversation):
    prompt = ""
    for msg in conversation:
        if msg["role"] == "system":
            prompt += f"System: {msg['content']}\n"
        elif msg["role"] == "user":
            prompt += f"User: {msg['content']}\n"
        else:
            prompt += f"AI: {msg['content']}\n"
    return prompt

def main():
    print_header()
    conversation = []
    # Add system role
    conversation.append({"role": "system", "content": "You are a helpful AI assistant."})

    while True:
        try:
            user_input = input("\nYou: ")
        except KeyboardInterrupt:
            print("\nAgent stopped by user.")
            save_chat(conversation)
            break

        if user_input.strip().lower() == "exit":
            print("\nAgent stopped.")
            save_chat(conversation)
            break

        if not user_input.strip():
            print("⚠️ Please enter a message.")
            continue

        conversation.append({"role": "user", "content": user_input.strip()})
        prompt = build_prompt(conversation)

        try:
            result = subprocess.run(
                ["ollama", "run", "llama3", prompt],
                capture_output=True,
                text=True
            )
            ai_reply = result.stdout.strip()
            if ai_reply:
                print("AI:", ai_reply)
                conversation.append({"role": "ai", "content": ai_reply})
            else:
                print("⚠️ No response from AI.")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()