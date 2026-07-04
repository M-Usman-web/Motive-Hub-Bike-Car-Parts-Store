import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motivehub.settings')
django.setup()

from store.models import CarPart

# Get ALL products with "mirror" in name or category
mirrors = CarPart.objects.filter(name__icontains='mirror')

print(f"Total mirror products: {mirrors.count()}\n")
for m in mirrors:
    print(f"ID: {m.id}")
    print(f"Name: {m.name}")
    print(f"Category: [{m.part_category}]")
    print(f"Stock: {m.stock}")
    print("-" * 50)
