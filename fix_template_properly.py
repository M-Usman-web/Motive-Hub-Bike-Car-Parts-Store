import re

# Read the file
with open(r'd:\django proj\motivehub\store\templates\store\admin_add_product.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix multiline {% if %} tags - bring them to single line
# Pattern: {% if condition\n    %}
content = re.sub(r'{%\s*if\s+([^%]+?)\s*\n\s*%}', r'{% if \1 %}', content)

# Also fix any remaining split patterns
content = re.sub(r'{%\s*if\s+([^%]+?)\s*\r\n\s*%}', r'{% if \1 %}', content)

# Fix endif patterns that might be split
content = re.sub(r'{%\s*endif\s*\r?\n\s*%}', r'{% endif %}', content)

# Ensure all == have spaces (in case some are still wrong)
content = re.sub(r'==\s*"', r' == "', content)
content = re.sub(r"==\s*'", r" == '", content)
content = re.sub(r'(\w+)\s*==', r'\1 ==', content)

# Write back
with open(r'd:\django proj\motivehub\store\templates\store\admin_add_product.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed all template tag issues in admin_add_product.html")
