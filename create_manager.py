# create_manager.py - create a manager user and assign them to a restaurant
# Usage (after migrations and seed_data):
#   python create_manager.py --username manager --email manager@example.com --password secret123
import os, django, argparse
os.environ.setdefault('DJANGO_SETTINGS_MODULE','tablefinder.settings')
django.setup()
from django.contrib.auth.models import User
from restaurants.models import Restaurant, RestaurantManager

parser = argparse.ArgumentParser()
parser.add_argument('--username', default='manager')
parser.add_argument('--email', default='manager@example.com')
parser.add_argument('--password', default='manager123')
parser.add_argument('--restaurant', type=int, default=1, help='Restaurant ID to manage (default 1)')
args = parser.parse_args()

if User.objects.filter(username=args.username).exists():
    print('User exists, updating password and email.')
    u = User.objects.get(username=args.username)
    u.set_password(args.password)
    u.email = args.email
    u.save()
else:
    print('Creating user...')
    u = User.objects.create_user(username=args.username, email=args.email, password=args.password)
try:
    r = Restaurant.objects.get(id=args.restaurant)
except Restaurant.DoesNotExist:
    print('Restaurant id', args.restaurant, 'not found. Please run seed_data.py first.')
    exit(1)
# create or update manager profile
pm, created = RestaurantManager.objects.get_or_create(user=u, defaults={'restaurant':r})
if not created:
    pm.restaurant = r
    pm.save()
print('Manager user', u.username, 'assigned to restaurant', r.name)
