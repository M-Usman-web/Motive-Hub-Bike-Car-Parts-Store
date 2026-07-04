# Show order info on success page after Stripe payment
def stripe_order_success(request):
    # Try to get order_id from multiple sources
    order_id = request.GET.get('order_id') or request.session.get('last_order_id')
    
    print(f"[SUCCESS_PAGE] GET order_id: {request.GET.get('order_id')}")
    print(f"[SUCCESS_PAGE] SESSION order_id: {request.session.get('last_order_id')}")
    print(f"[SUCCESS_PAGE] Using order_id: {order_id}")
    
    # Show all orders in DB
    all_order_ids = list(Order.objects.all().values_list('id', flat=True))
    print(f"[SUCCESS_PAGE] Orders in DB: {all_order_ids}")
    
    order = None
    error_message = None
    
    if order_id:
        try:
            order_id = int(order_id)
            order = Order.objects.get(id=order_id)
            print(f"[SUCCESS_PAGE] Order found: #{order.id} - {order.customer_name}")
        except (ValueError, TypeError):
            print(f"[SUCCESS_PAGE] ValueError/TypeError: {order_id}")
            error_message = "Invalid order ID."
        except Order.DoesNotExist:
            print(f"[SUCCESS_PAGE] Order #{order_id} NOT in DB")
            error_message = "Order not found. Please contact support."
        except Exception as e:
            print(f"[SUCCESS_PAGE] Error: {e}")
            error_message = f"Error retrieving order: {str(e)}"
    else:
        print("[SUCCESS_PAGE] No order_id found")
        error_message = "Order ID missing. Please refresh or contact support."
    
    # Clear cart after payment attempt
    if 'cart' in request.session:
        request.session['cart'] = {}
    if 'last_order_id' in request.session:
        del request.session['last_order_id']
    request.session.modified = True
    
    return render(request, 'store/order_success.html', {'order': order, 'error_message': error_message})
import stripe
from django.shortcuts import render
from django.conf import settings
from django.shortcuts import redirect

# Stripe Checkout view
def stripe_checkout(request):
    stripe.api_key = settings.STRIPE_SECRET_KEY
    order_id = request.session.get('last_order_id')
    from .models import Order
    
    print(f"[STRIPE_CHECKOUT] Retrieved order_id from session: {order_id}")
    
    if not order_id:
        print("[STRIPE_CHECKOUT] ERROR: No order_id in session")
        return render(request, 'store/order_success.html', {
            'order': None,
            'error_message': 'Order not found. Please go back and try again.'
        })
    
    try:
        order = Order.objects.get(id=order_id)
        print(f"[STRIPE_CHECKOUT] Order found in DB: #{order.id} - {order.customer_name}")
    except Order.DoesNotExist:
        print(f"[STRIPE_CHECKOUT] ERROR: Order #{order_id} does not exist in DB")
        all_orders = Order.objects.all().values_list('id', flat=True)
        print(f"[STRIPE_CHECKOUT] Orders in DB: {list(all_orders)}")
        return render(request, 'store/order_success.html', {
            'order': None,
            'error_message': 'Order not found in database. Please contact support.'
        })
    except Exception as e:
        print(f"[STRIPE_CHECKOUT] ERROR: {e}")
        return render(request, 'store/order_success.html', {
            'order': None,
            'error_message': f'Error: {str(e)}'
        })
    
    try:
        # Ensure order ID is valid
        if not order.id:
            raise ValueError("Order ID is empty")
        
        amount = int(float(order.total) * 100)  # Stripe expects amount in cents
        if amount <= 0:
            raise ValueError(f"Invalid amount: {amount}")
        
        description = f'Order #{order.id} for {order.customer_name}'
        
        # Build success URL with order_id parameter
        success_url = request.build_absolute_uri(f'/order-success/?order_id={order.id}')
        cancel_url = request.build_absolute_uri('/payment-failed/')
        
        print(f"[STRIPE_CHECKOUT] Creating Stripe session with order_id={order.id}, success_url={success_url}")
        
        # Create Stripe session
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'pkr',
                    'product_data': {
                        'name': description,
                    },
                    'unit_amount': amount,
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=success_url,
            cancel_url=cancel_url,
        )
        
        print(f"[STRIPE_CHECKOUT] Stripe session created: {session.id}")
        # Redirect to Stripe checkout
        return redirect(session.url)
        
    except ValueError as e:
        print(f"[STRIPE_CHECKOUT] ValueError: {e}")
        return render(request, 'store/order_success.html', {
            'order': None,
            'error_message': f'Invalid order data: {str(e)}'
        })
    except Exception as e:
        print(f"[STRIPE_CHECKOUT] Stripe error: {e}")
        return render(request, 'store/order_success.html', {
            'order': None,
            'error_message': f'Stripe error: {str(e)}'
        })
