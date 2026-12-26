import os
import openpyxl
from docxtpl import DocxTemplate

MIN_RATE = 31.40
valid_workers = []

# 1. Reading Excel
wb = openpyxl.load_workbook("workers.xlsx")
sheet = wb.active

for row in sheet.iter_rows(min_row=2, values_only=True):
    name, surname, birth_date, rate = row
    if not name:
        continue

    if float(rate) < MIN_RATE:
        print(f"ERROR | {name} {surname}: rate {rate} is below {MIN_RATE}")
    else:
        formatted_date = birth_date.strftime("%d.%m.%Y") if hasattr(birth_date, "strftime") else birth_date
        valid_workers.append({
            "name": name,
            "surname": surname,
            "birth_date": formatted_date,
            "rate": rate,
        })

# 2. Creating output folder
os.makedirs("output", exist_ok=True)

# 3. Generatiing separate word documents for each woker
for worker in valid_workers:
    doc = DocxTemplate("template.docx")
    doc.render(worker)
    filename = f"output/umowa_{worker['name']}_{worker['surname']}.docx"
    doc.save(filename)
    print(f"SAVED | {filename}")