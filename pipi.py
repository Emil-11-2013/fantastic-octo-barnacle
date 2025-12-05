import requests

from colorama import Fore, Style, init
init(autoreset=True)
HF_API_KEY = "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"
DEFAULT_MODEL = "google/pegasus-xsum"
def build_api_url(model_name):
    return f"https://api-inference.huggingface.co/models/{model_name}"
def query(payload, model_name=DEFAULT_MODEL):
    API_URL = build_api_url(model_name)
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

def summarize_text(text,   model_name=DEFAULT_MODEL):
    payload = {"inputs": text}
    response = query(payload, model_name)
    if isinstance(response, dict) and response.get("error"):
        return f"Error: {response['error']}"
    
if __name__ == "__main__":
    print(Fore.CYAN + Style.BRIGHT + "Hiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii, whatsssssssss ur nameeeeeeeeee?!!?!?!?!?!!?!!?!!?!")
    userinput_text = input(Fore.YELLOW + "Enter text to summarize: ")
    summary = summarize_text(userinput_text)
    print(Fore.GREEN + "Summary:")
    if isinstance(summary, list) and 'summary_text' in summary[0]:
        print(summary[0]['summary_text'])
    else:
        print("Error in summarization:", summary)
    input_text = input(Fore.YELLOW + "Enter text to summarize: ")
    summary = summarize_text(input_text)
    print(Fore.GREEN + "Summary:")