import stripe
from django.conf import settings

# Example Stripe payment view
def stripe_payment(request):
    stripe.api_key = settings.STRIPE_SECRET_KEY
    # Example: create a payment intent (replace amount and currency as needed)
    intent = stripe.PaymentIntent.create(
        amount=1000,  # amount in smallest currency unit (e.g., cents)
        currency='pkr',
        metadata={'integration_check': 'accept_a_payment'}
    )
    return render(request, 'store/stripe_payment.html', {
        'client_secret': intent.client_secret,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY
    })
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.db.models import Q
from .models import Category, SubCategory, Product, BikePart, CarPart, Order, OrderItem
from .forms import ProductForm
from decimal import Decimal
import re
import difflib
from django.contrib.auth.models import User


# --- CART HELPER ---
def get_cart_context(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for item_id, item_data in cart.items():
        price = float(item_data['price'])
        quantity = item_data['quantity']
        total = price * quantity
        total_price += total
        
        cart_items.append({
            'id': item_id,
            'name': item_data['name'],
            'price': price,
            'quantity': quantity,
            'image': item_data['image'],
            'total': total,
            'vendor': item_data.get('vendor', 'MotiveHub'),
            'sku': item_data.get('sku', 'N/A')
        })
    
    return {
        'cart_items': cart_items,
        'total_price': total_price,
        'cart_count': len(cart_items)
    }

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})

def home(request):
    products = Product.objects.all()
    bike_parts = BikePart.objects.all()
    car_parts = CarPart.objects.all()
    
    context = {
        'products': products,
        'bike_parts': bike_parts,
        'car_parts': car_parts,
    }
    context.update(get_cart_context(request))

    return render(request, 'store/home.html', context)

def about_us(request):
    context = get_cart_context(request)
    return render(request, 'store/about_us.html', context)

def categories_all(request):
    categories = Category.objects.all()
    return render(request, 'store/categories.html', {
        'categories': categories
    })
def contact(request):
    context = get_cart_context(request)
    return render(request, 'store/contact.html', context)

def login_view(request):
    context = get_cart_context(request)
    return render(request, 'store/login.html', context)

def signup(request):
    context = get_cart_context(request)
    return render(request, 'store/sign.html', context)

def subcategories(request, category_id):
    subs = SubCategory.objects.filter(category_id=category_id)
    return render(request, 'store/subcategories.html', {'subs': subs})


def products(request, sub_id):
    products = Product.objects.filter(subcategory_id=sub_id)
    return render(request, 'store/products.html', {'products': products})


def products_all(request):
    products = Product.objects.all()
    return render(request, 'store/products.html', {'products': products})


def bike_parts(request):
    context = get_cart_context(request)
    return render(request, 'store/bike_parts.html', context)


def car_landing(request):
    context = get_cart_context(request)
    return render(request, 'store/car_page.html', context)

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('add_product')
    else:
        form = ProductForm()

    return render(request, 'store/add_product.html', {'form': form})

def edit_product(request, id):
    return HttpResponse(f"Edit product page - ID: {id}")

def get_subcategories(request):
    category_id = request.GET.get('category_id')
    if category_id:
        # include company so template can display brand/company for selected subcategory
        subcategories = SubCategory.objects.filter(category_id=category_id).values('id', 'name', 'company')
        return JsonResponse(list(subcategories), safe=False)
    return JsonResponse([], safe=False)

