import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()
from store.models import Product

mapping = {
    'Headphones': 'headphones.png',
    'Laptop': 'laptop.png',
    'Camera': 'camera.png',
    'Shoes': 'shoes.png'
}

for name, filename in mapping.items():
    try:
        p = Product.objects.get(name=name)
        p.image = filename
        p.save()
        print(f"Updated {name}")
    except Product.DoesNotExist:
        print(f"Product {name} not found")
