import datetime

dob = datetime.date(2016, 4, 6)
today = datetime.date.today()

age = today.year - dob.year
print("You are ",age ,"years old🎂🎂🎆🎆")