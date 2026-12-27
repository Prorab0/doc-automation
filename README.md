# Doc Automation

A Python tool that reads worker data from Excel spreadsheets, validates hourly rates and passport numbers, formats dates, generates Word (`.docx`) contracts from a template, and automatically converts them to `.pdf` via LibreOffice.

## What it does
- Reads worker records from `workers.xlsx` using `openpyxl`
- Validates minimum hourly rate (`MIN_RATE = 31.40`), passport number length (9 characters), and skips invalid/empty rows
- Formats birth dates to `DD.MM.YYYY`
- Logs validation errors to `errors.log`
- Generates `.docx` contracts in `output/docs/` using `docxtpl`
- Automatically converts generated contracts to `.pdf` in `output/pdf/` using LibreOffice (`soffice.exe` in headless mode)

## Progress
- [x] **Step 1:** Basic worker data validation (`step1.py`)
- [x] **Step 2:** Reading and filtering worker data from Excel (`openpyxl`)
- [x] **Step 3:** Automatic `.docx` contract generation (`docxtpl`)
- [x] **Step 4:** Refactoring into functions and adding `pytest` tests
- [x] **Step 5:** Automatic PDF conversion via LibreOffice and split output folders (`output/docs/`, `output/pdf/`)

## Requirements
- Python 3
- LibreOffice (installed in `PATH` or standard Windows directories)

## How to run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt