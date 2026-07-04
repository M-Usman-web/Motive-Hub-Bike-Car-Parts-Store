import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motivehub.settings')
django.setup()

from store.models import CarPart

# Get tyres and rims
tyres = CarPart.objects.filter(name__icontains='tyre')
rims = CarPart.objects.filter(name__icontains='rim')

with open('tyres_rims_categories.txt', 'w', encoding='utf-8') as f:
    f.write("TYRES:\n")
    f.write("="*60 + "\n")
    for t in tyres:
        f.write(f"ID: {t.id}\n")
        f.write(f"Name: {t.name}\n")
        f.write(f"Category: [{t.part_category}]\n")
        f.write("-"*60 + "\n")
    
    f.write("\n\nRIMS:\n")
    f.write("="*60 + "\n")
    for r in rims:
        f.write(f"ID: {r.id}\n")
        f.write(f"Name: {r.name}\n")
        f.write(f"Category: [{r.part_category}]\n")
        f.write("-"*60 + "\n")

print("Saved to tyres_rims_categories.txt")
