from django.contrib import admin

from .models import Category, SubCategory, Product, BikePart, CarPart, Order, OrderItem

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product)


@admin.register(BikePart)
class BikePartAdmin(admin.ModelAdmin):
    list_display = ('name', 'bike_model', 'part_category', 'brand', 'price', 'stock')
    list_filter = ('bike_model', 'part_category', 'brand')
    search_fields = ('name', 'brand')
    list_editable = ('price', 'stock')


@admin.register(CarPart)
class CarPartAdmin(admin.ModelAdmin):
    list_display = ('name', 'car_model', 'part_category', 'brand', 'price', 'stock')
    list_filter = ('car_model', 'part_category', 'brand')
    search_fields = ('name', 'brand')
    list_editable = ('price', 'stock')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('item_name', 'item_price', 'quantity', 'subtotal')
    can_delete = False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'get_products', 'total', 'status', 'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name', 'id', 'customer_phone')
    inlines = [OrderItemInline]
    
    def get_products(self, obj):
        return ", ".join([item.item_name for item in obj.items.all()])
    get_products.short_description = 'Products'
