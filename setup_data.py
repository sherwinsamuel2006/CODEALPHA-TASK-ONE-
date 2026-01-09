import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Product
from django.contrib.auth.models import User

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print("Superuser 'admin' created with password 'admin'")
else:
    print("Superuser 'admin' already exists")

# Create some products
products = [
    {'name': 'Headphones', 'price': 50.00, 'description': 'High quality wireless headphones'},
    {'name': 'Laptop', 'price': 1000.00, 'description': 'Powerful gaming laptop'},
    {'name': 'Camera', 'price': 300.00, 'description': 'DSLR Camera with 24MP sensor'},
    {'name': 'Shoes', 'price': 80.00, 'description': 'Running shoes'},
]

for p in products:
    item, created = Product.objects.get_or_create(name=p['name'], defaults={'price': p['price']})
    if created:
        print(f"Created product {p['name']}")
    else:
        print(f"Product {p['name']} already exists")

print("Data setup complete.")
