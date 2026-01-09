import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()
from store.models import Product

descriptions = {
    'Headphones': "Experience crystal-clear sound with these premium wireless headphones. Featuring active noise cancellation, a 30-hour battery life, and ultra-comfortable ear cushions, they are perfect for long commutes, work, or gaming sessions. Connect seamlessly via Bluetooth 5.0 and enjoy deep bass and crisp highs.",
    'Laptop': "Dominate your favorite games with this high-performance gaming laptop. Equipped with the latest NVIDIA RTX 40-series graphics card, a lightning-fast Intel Core i9 processor, and a buttery-smooth 144Hz display. The sleek aluminum chassis keeps it cool under pressure, while the RGB backlit keyboard lets you customize your battle station.",
    'Camera': "Capture life's best moments in stunning detail with this professional DSLR camera. Boasting a 24.2 MP full-frame sensor, 4K video recording capabilities, and advanced autofocus tracking. Whether you are a beginner or a pro, the intuitive controls and weather-sealed body make it the ultimate companion for travel and photography.",
    'Shoes': "Step up your running game with these ultra-lightweight performance shoes. Designed with breathable mesh technology and responsive foam cushioning, they provide maximum energy return with every stride. The durable rubber outsole ensures superior traction on both wet and dry surfaces."
}

for name, desc in descriptions.items():
    try:
        p = Product.objects.get(name=name)
        p.description = desc
        p.save()
        print(f"Updated description for {name}")
    except Product.DoesNotExist:
        print(f"Product {name} not found")
