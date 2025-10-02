import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tablefinder.settings')
django.setup()
from django.contrib.auth.models import User
from restaurants.models import Restaurant, Reservation
from datetime import date, time

restaurants = Restaurant.objects.all()
for rest in restaurants:
    Reservation.objects.create(
        restaurant=rest,
        user=None,
        name='Anjali',
        email='anjali@example.com',
        phone='1234567890',
        party_size=2,
        date=date.today(),
        time=time(19, 0),
        status='booked'
    )
    Reservation.objects.create(
        restaurant=rest,
        user=None,
        name='Seema',
        email='seema@example.com',
        phone='9876543210',
        party_size=4,
        date=date.today(),
        time=time(20, 30),
        status='booked'
    )
print('Sample reservations added for all restaurants.')
