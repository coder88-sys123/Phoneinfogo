import pyfiglet

text = pyfiglet.figlet_format("Phoneinfoga")
print(text)

import phonenumbers
from phonenumbers import geocoder
from phonenumbers import carrier

a = input("Enter the phone number")
phone_number = phonenumbers.parse(a)

print(geocoder.description_for_number(phone_number, 'en'))
print(carrier.name_for_number(phone_number, 'en'))
