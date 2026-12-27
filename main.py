from datetime import datetime
from pathlib import Path
import re
import shutil
import openpyxl
import subprocess
from docxtpl import DocxTemplate

MIN_RATE = 31.40

def validate_rate(value):
    try:
        clean = float(str(value).replace(",", ".").replace(" ", "").strip())
        if clean < MIN_RATE:
            return None, "is below minimal"
        return clean, None
    except ValueError:
        return None, f"rate is incorrect: {value!r}"

def validate_date(value):
    
    if hasattr(value, "strftime"): 
        return value.strftime("%d.%m.%Y"),None  
    
    text = str(value).strip()

    for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
        try:
            dt = datetime.strptime(text,fmt) 
            return dt.strftime("%d.%m.%Y"), None
        except ValueError:
            continue
    return None, f"invalid date format: {text!r}"


        
FIELD_RULES = { 

    "start_date": {"required": False, "validator": validate_date},          # ZAWARTA W DNIU
    "work_place": {"required": False},                                      # ZAWARTA W MIEJSCU
    "name": {"required": False},                                            # IMIĘ
    "surname": {"required": False},                                         # NAZWISKO
    "street": {"required": False},                                          # ULICA
    "house_nr": {"required": False},                                        # NR
    "apartment_nr": {"required": False},                                    # MIESZKANIA
    "postal_code": {"required": False, "pattern": r"\d{2}-\d{3}"},          # KOD POCZTOWY
    "locality": {"required": False},                                        # MIEJSCOWOŚĆ
    "pesel": {"required": False, "pattern": r"\d{11}", "strip_chars": " -"},# PESEL
    "passport": {"required": False, "pattern": r"[A-Za-z0-9]{5,15}", "strip_chars": " -"}, # PASZPORT
    "citizenship": {"required": False},                                     # OBYWATELSTWO
    "father_name": {"required": False},                                     # IMIĘ OJCA
    "mother_name": {"required": False},                                     # IMIĘ MATKI
    "birth_date": {"required": False, "validator": validate_date},          # Data urodzenia
    "birth_place": {"required": False},                                     # MIEJSCE URODZENIA
    "payments_number": {"required": False, "pattern": r"(PL)?\d{26}", "strip_chars": " -"}, # NUMER KONTA
    "email": {"required": False, "pattern": r"[^@\s]+@[^@\s]+\.[^@\s]+"},   # E-MAIL
    "rate": {"required": True, "validator": validate_rate},                 # STAWKA BRUTTO
    "work_start_date": {"required": False, "validator": validate_date},     # DATA ROZPOCZĘCIA
    "kontragent": {"required": True, "strip_chars": ""},                    # KONTRAHENT
    "work_execution_place": {"required": False},                            # MIEJSCE WYKONYWANIA PRACY
    "referral_date": {"required": True, "validator": validate_date},        # DATA SKIEROWANIA
    "position": {"required": True},                                         # STANOWISKO
    "spolka": {"required": True, "strip_chars": " "},                                          # SPÓŁKA
    "nip": {"required": True, "pattern": r"\d{10}", "strip_chars": " -"},   # NIP
    "krs": {"required": True, "pattern": r"\d{10}", "strip_chars": " -"},   # KRS
    "regon": {"required": True, "pattern": r"\d{9}|\d{14}", "strip_chars": " -"}, # REGON
    "kraz": {"required": True, "pattern": r"\d+", "strip_chars": " -"},     # KRAZ
    "representative": {"required": True},                                   # REPREZENTANT
    "representative_position": {"required": True},                          # STANOWISKO
               
}
BLANK = "_______________"
# 1. Reading Excel
def read_workers(path):
    wb = openpyxl.load_workbook(path)
    return wb.active

# 2. Checking every cell data
def validate_row(row):
    errors = []
    cleaned = {}    
    
    
    for (key, rule), value in zip(FIELD_RULES.items(), row):
        if value is None or str(value).strip() == "":
            if rule["required"]:
                errors.append(f"{key} is empty and is required ")
            else:
                cleaned[key] = BLANK

            continue
        if "validator" in rule:
            
            result, err = rule["validator"](value)
            if err:
                errors.append(f"{key} {err}")
            else:
                cleaned[key] = result
            continue
        else:
            text = str(value).strip()
            for ch in rule.get("strip_chars", ""): 
                text = text.replace(ch, "")

        if key == "spolka":
            text = text.upper()
                    
            

        if "pattern" in rule and not re.fullmatch(rule["pattern"], text):
            errors.append(f"{key} has invalid format: {text!r}")
        else:
            cleaned[key] = text

    
        
    return len(errors) == 0, cleaned, errors
    





# 3. Generatiing separate word documents for each woker
def generate_contracts(workers, template_path):

    output_docs = Path("output/docs")
    output_docs.mkdir(parents=True, exist_ok=True)
    
    soffice = find_Libre_Office()
    if not soffice:
        raise RuntimeError("LibreOffice not found")
    for idx,worker in enumerate(workers, start=1):
        doc = DocxTemplate(template_path)
        doc.render(worker)
        
        filename = output_docs / f"umowa_{idx}_{worker['name']}_{worker['surname']}.docx"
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
    



