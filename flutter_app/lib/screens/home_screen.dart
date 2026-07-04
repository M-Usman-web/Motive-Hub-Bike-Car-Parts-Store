import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../models/models.dart';
import '../providers/cart_provider.dart';
import 'cart_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final List<BikePart> _dummyParts = [
    BikePart(
      id: 1,
      name: 'Honda CG 125 Headlight',
      bikeModel: '125',
      partCategory: 'Headlight',
      price: 1500.0,
      brand: 'Honda',
      image: '',
      stock: 10,
    ),
    BikePart(
      id: 2,
      name: 'CD 70 Seat',
      bikeModel: '70',
      partCategory: 'Seat',
      price: 1200.0,
      brand: 'Atlas',
      image: '',
      stock: 15,
    ),
    BikePart(
      id: 3,
      name: 'Suzuki 150 Mudguard',
      bikeModel: '150',
      partCategory: 'Mudguard',
      price: 2500.0,
      brand: 'Suzuki',
      image: '',
      stock: 5,
    ),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      appBar: PreferredSize(
        preferredSize: Size.fromHeight(80.0), // Taller app bar like standard websites
        child: AppBar(
          backgroundColor: Color(0xFF155FA0), // Django UI exact blue
          elevation: 0,
          flexibleSpace: SafeArea(
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 40.0),
              child: Row(
                children: [
                  // Logo Placeholder
                  Icon(Icons.directions_car, color: Colors.blue[100], size: 40),
                  SizedBox(width: 8),
                  Text('Auto Parts Hub', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 24, color: Colors.white)),
                  
                  Spacer(),
                  
                  // Nav Pills
                  _navPill('All Parts', isActive: true),
                  SizedBox(width: 10),
                  _navPill('Car Parts'),
                  SizedBox(width: 10),
                  _navPill('Bike Parts'),
                  SizedBox(width: 10),
                  _navPill('About Us'),
                  SizedBox(width: 10),
                  _navPill('Contact'),
                  
                  SizedBox(width: 30),
                  
                  // Cart Icon
                  Stack(
                    alignment: Alignment.center,
                    children: [
                      IconButton(
                        icon: Icon(Icons.shopping_cart, color: Colors.redAccent, size: 28),
                        onPressed: () {
                          Navigator.push(context, MaterialPageRoute(builder: (context) => CartScreen()));
                        },
                      ),
                      Positioned(
                        right: 4,
                        top: 4,
                        child: Consumer<CartProvider>(
                          builder: (context, cart, child) {
                            if (cart.items.isEmpty) return SizedBox.shrink();
                            return Container(
                              padding: EdgeInsets.all(4),
                              decoration: BoxDecoration(color: Colors.white, shape: BoxShape.circle),
                              child: Text('${cart.items.length}', style: TextStyle(color: Colors.redAccent, fontSize: 12, fontWeight: FontWeight.bold)),
                            );
                          },
                        ),
                      )
                    ],
                  ),
                  SizedBox(width: 20),
                  // User Icon
                  Container(
                    decoration: BoxDecoration(color: Colors.white, shape: BoxShape.circle),
                    padding: EdgeInsets.all(4),
                    child: Icon(Icons.person, color: Color(0xFF155FA0)),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // HERO SECTION
            Container(
              height: 400,
              decoration: BoxDecoration(
                image: DecorationImage(
                  image: AssetImage('assets/images/bg.png'),
                  fit: BoxFit.cover,
                  colorFilter: ColorFilter.mode(Colors.black.withOpacity(0.6), BlendMode.darken),
                ),
              ),
              child: Center(
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Text(
                      'WELCOME TO AUTOPARTS HUB',
                      style: TextStyle(
                        fontSize: 48,
                        fontWeight: FontWeight.bold,
                        color: Colors.white,
                        letterSpacing: 2.0,
                        shadows: [
                          Shadow(blurRadius: 10.0, color: Colors.white54, offset: Offset(0, 0)),
                        ],
                      ),
                      textAlign: TextAlign.center,
                    ),
                    SizedBox(height: 20),
                    Text(
                      'Car + Bike Parts — Best Prices, Best Quality',
                      style: TextStyle(
                        fontSize: 18,
                        color: Colors.white70,
                      ),
                    ),
                  ],
                ),
              ),
            ),
            
            // PAGE TITLE
            Padding(
              padding: EdgeInsets.all(24),
              child: Text('All Auto Parts (Bike)', style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold)),
            ),

            // PRODUCT GRID
            Padding(
              padding: EdgeInsets.symmetric(horizontal: 24),
              child: GridView.builder(
                shrinkWrap: true,
                physics: NeverScrollableScrollPhysics(),
                gridDelegate: SliverGridDelegateWithMaxCrossAxisExtent(
                  maxCrossAxisExtent: 300,
                  childAspectRatio: 0.75,
                  crossAxisSpacing: 20,
                  mainAxisSpacing: 20,
                ),
                itemCount: _dummyParts.length,
                itemBuilder: (context, index) {
                  final part = _dummyParts[index];
                  return Card(
                    elevation: 4,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        Expanded(
                          child: Container(
                            decoration: BoxDecoration(
                              color: Colors.grey[200],
                              borderRadius: BorderRadius.vertical(top: Radius.circular(8)),
                            ),
                            child: Icon(Icons.image, size: 60, color: Colors.grey[400]),
                          ),
                        ),
                        Padding(
                          padding: EdgeInsets.all(12),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(part.name, style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16), maxLines: 2, overflow: TextOverflow.ellipsis),
                              SizedBox(height: 4),
                              Text('Brand: ${part.brand}', style: TextStyle(color: Colors.grey[600], fontSize: 12)),
                              SizedBox(height: 8),
                              Text('Rs. ${part.price.toStringAsFixed(2)}', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 18, color: Colors.blue[800])),
                              SizedBox(height: 12),
                              SizedBox(
                                width: double.infinity,
                                child: ElevatedButton(
                                  style: ElevatedButton.styleFrom(backgroundColor: Colors.black87),
                                  onPressed: () {
                                    Provider.of<CartProvider>(context, listen: false).addItem(part);
                                    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('${part.name} added to cart')));
                                  },
                                  child: Text('Add to Cart', style: TextStyle(color: Colors.white)),
                                ),
                              )
                            ],
                          ),
                        )
                      ],
                    ),
                  );
                },
              ),
            ),
            
            SizedBox(height: 40),

            // CONTACT SECTION
            Container(
              padding: EdgeInsets.all(40),
              color: Colors.grey[100],
              child: Column(
                children: [
                  Text('Contact Us', style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold)),
                  SizedBox(height: 10),
                  Text('Need help finding a part? Get in touch!'),
                  SizedBox(height: 20),
                  Wrap(
                    spacing: 40,
                    runSpacing: 20,
                    alignment: WrapAlignment.center,
                    children: [
                      _contactInfo(Icons.phone, 'Phone', '+92 300 1234567'),
                      _contactInfo(Icons.email, 'Email', 'support@motivehub.com'),
                      _contactInfo(Icons.location_on, 'Address', 'Main Auto Market, Lahore, Pakistan'),
                    ],
                  )
                ],
              ),
            ),

            // FOOTER
            Container(
              padding: EdgeInsets.all(20),
              color: Colors.black87,
              child: Center(
                child: Text('AutoParts Hub © 2025 — Designed for Performance', style: TextStyle(color: Colors.white70)),
              ),
            )
          ],
        ),
      ),
    );
  }

  Widget _navPill(String label, {bool isActive = false}) {
    return Container(
      decoration: BoxDecoration(
        color: isActive ? Colors.blue[400] : Colors.white,
        borderRadius: BorderRadius.circular(20),
      ),
      padding: EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: InkWell(
        onTap: () {},
        child: Text(
          label,
          style: TextStyle(
            color: isActive ? Colors.white : Color(0xFF155FA0),
            fontWeight: FontWeight.bold,
            fontSize: 14,
          ),
        ),
      ),
    );
  }

  Widget _contactInfo(IconData icon, String title, String detail) {
    return Column(
      children: [
        Icon(icon, size: 30, color: Colors.blueGrey[700]),
        SizedBox(height: 8),
        Text(title, style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
        SizedBox(height: 4),
        Text(detail, style: TextStyle(color: Colors.grey[600])),
      ],
    );
  }
}
