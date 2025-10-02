import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tablefinder.settings')
django.setup()
from django.contrib.auth.models import User
from restaurants.models import Restaurant, RestaurantManager

user = User.objects.get(username='anjalilupadhayay003@gmail.com')
rest = Restaurant.objects.first()  # Assign to the first restaurant, change as needed
RestaurantManager.objects.create(user=user, restaurant=rest)
print(f"Assigned {user.username} as manager to {rest.name}")
