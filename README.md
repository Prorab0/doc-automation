# doc-automation

Automated contract generation (`.docx` → `.pdf`) from an Excel spreadsheet (`workers.xlsx`) using Python, `docxtpl`, and LibreOffice.

## Features

* **Data Validation (`FIELD_RULES`)**: validates 31 fields before document generation (required/optional fields, regex patterns for PESEL, passport, NIP, KRS, REGON, KRAZ, email, postal code, and bank account number).
* **Custom Validators**:
  * `validate_date` — normalizes dates into `DD.MM.YYYY` format.
  * `validate_rate` — checks the minimum hourly rate (`MIN_RATE = 31.40`).
* **Text Normalization**: strips unnecessary characters and automatically converts the company name (`spolka`) to uppercase without spaces.
* **Error Logging**: problematic rows are logged to `errors.log` without interrupting the rest of the pipeline.
* **Document Generation**: populates `template.docx` using Jinja2 placeholders (`docxtpl`) and automatically converts documents to PDF via LibreOffice (headless mode).

## Project Structure

```text
doc-automation/
├── main.py             # main script (Excel reading, validation, DOCX/PDF generation)
├── test_main.py        # automated validation tests (pytest)
├── template.docx       # contract template with Jinja2 placeholders
├── workers.xlsx        # input spreadsheet with data (excluded from Git)
├── .gitignore
└── README.md
```

## Requirements

* Python 3.10+
* [LibreOffice](https://www.libreoffice.org/) installed (the script automatically locates `soffice.exe`)
* Python packages:
  ```bash
  pip install openpyxl docxtpl pytest
  ```

## Usage

1. Place the current `workers.xlsx` file and `template.docx` in the project root directory.
2. Run the main script:
   ```bash
   python main.py
   ```
3. Generated documents will be saved in:
   * `output/docs/` — generated `.docx` files
   * `output/pdf/` — converted `.pdf` files
4. If any rows fail validation, check `errors.log`.

## Testing

To verify the validation logic, run:

```bash
pytest
```

## Roadmap

* [x] Validation of 31 fields via `FIELD_RULES` and testing with `pytest`
* [x] `.docx` generation and `.pdf` conversion via LibreOffice
* [x] Syncing the real contract template (`template.docx`)
* [ ] Fetching incoming emails and attachments (document photos) from **dPoczta** (IMAP)
* [ ] Automated data extraction from email text and document photos
* [ ] Data reconciliation and writing to `workers.xlsx` with `PENDING_REVIEW` status
* [ ] Generating contracts only for approved rows (`STATUS == "APPROVED"`)