class Category {
  final int? id;
  final String name;

  Category({this.id, required this.name});

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'name': name,
    };
  }

  factory Category.fromMap(Map<String, dynamic> map) {
    return Category(
      id: map['id'],
      name: map['name'],
    );
  }
}

class SubCategory {
  final int? id;
  final int categoryId;
  final String name;
  final String company;

  SubCategory({
    this.id,
    required this.categoryId,
    required this.name,
    this.company = '',
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'category_id': categoryId,
      'name': name,
      'company': company,
    };
  }

  factory SubCategory.fromMap(Map<String, dynamic> map) {
    return SubCategory(
      id: map['id'],
      categoryId: map['category_id'],
      name: map['name'],
      company: map['company'],
    );
  }
}

class Product {
  final int? id;
  final int categoryId;
  final int subcategoryId;
  final String name;
  final double price;
  final String image;
  final String size;
  final String description;
  final int stock;

  Product({
    this.id,
    required this.categoryId,
    required this.subcategoryId,
    this.name = '',
    this.price = 0.0,
    this.image = '',
    this.size = '',
    this.description = '',
    this.stock = 0,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'category_id': categoryId,
      'subcategory_id': subcategoryId,
      'name': name,
      'price': price,
      'image': image,
      'size': size,
      'description': description,
      'stock': stock,
    };
  }

  factory Product.fromMap(Map<String, dynamic> map) {
    return Product(
      id: map['id'],
      categoryId: map['category_id'],
      subcategoryId: map['subcategory_id'],
      name: map['name'],
      price: map['price'],
      image: map['image'],
      size: map['size'],
      description: map['description'],
      stock: map['stock'],
    );
  }
}

class BikePart {
  final int? id;
  final String name;
  final String bikeModel;
  final String partCategory;
  final double price;
  final String brand;
  final String image;
  final int stock;

  BikePart({
    this.id,
    required this.name,
    required this.bikeModel,
    required this.partCategory,
    required this.price,
    this.brand = 'Unknown',
    required this.image,
    this.stock = 0,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'name': name,
      'bike_model': bikeModel,
      'part_category': partCategory,
      'price': price,
      'brand': brand,
      'image': image,
      'stock': stock,
    };
  }

  factory BikePart.fromMap(Map<String, dynamic> map) {
    return BikePart(
      id: map['id'],
      name: map['name'],
      bikeModel: map['bike_model'],
      partCategory: map['part_category'],
      price: map['price'],
      brand: map['brand'],
      image: map['image'],
      stock: map['stock'],
    );
  }
}

class Order {
  final int? id;
  final String customerName;
  final String customerPhone;
  final String customerEmail;
  final String shippingAddress;
  final String city;
  final String postalCode;
  final double subtotal;
  final double shippingCost;
  final double total;
  final String status;
  final String? createdAt;
  final String? updatedAt;

  Order({
    this.id,
    this.customerName = 'Unknown',
    this.customerPhone = '0000000000',
    this.customerEmail = '',
    this.shippingAddress = 'Unknown',
    this.city = 'Unknown',
    this.postalCode = '00000',
    this.subtotal = 0.0,
    this.shippingCost = 0.0,
    this.total = 0.0,
    this.status = 'pending',
    this.createdAt,
    this.updatedAt,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'customer_name': customerName,
      'customer_phone': customerPhone,
      'customer_email': customerEmail,
      'shipping_address': shippingAddress,
      'city': city,
      'postal_code': postalCode,
      'subtotal': subtotal,
      'shipping_cost': shippingCost,
      'total': total,
      'status': status,
      'created_at': createdAt ?? DateTime.now().toIso8601String(),
      'updated_at': updatedAt ?? DateTime.now().toIso8601String(),
    };
  }

  factory Order.fromMap(Map<String, dynamic> map) {
    return Order(
      id: map['id'],
      customerName: map['customer_name'],
      customerPhone: map['customer_phone'],
      customerEmail: map['customer_email'],
      shippingAddress: map['shipping_address'],
      city: map['city'],
      postalCode: map['postal_code'],
      subtotal: map['subtotal'],
      shippingCost: map['shipping_cost'],
      total: map['total'],
      status: map['status'],
      createdAt: map['created_at'],
      updatedAt: map['updated_at'],
    );
  }
}

class OrderItem {
  final int? id;
  final int orderId;
  final String itemType;
  final int itemId;
  final String itemName;
  final double itemPrice;
  final int quantity;
  final double subtotal;

  OrderItem({
    this.id,
    required this.orderId,
    this.itemType = 'product',
    this.itemId = 0,
    this.itemName = 'Unknown',
    this.itemPrice = 0.0,
    this.quantity = 1,
    this.subtotal = 0.0,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'order_id': orderId,
      'item_type': itemType,
      'item_id': itemId,
      'item_name': itemName,
      'item_price': itemPrice,
      'quantity': quantity,
      'subtotal': subtotal,
    };
  }

  factory OrderItem.fromMap(Map<String, dynamic> map) {
    return OrderItem(
      id: map['id'],
      orderId: map['order_id'],
      itemType: map['item_type'],
      itemId: map['item_id'],
      itemName: map['item_name'],
      itemPrice: map['item_price'],
      quantity: map['quantity'],
      subtotal: map['subtotal'],
    );
  }
}
