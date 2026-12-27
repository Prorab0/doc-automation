import shutil
import pytest
from main import validate_row , convert_to_pdf,find_Libre_Office,FIELD_RULES,BLANK
import subprocess
from types import SimpleNamespace


def test_convert_to_pdf_missing_file(tmp_path):
    missing = tmp_path / "missing.docx"
    with pytest.raises(FileNotFoundError):
        convert_to_pdf(missing, tmp_path / "pdf", soffice="C:/fake/soffice.exe")

def test_convert_to_pdf_no_soffice(tmp_path):
    fake_docx = tmp_path / "test.docx"
    fake_docx.touch()
    with pytest.raises(RuntimeError):
        convert_to_pdf(fake_docx, tmp_path / "pdf", soffice=None)


def test_find_libreoffice_from_which(monkeypatch):

    monkeypatch.setattr(shutil, "which", lambda name: "C:/fake/soffice.exe")
    assert find_Libre_Office() == "C:/fake/soffice.exe"

def test_convert_to_pdf_success(tmp_path,monkeypatch):
    fake_docx = tmp_path / "test.docx"
    fake_docx.touch()

    def fake_run(command, *args, **kwargs):
        return SimpleNamespace(returncode=0, stderr="")

    monkeypatch.setattr(subprocess, "run", fake_run)

    result = convert_to_pdf(fake_docx, tmp_path / "pdf", soffice="C:/fake/soffice.exe")
    assert result == tmp_path / "pdf" / "test.pdf"
     

data = {
   "start_date": "01.02.2026",
    "work_place": "Warszawa",
    "name": "Jan",
    "surname": "Kowalski",
    "street": "Marszałkowska",
    "house_nr": "10",
    "apartment_nr": "5",
    "postal_code": "00-001",
    "locality": "Warszawa",
    "pesel": "90010112345",
    "passport": "AB1234567",
    "citizenship": "UA",
    "father_name": "Petro",
    "mother_name": "Olena",
    "birth_date": "01.01.1990",
    "birth_place": "Kyiv",
    "payments_number": "PL12345678901234567890123456",
    "email": "jan.kowalski@example.com",
    "rate": "35.0",
    "kontragent": "Firma ABC Sp. z o.o.",
    "referral_date": "25.01.2026",
    "position": "Pracownik magazynowy",
    "spolka": "Agencja Pracy XYZ Sp. z o.o.",
    "nip": "1234567890",
    "krs": "0000123456",
    "regon": "123456789",
    "kraz": "12345",
    "representative": "Anna Nowak",
    "representative_position": "Prezes Zarządu",
}

# give ability to change something without creating new dictionary
def make_valid_row(**overrides):
    row_data = data.copy()
    row_data.update(overrides)
    return [row_data[key] for key in FIELD_RULES]

def test_empty_name():
    row = make_valid_row(name=" ")
    is_valid,cleaned,errors = validate_row(row)
    assert is_valid is True
    assert errors == []
    assert cleaned["name"] == BLANK

def test_empty_nip():
    row = make_valid_row(nip=" ")
    is_valid,cleaned,errors = validate_row(row)
    assert is_valid is False
    assert any("nip" in err for err in errors)
    

def test_format_nip():
    row = make_valid_row(nip="12345")
    is_valid,cleaned,errors = validate_row(row)
    assert is_valid is False
    assert any("nip" in err for err in errors)
    
def test_strip_nip_chars():
    row = make_valid_row(nip="123-456-78-90")
    is_valid,cleaned,errors = validate_row(row)
    assert is_valid is True
    assert errors ==[]
    assert cleaned["nip"] == "1234567890"
    
def test_low_rate():
    row = make_valid_row(rate=29.4)
    is_valid,cleaned,errors = validate_row(row)
    assert is_valid is False
    assert any("is below" in err for err in errors) 
    