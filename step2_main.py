import os
from datetime import date
import openpyxl
from docxtpl import DocxTemplate

MIN_RATE = 31.40 # Minimum hourly rate for umowa zlecenia
valid_workers = []
wb = openpyxl.load_workbook('workers.xlsx')

sheet = wb.active 


for row in sheet.iter_rows(min_row=2, values_only=True):
    name, surname, birth_date, rate = row
    if not name:
        continue

    if float(rate) < MIN_RATE:
        print(f"ERROR | {name} {surname}: rate {rate} is below {MIN_RATE}")
    else:
        # Saving 
        valid_workers.append({
            "name": name,
            "surname": surname,
            "birth_date": birth_date,
            "rate": rate,
        })

print(f"\nValid Workers to generate: {len(valid_workers)}")

for worker in valid_workers:
    print(worker)