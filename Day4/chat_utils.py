import json
def clean_input(raw_text):
    """Removes extra whitespace from user input."""
    return raw_text.strip()
def format_message(role,content):
    """Creates a standard Ai message dictionary."""
    return{"role":role,"content":content}
def load_history(filepath):
    """Loads chat history from Json,returning an empty list if missing or broken"""
    try:
        with open(filepath,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[Info]'{filepath}' not found . starting a new history.")
        return[]
    except json.JSONDecodeError:
        print(f"[Warning]'{filepath}'is corrupted.starting fresh.")
        return[]
def save_history(filepath,history):
    """Saves chat history safely to a JSON file."""
    try:
        with open (filepath,"w")as f:
            json.dump(history,f,indent=2) 
    except OSError as e:
        print(f"[Error]could not save history:{e}")

# quick test
if __name__=="__main__":
    sample=[format_message("user",clean_input("hello AI!!"))]
    save_history("test_history.json",sample)
    print("Loaded back:",load_history("test_history.json"))                  