def get_parts(request):
    category = request.GET.get("category")
    part_type = request.GET.get("type")  # 'car' or 'bike'

    parts_qs = []

    if part_type == 'car':
        # Special handling for sideMirror - return both left and right
        if category and category.lower() in ['sidemirror', 'sidemirrorleft', 'sidemirrorright']:
            parts_qs = CarPart.objects.filter(
                Q(part_category__icontains='Mirror Left') | 
                Q(part_category__icontains='Mirror Right') |
                Q(part_category__iexact='sideMirrorLeft') |
                Q(part_category__iexact='sideMirrorRight')
            )
        # Special handling for Tyre - show all tyre products
        elif category and category.lower() == 'tyre':
            parts_qs = CarPart.objects.filter(
                Q(part_category__iexact='Tyre') |  # Trust the explicit category
                (
                    Q(part_category__in=['frontWheel', 'rearWheel']) & 
                    Q(name__icontains='Tyre')  # Only check name for legacy categories
                )
            )
            
        # Special handling for Alloy Rim - show only rim products
        elif category and category.lower() == 'alloy rim':
            parts_qs = CarPart.objects.filter(
                Q(part_category__iexact='Alloy rims') |  # Trust the explicit category
                (
                    Q(part_category__iexact='rearWheel') & 
                    Q(name__icontains='Rim')  # Only check name for legacy categories
                )
            )
        else:
            # Standard category filtering
            parts_qs = CarPart.objects.filter(part_category__iexact=category)
    elif part_type == 'bike':
        parts_qs = BikePart.objects.filter(part_category__iexact=category)
    else:
        # Fallback logic (legacy behavior, but improved)
        # Try to find matching CarPart entries first
        car_parts = CarPart.objects.filter(part_category__iexact=category)
        if car_parts.exists():
            parts_qs = car_parts
        else:
            # Fallback to bike parts
            parts_qs = BikePart.objects.filter(part_category__iexact=category)

    parts_list = []
    for p in parts_qs:
        # unify response fields for frontend
        image_val = ''
        try:
            image_val = p.image.url
        except Exception:
            # if image is a CharField or no .url, use the raw value
            image_val = str(getattr(p, 'image', '') )

        parts_list.append({
            'id': p.id,
            'name': p.name,
            'brand': getattr(p, 'brand', ''),
            'price': getattr(p, 'price', 0),
            'image': image_val,
            'stock': getattr(p, 'stock', 0),
            'model': getattr(p, 'car_model', getattr(p, 'bike_model', '')),
        })

    return JsonResponse({'parts': parts_list})

def search_bike_parts(request):
    model = request.GET.get("model", "")
    search = request.GET.get("search", "")

    parts = BikePart.objects.all()
    
    # Filter by model
    if model:
        parts = parts.filter(bike_model=model)

    # If search term is provided
    if search:
        search_clean = search.strip()
        if len(search_clean) < 3:
            parts = BikePart.objects.none()
        else:
            # 1. First try exact/regex match (fastest)
            regex_matches = parts.filter(name__iregex=r'(^|\s)' + re.escape(search_clean))
            
            if regex_matches.exists():
                parts = regex_matches
            else:
                # 2. If no exact match, try fuzzy match
                # Get all part names and IDs to compare in Python
                # Note: This is okay for small-medium datasets. For large datasets, use Postgres Trigram or similar.
                all_parts = list(parts.values('id', 'name'))
                matched_ids = []
                
                search_lower = search_clean.lower()
                
                for p in all_parts:
                    name_words = p['name'].lower().split()
                    is_match = False
                    
                    # Check each word in the product name against the search term
                    for word in name_words:
                        # Use SequenceMatcher to get similarity ratio
                        ratio = difflib.SequenceMatcher(None, search_lower, word).ratio()
                        
                        # Dynamic threshold based on word length
                        if len(word) <= 3:
                            # For short words, require higher similarity AND containment to avoid false positives
                            # e.g. "seot" vs "set" (ratio ~0.86) -> Should Fail
                            # "nutt" vs "nut" (ratio ~0.86) -> Should Pass (contains)
                            if ratio >= 0.85 and (word in search_lower or search_lower in word):
                                is_match = True
                                break
                        else:
                            # Standard threshold for longer words
                            # "taok" vs "tank" (ratio 0.75) -> Pass
                            if ratio >= 0.7: 
                                is_match = True
                                break
                    
                    if is_match:
                        matched_ids.append(p['id'])
                
                if matched_ids:
                    parts = parts.filter(id__in=matched_ids)
                else:
                    parts = BikePart.objects.none()

    data = []
    for p in parts:
        data.append({
            "id": p.id,
            "name": p.name,
            "brand": p.brand,
            "price": p.price,
            "image": str(p.image),
            "stock": p.stock,
            "category": p.part_category,
            "model": p.bike_model,
        })

    return JsonResponse({"parts": data})

