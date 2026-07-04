import 'package:flutter/material.dart';
import '../models/models.dart';

class CartProvider with ChangeNotifier {
  final List<OrderItem> _items = [];

  List<OrderItem> get items => _items;

  double get subtotal {
    return _items.fold(0, (sum, item) => sum + item.subtotal);
  }

  void addItem(BikePart part) {
    // Check if item already exists in cart
    final index = _items.indexWhere((item) => item.itemId == part.id && item.itemType == 'bike_part');
    if (index >= 0) {
      final existingItem = _items[index];
      _items[index] = OrderItem(
        id: existingItem.id,
        orderId: existingItem.orderId,
        itemType: existingItem.itemType,
        itemId: existingItem.itemId,
        itemName: existingItem.itemName,
        itemPrice: existingItem.itemPrice,
        quantity: existingItem.quantity + 1,
        subtotal: existingItem.itemPrice * (existingItem.quantity + 1),
      );
    } else {
      _items.add(OrderItem(
        orderId: 0, // temporary
        itemType: 'bike_part',
        itemId: part.id!,
        itemName: part.name,
        itemPrice: part.price,
        quantity: 1,
        subtotal: part.price,
      ));
    }
    notifyListeners();
  }

  void removeItem(int index) {
    _items.removeAt(index);
    notifyListeners();
  }

  void clearCart() {
    _items.clear();
    notifyListeners();
  }
}
