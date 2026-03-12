import ollama
import json

# 1. Load your agency data file
try:
    with open('data.txt', 'r') as file:
        icedis_content = file.read()
except FileNotFoundError:
    print("Error: data.txt not found. Please create it and paste your sample data.")
    exit()

# 2. Define the instructions for the AI
system_prompt = """
You are a data extraction expert for MPS Limited. 
Parse the following Fixed-Width ICEDIS text into a structured JSON array.

Mapping Rules:
- Row '0': Agency Info. Extract 'agency_name'.
- Row '1000': Order Details. Extract 'journal_title', 'subscriber_name', 'address', and subscription dates.
- Row '4000': Technical. Extract all 'ip_ranges' as a clean list.
- Row '7000': Financial. Extract 'currency' and 'total_price' (format as decimal).

Return ONLY a valid JSON array of objects.
"""

print("--- AI is processing the ICEDIS file... ---")

# 3. Call the local model
response = ollama.generate(
    model='llama3.2:3b',
    prompt=f"{system_prompt}\n\nData:\n{icedis_content}",
    format='json'
)

# 4. Display the results
try:
    parsed_json = json.loads(response['response'])
    print(json.dumps(parsed_json, indent=4))
    
    # Save to a new file for your records
    with open('parsed_output.json', 'w') as out_file:
        json.dump(parsed_json, out_file, indent=4)
    print("\n--- Success! Results saved to parsed_output.json ---")
    
except Exception as e:
    print(f"Error parsing JSON: {e}")
    print("Raw Response:", response['response'])