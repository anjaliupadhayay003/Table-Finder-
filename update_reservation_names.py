import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tablefinder.settings')
django.setup()
from restaurants.models import Reservation

try:
	r2 = Reservation.objects.get(id=3)
	r2.name = 'madhavi'
	r2.save()
	print("Set reservation 3 to 'madhavi'.")
except Reservation.DoesNotExist:
	print("Reservation with ID 3 not found.")

# Update all reservations with name 'madhavi' to 'seema'
Reservation.objects.filter(name='madhavi').update(name='seema')
print('Updated reservations from madhavi to seema.')
