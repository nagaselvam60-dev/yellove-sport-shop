import os

files = ['index.html', 'products.html', 'categories.html', 'brands.html', 'offers.html', 'about.html', 'contact.html', 'order.html', 'track.html']

# The cart icon we want to add
cart_nav_item = '''
<li class="nav-item">
    <a class="nav-link position-relative pe-3" href="order.html">
        <i class="fas fa-shopping-cart"></i>
        <span class="cart-badge" id="cartCount">0</span>
    </a>
</li>'''

# Target line to insert before (The Order Form button)
target_pattern = 'href="order.html" style="color: #111 !important;">Order Form</a>'

for f_name in files:
    if os.path.exists(f_name):
        with open(f_name, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if 'id="cartCount"' not in content:
            # Insert before the <li> containing the Order Form button
            # We search for the specific order.html button part and go back to find the <li>
            if target_pattern in content:
                # Simple replacement for consistency across my manual file creations
                new_content = content.replace('<li class="nav-item"><a class="nav-link btn btn-yellove py-1 px-3 mt-1 ms-lg-2 text-dark" href="order.html" style="color: #111 !important;">Order Form</a></li>', 
                                              cart_nav_item + '\n          <li class="nav-item"><a class="nav-link btn btn-yellove py-1 px-3 mt-1 ms-lg-2 text-dark" href="order.html" style="color: #111 !important;">Order Form</a></li>')
                
                with open(f_name, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated {f_name}")
            else:
                print(f"Pattern not found in {f_name}")