def search_car_parts(request):
    model = request.GET.get("model", "")
    search = request.GET.get("search", "")

    parts = CarPart.objects.all()
    
    # Filter by model
    if model:
        parts = parts.filter(car_model=model)

    # If search term is provided
    if search:
        search_clean = search.strip()
        if len(search_clean) < 3:
            parts = CarPart.objects.none()
        else:
            # 1. First try exact/regex match (fastest)
            # Allow matching start of string, whitespace, hyphen, or underscore
            regex_matches = parts.filter(name__iregex=r'(^|[\s\-_])' + re.escape(search_clean))
            
            if regex_matches.exists():
                parts = regex_matches
            else:
                # 2. If no exact match, try fuzzy match
                all_parts = list(parts.values('id', 'name'))
                matched_ids = []
                
                search_lower = search_clean.lower()
                
                for p in all_parts:
                    # Normalize name: replace hyphens/underscores with spaces, then split
                    name_normalized = p['name'].replace('-', ' ').replace('_', ' ')
                    name_words = name_normalized.lower().split()
                    is_match = False
                    
                    # Check each word in the product name against the search term
                    for word in name_words:
                        ratio = difflib.SequenceMatcher(None, search_lower, word).ratio()
                        
                        # Dynamic threshold based on word length
                        if len(word) <= 3:
                            if ratio >= 0.85 and (word in search_lower or search_lower in word):
                                is_match = True
                                break
                        else:
                            if ratio >= 0.7: 
                                is_match = True
                                break
                    
                    if is_match:
                        matched_ids.append(p['id'])
                
                if matched_ids:
                    parts = parts.filter(id__in=matched_ids)
                else:
                    parts = CarPart.objects.none()

    data = []
    for p in parts:
        data.append({
            "id": p.id,
            "name": p.name,
            "brand": getattr(p, 'brand', ''),
            "price": p.price,
            "image": str(p.image),
            "stock": p.stock,
            "category": p.part_category,
            "model": p.car_model,
        })

    return JsonResponse({"parts": data})

# --- CART VIEWS ---

def cart_detail(request):
    context = get_cart_context(request)
    return render(request, 'store/cart.html', context)

def cart_dropdown(request):
    context = get_cart_context(request)
    return render(request, 'store/cart_dropdown.html', context)

def add_to_cart(request, item_type, id):
    cart = request.session.get('cart', {})
    
    # Create a unique key combining type and ID
    cart_key = f"{item_type}_{id}"
    
    if cart_key in cart:
        cart[cart_key]['quantity'] += 1
    else:
        if item_type == 'product':
            item = get_object_or_404(Product, id=id)
            image_url = item.image.url if item.image else ''
        elif item_type == 'bike_part':
            item = get_object_or_404(BikePart, id=id)
            # BikePart image is a CharField or URL
            image_url = str(item.image)
            if not image_url.startswith('/static/') and not image_url.startswith('http'):
                 image_url = f'/static/{image_url}'
        elif item_type == 'car_part':
            item = get_object_or_404(CarPart, id=id)
            # CarPart image is a CharField or URL
            image_url = str(item.image)
            if not image_url.startswith('/static/') and not image_url.startswith('http'):
                 image_url = f'/static/{image_url}'
        else:
            return redirect('home')

        cart[cart_key] = {
            'name': item.name,
            'price': str(item.price),
            'image': image_url,
            'quantity': 1,
            'vendor': getattr(item, 'brand', 'MotiveHub'),
            'sku': f'{item_type[:2].upper()}-{item.id}'
        }
    
    request.session['cart'] = cart
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': len(cart),
            'message': 'Item added to cart'
        })

    # Redirect to the same page (referer) or home if not available
    return redirect(request.META.get('HTTP_REFERER', 'home'))

def update_cart(request, item_id, action):
    cart = request.session.get('cart', {})
    
    if item_id in cart:
        if action == 'add':
            cart[item_id]['quantity'] += 1
        elif action == 'remove':
            cart[item_id]['quantity'] -= 1
            if cart[item_id]['quantity'] <= 0:
                del cart[item_id]
    
    request.session['cart'] = cart
    return redirect('cart_detail')

def remove_from_cart(request, id):
    # id here is actually the cart_key (e.g., product_1)
    # But wait, the template passes `item.id` which is the key in the dict
    cart = request.session.get('cart', {})
    
    if id in cart:
        del cart[id]
        request.session['cart'] = cart
        
    return redirect('cart_detail')


