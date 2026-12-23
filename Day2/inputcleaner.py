# input_cleaner
print("=== AI promptvalidator ===\n")
raw_prompt = input("enter your prompt: ")

#1 clean extra whitespace and normalize casing for checks
cleaned=raw_prompt.strip()
normalized=cleaned.lower()

#2 validate before processing
if not cleaned:
    print("error : prompt cannot be empty.")
elif len(cleaned)<5:
    print("error : prompt is too short please provide more details.")                            
elif "password" in normalized or "api_key" in normalized:  
    print("warning: do not share senstive credentials in prompt.") 
else:
    print("\n prompt accepted!") 
    print(f"cleaned prompt: {cleaned}")
    print(f"cleaned prompt: {len(cleaned)}")     