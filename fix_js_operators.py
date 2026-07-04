import re

# Read the file
with open(r'd:\django proj\motivehub\store\templates\store\admin_add_product.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the JavaScript comparison operators with spaces
# type = == 'bike' should be type === 'bike'
content = content.replace("if (type = == 'bike')", "if (type === 'bike')")
content = content.replace("else if (type = == 'car')", "else if (type === 'car')")

# Write back
with open(r'd:\django proj\motivehub\store\templates\store\admin_add_product.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed JavaScript comparison operators in admin_add_product.html")
