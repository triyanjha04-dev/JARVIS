import requests
import json


BASE_URL = "http://localhost:11434"


def chat(messages, model="qwen3:4b"):

    # Construct endpoint URL
    url = f"{BASE_URL}/api/chat"

    # Construct payload
    

    payload = {
        "model":model , 
        "messages":messages , 
        "stream":False , 
        "think":False
    }

    # Send POST request
    response = requests.post(
        url , 
        json = payload , 
        timeout =120
    )

    # Check for HTTP errors
    response.raise_for_status()
    data = response.json()

    print("Load time:", data["load_duration"] / 1e9)
    print("Prompt processing:", data["prompt_eval_duration"] / 1e9)
    print("Generation time:", data["eval_duration"] / 1e9)
    print("Tokens/sec:", data["eval_count"] / (data["eval_duration"] / 1e9))
    data=response.json()

    # Extract assistant response
    reply = data["message"]["content"]

    return reply
def stream_chat(messages, model="qwen3:4b"):

    url = f"{BASE_URL}/api/chat"

    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "think": False
    }

    with requests.post(
        url,
        json=payload,
        stream=True,
        timeout=120
    ) as response:

        response.raise_for_status()

        for line in response.iter_lines(chunk_size=1):

            if not line:
                continue

            data = json.loads(line)

            if "error" in data:
                raise RuntimeError(data["error"])

            chunk = data.get("message", {}).get("content", "")

            if chunk:
                yield chunk

            if data.get("done"):
                return

        raise RuntimeError("Response stream ended unexpectedly")

if __name__ == "__main__":

    messages = [
        {
            "role": "system",
            "content": (
                "You are JARVIS, Triyan's personal AI assistant. "
                "You are calm, intelligent, concise and slightly witty. "
                "Address the user as sir when appropriate."
            )
        }
    ]

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        messages.append({
            "role": "user",
            "content": user_input
        })
        reply =""

        print("JARVIS: ", end="", flush=True)

        

        for chunk in stream_chat(messages):

            print(chunk, end="", flush=True)

            reply += chunk

        print()

        messages.append({
            "role": "assistant",
            "content": reply
        })