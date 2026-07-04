import re

# Read the file
with open(r'd:\django proj\motivehub\store\templates\store\admin_add_product.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Process line by line and merge split template tags
result = []
i = 0
while i < len(lines):
    line = lines[i]
    
    # Check if this line has an unclosed {% if that continues to next line
    if '{% if' in line and '%}' not in line:
        # Merge with next line
        merged = line.rstrip('\r\n') + ' '
        i += 1
        while i < len(lines) and '%}' not in merged:
            merged += lines[i].strip() + ' '
            i += 1
        # Add the final part that has %}
        if i < len(lines):
            merged += lines[i].strip()
            i += 1
        result.append(merged + '\n')
    # Check if line ends with {% but continues pattern
    elif line.rstrip().endswith('{%'):
        # Merge with next line
        merged = line.rstrip('\r\n') + ' '
        i += 1
        if i < len(lines):
            merged += lines[i].strip()
            i += 1
        result.append(merged + '\n')
    else:
        result.append(line)
        i += 1

# Write back
with open(r'd:\django proj\motivehub\store\templates\store\admin_add_product.html', 'w', encoding='utf-8') as f:
    f.writelines(result)

print("Fixed all split template tags in admin_add_product.html")
