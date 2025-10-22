import json
import csv

input_file = 'standard_sets.json'
output_file = 'standard_sets.csv'

with open(input_file, 'r') as f:
    data = json.loads(f.read())

fields = ['id', 'title', 'subject', 'normalizedSubject', 'educationLevels', 'cspStatus', 'license', 'document', 'jurisdiction', 'standards']

with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields, delimiter='|')
    writer.writeheader()
    for item in data:
        row = {field: item.get(field, '') for field in fields}
        if isinstance(row.get('educationLevels'), list):
            row['educationLevels'] = ', '.join(row['educationLevels'])
        writer.writerow(row)

print(f"Extracted data from {input_file} and saved to {output_file}.")