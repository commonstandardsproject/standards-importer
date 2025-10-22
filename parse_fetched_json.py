import json
file_path = 'standard_sets.json'

def parse_large_json(file_path):
    with open(file_path, 'r') as f:
        content = f.read()
        data = json.loads(content)
        return data

parsed_data = parse_large_json(file_path)

if isinstance(parsed_data, dict):
    print("Top-level keys in the JSON file:")
    for key in parsed_data.keys():
        print(f"- {key}")
elif isinstance(parsed_data, list):
    print(f"The JSON file contains a list with {len(parsed_data)} items.")
    if len(parsed_data) > 0 and isinstance(parsed_data[0], dict):
        print("Preview of first item keys:")
        for key in parsed_data[0].keys():
            print(f"- {key}")
else:
    print("The JSON structure is not a dictionary or list. Type:", type(parsed_data))