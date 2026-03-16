import csv

input_file="data.txt"
output_file="record.csv"

with open(input_file, 'r', encoding='utf-8') as txt_file:
    lines=txt_file.readlines()

with open(output_file,'w', newline='',encoding='utf-8') as csv_file:

    writer=csv.writer(csv_file)
    for line in lines:
        row=next(csv.reader([line.strip()]))
        writer.writerow(row)

print(f"Converted' {input_file}' to '{output_file}' successfully!")    