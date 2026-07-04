import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motivehub.settings')
django.setup()

from store.models import CarPart

# Get ALL products with "mirror" in name or category
mirrors = CarPart.objects.filter(name__icontains='mirror')

with open('mirror_products.txt', 'w', encoding='utf-8') as f:
    f.write(f"Total mirror products: {mirrors.count()}\n\n")
    for m in mirrors:
        f.write(f"ID: {m.id}\n")
        f.write(f"Name: {m.name}\n")
        f.write(f"Category: [{m.part_category}]\n")
        f.write(f"Stock: {m.stock}\n")
        f.write("-" * 50 + "\n")

print("Saved to mirror_products.txt")
