import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()
from store.models import Product

new_products = [
    {
        'name': 'Smart Watch',
        'price': 199.00,
        'description': 'Stay connected and track your fitness with this advanced smart watch. Features include heart rate monitoring, GPS, sleep tracking, and a vibrant OLED display. Receive notifications, take calls, and control your music right from your wrist.',
        'image': 'smart_watch.png'
    },
    {
        'name': 'Tablet',
        'price': 450.00,
        'description': 'A versatile tablet perfect for work and play. With a stunning 10-inch display, powerful processor, and all-day battery life, it is great for streaming movies, reading e-books, or sketching your next big idea. Includes stylus support.',
        'image': 'tablet.png'
    },
    {
        'name': 'Gaming Mouse',
        'price': 49.99,
        'description': 'Precision gaming mouse with adjustable DPI and programmable buttons. Ergonomic design ensures comfort during marathon gaming sessions. Customize the RGB lighting to match your setup.',
        'image': 'gaming_mouse.png'
    }
]

for p in new_products:
    product, created = Product.objects.get_or_create(name=p['name'], defaults={
        'price': p['price'],
        'description': p['description'],
        'image': p['image']
    })
    if created:
        print(f"Created {p['name']}")
    else:
        # Update existing if needed
        product.image = p['image']
        product.description = p['description']
        product.price = p['price']
        product.save()
        print(f"Updated {p['name']}")