def checkout(request):
    cart_context = get_cart_context(request)
    
    if request.method == 'POST':
        # Get form data
        customer_name = request.POST.get('customer_name')
        customer_phone = request.POST.get('customer_phone')
        customer_email = request.POST.get('customer_email', '')
        shipping_address = request.POST.get('shipping_address')
        city = request.POST.get('city')
        
        # Get cart data
        cart = request.session.get('cart', {})
        if not cart:
            return redirect('cart_detail')
        
        # Calculate totals
        subtotal = Decimal(str(cart_context['total_price']))
        shipping_cost = Decimal('0')  # Free shipping
        total = subtotal + shipping_cost
        
        # Create Order
        order = Order.objects.create(
            customer_name=customer_name,
            customer_phone=customer_phone,
            customer_email=customer_email,
            shipping_address=shipping_address,
            city=city,
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            total=total,
            status='pending'
        )
        print(f"[CHECKOUT] Order created with ID: {order.id}, Customer: {customer_name}")
        
        # Verify order was saved to database
        try:
            saved_order = Order.objects.get(id=order.id)
            print(f"[CHECKOUT] Order verified in DB: #{saved_order.id}")
        except Order.DoesNotExist:
            print(f"[CHECKOUT] ERROR: Order #{order.id} NOT found in DB after create!")
            raise
        
        # Create OrderItems and reduce stock
        for item_id, item_data in cart.items():
            # Parse item type and ID from cart key (e.g., "product_1" -> "product", 1)
            item_type, actual_id = item_id.rsplit('_', 1)
            actual_id = int(actual_id)
            
            # Create order item
            OrderItem.objects.create(
                order=order,
                item_type=item_type,
                item_id=actual_id,
                item_name=item_data['name'],
                item_price=Decimal(str(item_data['price'])),
                quantity=item_data['quantity'],
                subtotal=Decimal(str(item_data['price'])) * item_data['quantity']
            )
            
            # Reduce stock from backend
            try:
                if item_type == 'product':
                    product = Product.objects.get(id=actual_id)
                    product.stock = max(0, product.stock - item_data['quantity'])
                    product.save()
                elif item_type == 'bike_part':
                    bike_part = BikePart.objects.get(id=actual_id)
                    bike_part.stock = max(0, bike_part.stock - item_data['quantity'])
                    bike_part.save()
                elif item_type == 'car_part':
                    car_part = CarPart.objects.get(id=actual_id)
                    car_part.stock = max(0, car_part.stock - item_data['quantity'])
                    car_part.save()
            except Exception as e:
                print(f"Error reducing stock: {e}")
        
        payment_method = request.POST.get('payment_method')
        if payment_method == 'card':
            request.session['last_order_id'] = order.id
            request.session.modified = True
            print(f"[CHECKOUT] Saving order ID to session: {request.session['last_order_id']}")
            # Do NOT clear cart yet; clear after successful payment
            return redirect('stripe_checkout')
        else:
            # Clear cart only after successful COD order
            request.session['cart'] = {}
            return render(request, 'store/order_success.html', {'order': order})
    
    # GET request - show checkout form
    return render(request, 'store/checkout.html', cart_context)


# ===== ADMIN VIEWS =====

