# Doc Automation

A Python tool that reads worker data from Excel spreadsheets, validates hourly rates, formats dates, and automatically generates Word (`.docx`) contracts from a template.

## What it does
- Reads worker records from an `.xlsx` file using `openpyxl`
- Validates minimum hourly rate (`MIN_RATE = 31.40`) and skips invalid/empty rows
- Formats birth dates to `DD.MM.YYYY`
- Generates ready-to-use `.docx` contracts in the `output/` folder using `docxtpl`

## Progress
- [x] **Step 1:** Basic worker data validation (`step1.py`)
- [x] **Step 2:** Reading and filtering worker data from Excel (`openpyxl`)
- [x] **Step 3:** Automatic `.docx` contract generation (`docxtpl`)
- [ ] **Step 4:** Refactoring into functions and adding `pytest` tests

## How to run
1. Install dependencies:
   ```bash
   py -m pip install openpyxl docxtpl
