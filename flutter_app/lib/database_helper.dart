import 'package:path/path.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:sqflite_common_ffi_web/sqflite_ffi_web.dart';
import 'dart:io' show Platform;
import 'models/models.dart';

class DatabaseHelper {
  static final DatabaseHelper _instance = DatabaseHelper._internal();
  factory DatabaseHelper() => _instance;
  static Database? _database;

  DatabaseHelper._internal();

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDatabase();
    return _database!;
  }

  Future<Database> _initDatabase() async {
    DatabaseFactory factory;
    String path;

    if (kIsWeb) {
      factory = databaseFactoryFfiWeb;
      path = 'motivehub.db';
    } else if (Platform.isWindows || Platform.isLinux || Platform.isMacOS) {
      sqfliteFfiInit();
      factory = databaseFactoryFfi;
      path = join(await factory.getDatabasesPath(), 'motivehub.db');
    } else {
      factory = databaseFactory;
      path = join(await getDatabasesPath(), 'motivehub.db');
    }

    return await factory.openDatabase(
      path,
      options: OpenDatabaseOptions(
        version: 1,
        onCreate: _onCreate,
      ),
    );
  }

  Future<void> _onCreate(Database db, int version) async {
    await db.execute('''
      CREATE TABLE categories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
      )
    ''');

    await db.execute('''
      CREATE TABLE subcategories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER,
        name TEXT,
        company TEXT,
        FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER,
        subcategory_id INTEGER,
        name TEXT,
        price REAL,
        image TEXT,
        size TEXT,
        description TEXT,
        stock INTEGER,
        FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE CASCADE,
        FOREIGN KEY (subcategory_id) REFERENCES subcategories (id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE bike_parts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        bike_model TEXT,
        part_category TEXT,
        price REAL,
        brand TEXT,
        image TEXT,
        stock INTEGER
      )
    ''');

    await db.execute('''
      CREATE TABLE orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT,
        customer_phone TEXT,
        customer_email TEXT,
        shipping_address TEXT,
        city TEXT,
        postal_code TEXT,
        subtotal REAL,
        shipping_cost REAL,
        total REAL,
        status TEXT,
        created_at TEXT,
        updated_at TEXT
      )
    ''');

    await db.execute('''
      CREATE TABLE order_items(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        item_type TEXT,
        item_id INTEGER,
        item_name TEXT,
        item_price REAL,
        quantity INTEGER,
        subtotal REAL,
        FOREIGN KEY (order_id) REFERENCES orders (id) ON DELETE CASCADE
      )
    ''');
    
    // Insert some default mock data for bike parts
    await db.insert('bike_parts', {
      'name': 'Honda CG 125 Headlight',
      'bike_model': '125',
      'part_category': 'Headlight',
      'price': 1500.0,
      'brand': 'Honda',
      'image': 'https://via.placeholder.com/150',
      'stock': 10
    });
    
    await db.insert('bike_parts', {
      'name': 'CD 70 Seat',
      'bike_model': '70',
      'part_category': 'Seat',
      'price': 1200.0,
      'brand': 'Atlas',
      'image': 'https://via.placeholder.com/150',
      'stock': 15
    });
  }

  // Categories
  Future<List<Category>> getCategories() async {
    final db = await database;
    final List<Map<String, dynamic>> maps = await db.query('categories');
    return List.generate(maps.length, (i) => Category.fromMap(maps[i]));
  }

  // Bike Parts
  Future<List<BikePart>> getBikeParts() async {
    final db = await database;
    final List<Map<String, dynamic>> maps = await db.query('bike_parts');
    return List.generate(maps.length, (i) => BikePart.fromMap(maps[i]));
  }

  // Orders
  Future<int> createOrder(Order order, List<OrderItem> items) async {
    final db = await database;
    int orderId = 0;
    await db.transaction((txn) async {
      orderId = await txn.insert('orders', order.toMap());
      for (var item in items) {
        var itemMap = item.toMap();
        itemMap['order_id'] = orderId; // Link item to order
        await txn.insert('order_items', itemMap);
      }
    });
    return orderId;
  }
}
