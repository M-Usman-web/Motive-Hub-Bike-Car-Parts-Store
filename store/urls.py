from django.urls import path
from django.shortcuts import render
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # --- CATEGORY ROUTES ---
    path('categories/', views.categories_all, name='categories_all'),
    path('categories/<int:category_id>/', views.subcategories, name='subcategories'),
    path('subcategory/<int:sub_id>/', views.products, name='products'),
    # --- PRODUCT ROUTES ---
    path('products/', views.products_all, name='products_all'),
    path('product/add/', views.add_product, name='add_product'),
    path('product/edit/<int:id>/', views.edit_product, name='edit_product'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    # -- About us
    path('about-us/', views.about_us, name='about_us'),
    # AJAX
    path('api/get-subcategories/', views.get_subcategories, name='get_subcategories'),
    path("get-parts/", views.get_parts, name="get_parts"),
    # --- MISC / PAGES ---
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    # VEHICLE LANDING
    path('car-parts/', views.car_landing, name='car_landing'),
    path("bike-parts/", views.bike_parts, name="bike_parts"),
    path('search-bike-parts/', views.search_bike_parts, name='search_bike_parts'),
    path('search-car-parts/', views.search_car_parts, name='search_car_parts'),
    # --- CART ---
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<str:item_type>/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<str:item_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('cart/remove/<str:id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/dropdown/', views.cart_dropdown, name='cart_dropdown'),
    path('checkout/', views.checkout, name='checkout'),
    path('stripe-checkout/', views.stripe_checkout, name='stripe_checkout'),
    path('order-success/', views.stripe_order_success, name='order_success'),
    path('payment-failed/', lambda request: render(request, 'store/payment_failed.html'), name='payment_failed'),
    # --- ADMIN ---
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/products/', views.admin_products, name='admin_products'),
    path('admin-dashboard/products/add/', views.admin_add_product, name='admin_add_product'),
    path('admin-dashboard/products/edit/<str:product_type>/<int:product_id>/', views.admin_edit_product, name='admin_edit_product'),
    path('admin-dashboard/products/delete/<str:product_type>/<int:product_id>/', views.admin_delete_product, name='admin_delete_product'),
    path('admin-dashboard/orders/', views.admin_orders, name='admin_orders'),
    path('admin-dashboard/orders/<int:order_id>/', views.admin_order_detail, name='admin_order_detail'),
    path('admin-dashboard/orders/update/<int:id>/', views.update_order_status, name='update_order_status'),
    path('admin-dashboard/orders/delete/<int:id>/', views.delete_order, name='delete_order'),
    path('admin-dashboard/orders/delete-bulk/', views.delete_bulk_orders, name='delete_bulk_orders'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
]
