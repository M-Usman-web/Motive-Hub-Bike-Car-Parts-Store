from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name




class SubCategory(models.Model):
    category = models.ForeignKey(
        Category,
        related_name="subcategories",
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=255)
    company = models.CharField(max_length=255, default='', blank=True)

    def __str__(self):
        if self.company:
            return f"{self.category.name} → {self.name} ({self.company})"
        return f"{self.category.name} → {self.name}"


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, default='')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    image = models.ImageField(upload_to='product_images/', default='', blank=True)
    size = models.CharField(max_length=100, default='', blank=True)
    description = models.TextField(default='', blank=True)
    stock = models.IntegerField(default=0)


class BikePart(models.Model):

    BIKE_MODEL_CHOICES = [
        ('70', '70'),
        ('125', '125'),
    ]

    PART_CATEGORY_CHOICES = [
        ('Seat', 'Seat'),
        ('Meter', 'Meter'),
        ('Headlight', 'Headlight'),
        ('Fuel Tank', 'Fuel Tank'),
        ('Indicators', 'Indicators'),
        ('Backlight', 'Backlight'),
        ('Rear Tyre', 'Rear Tyre'),
        ('Front Tyre', 'Front Tyre'),
        ('Silencer', 'Silencer'),
        ('Chain Set', 'Chain Set'),
        ('Mudguard', 'Mudguard'),
    ]

    name = models.CharField(max_length=100)
    bike_model = models.CharField(max_length=10, choices=BIKE_MODEL_CHOICES)
    part_category = models.CharField(max_length=50, choices=PART_CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    brand = models.CharField(max_length=50, default="Unknown")
    image = models.CharField(max_length=200)
    stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.bike_model}"


class CarPart(models.Model):
    CAR_MODEL_CHOICES = [
        ('Sedan', 'Sedan'),
        ('Hatchback', 'Hatchback'),
        ('SUV', 'SUV'),
    ]

    PART_CATEGORY_CHOICES = [
        ('headlight', 'Headlight'),
        ('frontBumper', 'Front Bumper'),
        ('frontWheel', 'Front Wheel'),
        ('sideMirrorLeft', 'Side Mirror Left'),
        ('sideMirrorRight', 'Side Mirror Right'),
        ('tailLight', 'Tail Light'),
        ('frontDoor', 'Front Door'),
        ('Tyre', 'Tyre'),
        # Added new categories so Trunk and Back Door are separate
        ('backBumper', 'Back Bumper'),
        ('trunk', 'Trunk'),
         ('Alloy rims', 'Alloy rims'),
        ('hood', 'Hood'),
        ('backDoor', 'Back Door'),
    ]

    name = models.CharField(max_length=150)
    car_model = models.CharField(max_length=50, choices=CAR_MODEL_CHOICES, blank=True)
    part_category = models.CharField(max_length=50, choices=PART_CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    brand = models.CharField(max_length=80, default='Unknown', blank=True)
    image = models.CharField(max_length=200, blank=True)
    stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.car_model or 'Any'}"


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('canceled', 'Canceled'),
    ]
    
    customer_name = models.CharField(max_length=200, default='Unknown')
    customer_phone = models.CharField(max_length=20, default='0000000000')
    customer_email = models.EmailField(blank=True, default='')
    shipping_address = models.TextField(default='Unknown')
    city = models.CharField(max_length=100, default='Unknown')
    postal_code = models.CharField(max_length=20, default='00000')
    
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    item_type = models.CharField(max_length=20, default='product')  # 'product', 'bike_part', 'car_part'
    item_id = models.IntegerField(default=0)
    item_name = models.CharField(max_length=200, default='Unknown')
    item_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    quantity = models.IntegerField(default=1)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return f"{self.item_name} x {self.quantity}"

