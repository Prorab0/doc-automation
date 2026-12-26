from datetime import date

MIN_RATE = 31.40 # Minimum hourly rate for umowa zlecenia
workers= [
    {"name": "Maks","surname": "Jonson","birth_date": date(1974,5,12),"rate": 31.40},
    {"name": "Piotr","surname": "Skaliński","birth_date": date(1979,7,15),"rate": 29.40},
    {"name": "Andrzej","surname": "Kowalski","birth_date": date(1993,9,1),"rate": 30.40}
]


for person in workers:
    # Check if rate is less than MIN_RATE
    if person["rate"]< MIN_RATE :
        print(f"ERROR for {person['name']} {person['surname']} rate {person['rate']} is below {MIN_RATE}")
    else: 
        print(f"Data for person Name {person['name']} , Surname {person['surname']} , Birth Date {person['birth_date']} , Cost per hour {person['rate']}")

