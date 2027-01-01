from jarvis.llm.ollama_client import stream_chat
from jarvis.llm.exceptions import LLMError
from jarvis.core.conversation import ConversationManager
from jarvis.voice.speaker import speak

def main():

    system_prompt = (
        "You are JARVIS, Triyan's personal AI assistant. "
        "You are calm, intelligent, concise and slightly witty. "
        "Address the user as sir when appropriate."
    )

    conversation = ConversationManager(
        system_prompt=system_prompt,
        max_turns=10
    )

    print("JARVIS is online.")

    while True:

        user_input = input("\nYou: ").strip()
        

        if user_input.lower() == "exit":
            break

        if not user_input:
            continue

        if user_input.lower() == "/clear":
            conversation.clear()
            print("JARVIS: Conversation history cleared.")
            continue
        if user_input.lower() == "/memory":

            print("JARVIS:", conversation.memory())
            continue
        if user_input.lower() == "/history":

            if len(conversation) == 0:
                print("JARVIS: No conversation history available.")
                continue

            for i, (user, assistant) in enumerate(
                conversation.get_history(), start=1
            ):
                print(f"\nConversation {i}")
                print("You:", user["content"])
                print("JARVIS:", assistant["content"])

            continue

        pending_messages = conversation.get_messages(user_input)

        try:
            reply = ""

            print("JARVIS: ", end="", flush=True)

            for chunk in stream_chat(pending_messages):

                print(chunk, end="", flush=True)
                reply += chunk

            print()

        except LLMError as e:
            print(f"\nError: {e}")
            continue

        except KeyboardInterrupt:
            print("\nGeneration interrupted.")
            continue

        else:
            conversation.add_turn(user_input, reply)
            speak(reply)


if __name__ == "__main__":
    main()