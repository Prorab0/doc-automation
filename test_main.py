import pytest
from step4_main import validate_row

row= ("     ","Wójtowicz","10.05.2005", 31.40 ,"GE9645435")
row1= ("Piotr","   ","10.05.2005", 31.40 ,"GE9645435")
row2= ("Piotr","Wójtowicz"," ", 31.40 ,"GE9645435")
row3= ("Piotr","Wójtowicz"," 10.05.2005 ", 31.40 ,"GE9645435")
row4= ("Piotr","Wójtowicz","10.05.2005", 29.40 ,"GE9645435")
row5= ("Piotr","Wójtowicz","10.05.2005", 31.40 ," ")
row6= ("Piotr","Wójtowicz","10.05.2005", 31.40 ,"GE964")

def test_empty_name():

    is_valid, cleaned, errors = validate_row(row)
    assert  is_valid is False
    assert "name is empty" in errors

def test_empty_surname():

    is_valid, cleaned, errors = validate_row(row1)
    assert  is_valid is False
    assert "surname is empty" in errors

def test_empty_birth_date():

    is_valid, cleaned, errors = validate_row(row2)
    assert  is_valid is False
    assert "birth date is empty" in errors
def test_birth_date_space():
    
    is_valid, cleaned, errors = validate_row(row3)
    assert  is_valid is True
    assert errors == []

def test_low_rate():
    
    is_valid, cleaned, errors = validate_row(row4)
    assert  is_valid is False

    assert any("is below" in err for err in errors)

def test_passport_number_empty():

    is_valid, cleaned, errors = validate_row(row5)
    assert  is_valid is False
    assert "passport number is empty" in errors

def test_passport_number_length():

    is_valid, cleaned, errors = validate_row(row6)
    assert  is_valid is False
    assert "passport number length is incorrect" in errors
