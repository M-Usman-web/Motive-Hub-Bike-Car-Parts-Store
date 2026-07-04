import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motivehub.settings')
django.setup()

from store.models import CarPart
from django.db.models import Q

# Test the query
parts_qs = CarPart.objects.filter(
    Q(part_category__icontains='Mirror Left') | 
    Q(part_category__icontains='Mirror Right') |
    Q(part_category__iexact='sideMirrorLeft') |
    Q(part_category__iexact='sideMirrorRight')
)

print(f"Total parts found: {parts_qs.count()}")
for p in parts_qs:
    print(f"ID: {p.id}, Name: {p.name}, Category: [{p.part_category}]")