def admin_login_view(request):
    """Admin login with hardcoded credentials"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check hardcoded credentials
        if username == 'usman' and password == '@usman789':
            # Set admin session
            request.session['is_admin'] = True
            request.session['admin_username'] = username
            return redirect('admin_dashboard')
        else:
            # Invalid credentials
            context = get_cart_context(request)
            context['error'] = 'Invalid username or password'
            return render(request, 'store/admin_login.html', context)
    
    # GET request - show login form
    context = get_cart_context(request)
    return render(request, 'store/admin_login.html', context)


def admin_required(view_func):
    """Decorator to check if user is admin"""
    def wrapper(request, *args, **kwargs):
        if not request.session.get('is_admin'):
            return redirect('admin_login')
        return view_func(request, *args, **kwargs)
    return wrapper


@admin_required
def admin_dashboard(request):
    """Admin dashboard with statistics"""

    
    # Get statistics
    total_products = Product.objects.count() + BikePart.objects.count() + CarPart.objects.count()
    total_orders = Order.objects.count()
    total_users = User.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    
    context = {
        'admin_username': request.session.get('admin_username'),
        'total_products': total_products,
        'total_orders': total_orders,
        'total_users': total_users,
        'pending_orders': pending_orders,
    }
    return render(request, 'store/admin_dashboard.html', context)


@admin_required
def admin_orders(request):
    """Admin orders list"""
    orders = Order.objects.all().order_by('-created_at')
    
    # Filter by status
    status_filter = request.GET.get('status')
    if status_filter and status_filter != 'All':
        orders = orders.filter(status__iexact=status_filter)
        
    # Search
    search_query = request.GET.get('search')
    if search_query:
        orders = orders.filter(
            Q(customer_name__icontains=search_query) |
            Q(id__icontains=search_query) |
            Q(customer_email__icontains=search_query)
        )

    context = {
        'admin_username': request.session.get('admin_username'),
        'orders': orders,
        'current_status': status_filter or 'All',
        'search_query': search_query or ''
    }
    return render(request, 'store/admin_orders.html', context)


@admin_required
def update_order_status(request, id):
    """Update order status"""
    if request.method == 'POST':
        order = get_object_or_404(Order, id=id)
        new_status = request.POST.get('status')
        
        if new_status and new_status in ['pending', 'processing', 'completed', 'canceled']:
            # If changing to completed and stock hasn't been reduced yet, reduce it
            if new_status == 'completed' and order.status != 'completed':
                # Reduce stock for all items in this order
                for item in order.items.all():
                    try:
                        if item.item_type == 'product':
                            product = Product.objects.get(id=item.item_id)
                            product.stock = max(0, product.stock - item.quantity)
                            product.save()
                        elif item.item_type == 'bike_part':
                            bike_part = BikePart.objects.get(id=item.item_id)
                            bike_part.stock = max(0, bike_part.stock - item.quantity)
                            bike_part.save()
                        elif item.item_type == 'car_part':
                            car_part = CarPart.objects.get(id=item.item_id)
                            car_part.stock = max(0, car_part.stock - item.quantity)
                            car_part.save()
                    except Exception as e:
                        print(f"Error reducing stock for item {item.item_id}: {e}")
            
            order.status = new_status
            order.save()
            
    return redirect('admin_orders')


@admin_required
def admin_order_detail(request, order_id):
    """Order detail page"""
    order = get_object_or_404(Order, id=order_id)
    
    # Status update via POST removed. Status can only be updated from order list dropdown.
    
    context = {
        'admin_username': request.session.get('admin_username'),
        'order': order
    }
    return render(request, 'store/admin_order_detail_backup.html', context)


def admin_logout(request):
    """Logout admin"""
    request.session.flush()
    return redirect('home')


@admin_required
def admin_products(request):
    """Admin products list"""
    # Combine all products from three models
    all_items = []
    
    # Get Products
    products = Product.objects.all()
    for p in products:
        all_items.append({
            'id': p.id,
            'name': p.name,
            'price': p.price,
            'stock': p.stock,
            'category': p.subcategory.category.name if p.subcategory else 'N/A',
            'type': 'product'
        })
    
    # Get BikeParts
    bike_parts = BikePart.objects.all()
    for bp in bike_parts:
        all_items.append({
            'id': bp.id,
            'name': bp.name,
            'price': bp.price,
            'stock': bp.stock,
            'part_category': bp.part_category,
            'type': 'bike_part'
        })
    
    # Get CarParts
    car_parts = CarPart.objects.all()
    for cp in car_parts:
        all_items.append({
            'id': cp.id,
            'name': cp.name,
            'price': cp.price,
            'stock': cp.stock,
            'part_category': cp.part_category,
            'type': 'car_part'
        })
    
    # Filter by type
    filter_type = request.GET.get('filter', '')
    if filter_type == 'bike':
        all_items = [item for item in all_items if item['type'] == 'bike_part']
    elif filter_type == 'car':
        all_items = [item for item in all_items if item['type'] == 'car_part']
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        all_items = [item for item in all_items if search_query.lower() in item['name'].lower()]
    
    context = {
        'admin_username': request.session.get('admin_username'),
        'items': all_items,
        'search_query': search_query,
        'filter_type': filter_type
    }
    return render(request, 'store/admin_products.html', context)


@admin_required
def admin_add_product(request):
    """Add new product (bike or car part)"""
    import os
    from django.conf import settings
    
    if request.method == 'POST':
        product_type = request.POST.get('product_type')
        image_name = None
        
        # Handle image upload
        if request.FILES.get('image'):
            image_file = request.FILES.get('image')
            # Save image to static/parts/ folder
            parts_folder = os.path.join(settings.BASE_DIR, 'static', 'parts')
            os.makedirs(parts_folder, exist_ok=True)
            
            # Generate filename
            image_name = f"parts/{image_file.name}"
            image_path = os.path.join(parts_folder, image_file.name)
            
            # Save file
            with open(image_path, 'wb+') as destination:
                for chunk in image_file.chunks():
                    destination.write(chunk)
        
        if product_type == 'bike_part':
            name = request.POST.get('name')
            bike_model = request.POST.get('bike_model')
            brand = request.POST.get('brand')
            part_category = request.POST.get('part_category')
            price = request.POST.get('price')
            stock = request.POST.get('stock')
            
            BikePart.objects.create(
                name=name,
                bike_model=bike_model,
                brand=brand,
                part_category=part_category,
                price=price,
                stock=stock,
                image=image_name or ""
            )
        elif product_type == 'car_part':
            name = request.POST.get('name')
            car_model = request.POST.get('car_model')
            brand = request.POST.get('brand')
            part_category = request.POST.get('part_category')
            price = request.POST.get('price')
            stock = request.POST.get('stock')
            
            CarPart.objects.create(
                name=name,
                car_model=car_model,
                brand=brand,
                part_category=part_category,
                price=price,
                stock=stock,
                image=image_name or ""
            )
        
        return redirect('admin_products')

    context = {
        'admin_username': request.session.get('admin_username'),
        'edit_mode': False
    }
    return render(request, 'store/admin_add_product.html', context)


@admin_required
def admin_edit_product(request, product_type, product_id):
    """Edit product (bike or car part)"""
    import os
    from django.conf import settings
    
    if product_type == 'bike_part':
        product = get_object_or_404(BikePart, id=product_id)
    elif product_type == 'car_part':
        product = get_object_or_404(CarPart, id=product_id)
    else:
        return redirect('admin_products')
    
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.brand = request.POST.get('brand')
        product.part_category = request.POST.get('part_category')
        product.price = request.POST.get('price')
        product.stock = request.POST.get('stock')
        
        if product_type == 'bike_part':
            product.bike_model = request.POST.get('bike_model')
        elif product_type == 'car_part':
            product.car_model = request.POST.get('car_model')
        
        # Handle image upload
        if request.FILES.get('image'):
            image_file = request.FILES.get('image')
            # Save image to static/parts/ folder
            parts_folder = os.path.join(settings.BASE_DIR, 'static', 'parts')
            os.makedirs(parts_folder, exist_ok=True)
            
            # Generate filename
            image_name = f"parts/{image_file.name}"
            image_path = os.path.join(parts_folder, image_file.name)
            
            # Save file
            with open(image_path, 'wb+') as destination:
                for chunk in image_file.chunks():
                    destination.write(chunk)
            
            product.image = image_name
        
        product.save()
        return redirect('admin_products')

    context = {
        'admin_username': request.session.get('admin_username'),
        'form': type('obj', (object,), {'instance': product})(),
        'product_type': product_type,
        'edit_mode': True
    }
    return render(request, 'store/admin_add_product.html', context)


@admin_required
def admin_delete_product(request, product_type, product_id):
    """Delete product"""
    if request.method == 'POST':
        if product_type == 'product':
            product = get_object_or_404(Product, id=product_id)
        elif product_type == 'bike_part':
            product = get_object_or_404(BikePart, id=product_id)
        elif product_type == 'car_part':
            product = get_object_or_404(CarPart, id=product_id)
        else:
            return JsonResponse({'success': False}, status=400)
        
        product.delete()
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False}, status=400)


@admin_required
def delete_order(request, id):
    """Delete a single order"""
    if request.method == 'POST':
        order = get_object_or_404(Order, id=id)
        order.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)


@admin_required
def delete_bulk_orders(request):
    """Delete multiple orders"""
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        order_ids = data.get('order_ids', [])
        
        if order_ids:
            Order.objects.filter(id__in=order_ids).delete()
            return JsonResponse({'success': True})
        
        return JsonResponse({'success': False}, status=400)
    return JsonResponse({'success': False}, status=400)
