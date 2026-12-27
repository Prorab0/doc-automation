from pathlib import Path
import shutil
import openpyxl
import subprocess
from docxtpl import DocxTemplate

MIN_RATE = 31.40

# 1. Reading Excel
def read_workers(path):
    wb = openpyxl.load_workbook(path)
    return wb.active

# 2. Checking every cell data
def validate_row(row):
    name, surname, birth_date, rate, passport_number = row
    errors = []
    cleaned = {}
    
    
    
    if name is None or str(name).strip() == "":
        errors.append("name is empty")
    else:
        cleaned["name"] = str(name).strip()

    if surname is None or str(surname).strip() == "":
        errors.append("surname is empty")
    else:
        cleaned["surname"] = str(surname).strip()

    if birth_date is None or str(birth_date).strip() == "":
        errors.append("birth date is empty")
    else:
        cleaned["birth_date"] = birth_date.strftime("%d.%m.%Y") if hasattr(birth_date, "strftime") else str(birth_date).strip()

    if isinstance(rate, str):
        rate =rate.replace(",",".").strip()

    passport_clean = str(passport_number).strip() if passport_number is not None else ""
    if passport_clean == "" :
        errors.append("passport number is empty") 

    elif len(passport_clean) != 9:
        errors.append("passport number length is incorrect") 
    else:
        cleaned["passport_number"] = passport_clean

    try:
        rate_num = float(rate)
        if rate_num < MIN_RATE:
            errors.append(f"rate {rate_num} is below {MIN_RATE}")
        else:
            cleaned["rate"] = rate_num
    except (ValueError, TypeError):
        errors.append(f"invalid rate: {rate!r}")

    return len(errors) == 0, cleaned, errors

# 3. Generatiing separate word documents for each woker
def generate_contracts(workers, template_path):

    output_docs = Path("output/docs")
    output_docs.mkdir(parents=True, exist_ok=True)
    
    soffice = find_Libre_Office()
    if not soffice:
        RuntimeError("LibreOffice not found")
    for worker in workers:
        doc = DocxTemplate(template_path)
        doc.render(worker)
        filename = output_docs / f"umowa_{worker['name']}_{worker['surname']}.docx"
        doc.save(filename)
        print(f"SAVED | {filename}")
        convert_to_pdf(filename,"output/pdf",soffice)

# 4. Finding LibreOffice
def find_Libre_Office():
    paths = [r"C:\Program Files\LibreOffice\program\soffice.exe",r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"]
    found = shutil.which("soffice")
    if found:
        print("office is good")
        return found
    else:
        for p in paths:
            if Path(p).exists(): 
                print(f"this path is good{p}")
                return p
        else: 
            print("the is no libre office")
            return None
        
# 5. Converting to pdf
def convert_to_pdf(docx_path, output_dir,soffice):
    output_dir = Path(output_dir)
    docx_path = Path(docx_path)
    
    if not docx_path.exists():
        raise FileNotFoundError(f"File not found: {docx_path}") 
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    
    if not soffice:
        raise RuntimeError("LibreOffice not found")
    
    command = [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(output_dir), str(docx_path)]
    result = subprocess.run(command, capture_output=True, text=True)
    
    if result.returncode != 0: 
        raise RuntimeError(result.stderr)
    
    return output_dir / f"{docx_path.stem}.pdf"


# 6. Main execution
if __name__ == "__main__":
    valid_workers = []
    error_logs = []

    sheet = read_workers("workers.xlsx")

    # 7. Adding checked data to dictionary
    for row_num, row in enumerate (sheet.iter_rows(min_row=2, values_only=True),start=2):
        if all(cell is None for cell in row):
            continue
        is_valid, cleaned, errors = validate_row(row)

        
        if is_valid:
            valid_workers.append(cleaned)
        else:
            msg = f"ERROR | Row {row_num}: {', '.join(errors)}"
            print(msg)
            error_logs.append(msg)

    # 8. Generating error log file 
    if error_logs:
        with open("errors.log", "w", encoding="utf-8") as f:
            f.write("\n".join(error_logs))

    # 9. Generating contracts log file 
    generate_contracts(valid_workers, "template.docx")
    



