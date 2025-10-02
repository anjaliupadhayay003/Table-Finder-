import os
import django
import random
from faker import Faker

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tablefinder.settings')
django.setup()

from restaurants.models import Restaurant, MenuItem, Review

fake = Faker('en_IN')

restaurant_names = [
    "Spice Garden", "Ocean View", "Royal Biryani", "Pasta Palace",
    "Curry House", "Grill & Chill", "Cafe Mocha", "Tandoori Treats",
    "Bombay Zaika", "Biryani Junction", "Flavors of Punjab", "Coastal Curry"
]

menu_items = [
    "Paneer Butter Masala", "Chicken Biryani", "Veg Pizza",
    "Masala Dosa", "Pasta Alfredo", "Cold Coffee", "Tandoori Chicken",
    "Dal Tadka", "Veg Thali", "Gulab Jamun", "Butter Naan"
]

reviews = [
    "Amazing food and quick service!",
    "The ambience was perfect for a family dinner.",
    "Great taste, but a bit expensive.",
    "Loved the desserts, will visit again.",
    "Service could be better, but food was excellent.",
    "Best place for authentic Indian food.",
    "Very hygienic and family-friendly restaurant."
]

# Some real Indian cities with approx coordinates
city_locations = {
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946),
    "Hyderabad": (17.3850, 78.4867),
    "Chennai": (13.0827, 80.2707),
    "Pune": (18.5204, 73.8567),
    "Kolkata": (22.5726, 88.3639)
}


def create_restaurants(n=20):
    print("Clearing old data...")
    Restaurant.objects.all().delete()
    MenuItem.objects.all().delete()
    Review.objects.all().delete()

    print(f"Creating {n} restaurants...")
    for _ in range(n):
        city = random.choice(list(city_locations.keys()))
        lat, lng = city_locations[city]

        # Add some randomness to coordinates so not all overlap
        latitude = lat + random.uniform(-0.02, 0.02)
        longitude = lng + random.uniform(-0.02, 0.02)

        name = random.choice(restaurant_names)
        slug = name.lower().replace(' ', '-') + '-' + str(random.randint(1000,9999))
        r = Restaurant.objects.create(
            name=name,
            slug=slug,
            cuisine=random.choice(["Indian", "Chinese", "Italian", "Mexican"]),
            city=city,
            price_level=random.choice([1, 2, 3]),
            description=fake.sentence(),
            location=fake.address(),
            latitude=latitude,
            longitude=longitude
        )

        # Add menu items
        for _ in range(random.randint(3, 7)):
            MenuItem.objects.create(
                restaurant=r,
                name=random.choice(menu_items),
                price=random.randint(100, 600)
            )

        # Add reviews
        for _ in range(random.randint(2, 5)):
            Review.objects.create(
                restaurant=r,
                rating=random.randint(3, 5),
                comment=random.choice(reviews)
            )

    print("Seeding complete ✅")


if __name__ == "__main__":
    create_restaurants(40)  # you can change number of restaurants
