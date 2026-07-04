// ===============================
//  MAIN DISPLAY FUNCTION
// ===============================
function showParts(parts) {

    let container = document.getElementById("parts-container");
    container.innerHTML = "";

    if (!parts || parts.length === 0) {
        container.innerHTML = `
            <div style="max-width:900px;margin:30px auto;padding:20px;border-radius:12px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;
                text-align:center;font-weight:700;">
                No parts found
            </div>
        `;
        return;
    }

    parts.forEach(part => {

        // STOCK BADGE
        let stockBadge = "";
        if (part.stock === 0) {
            stockBadge = `
                <div style="
                    background:#ff2d2d;
                    color:white;
                    font-weight:bold;
                    padding:6px 14px;
                    border-radius:8px;
                    width:max-content;
                    margin:0 auto;
                ">
                    OUT OF STOCK
                </div>
            `;
        } else {
            stockBadge = `
                <div style="
                    background:#1cc43d;
                    color:white;
                    font-weight:bold;
                    padding:6px 14px;
                    border-radius:8px;
                    width:max-content;
                    margin:0 auto;
                ">
                    In Stock: ${part.stock}
                </div>
            `;
        }

        // CART BUTTON
        let cartBtn = part.stock === 0
            ? `<button class="add-cart-btn" disabled style="background:#777;cursor:not-allowed;">Out of Stock</button>`
            : `<button class="add-cart-btn" data-url="/cart/add/bike_part/${part.id}/">Add to Cart</button>`;

        // CARD HTML
        container.innerHTML += `
            <div class="part-card">
                <div>
                    <img src="/static/${part.image}" style="width:200px;height:200px;object-fit:contain;border-radius:8px;margin:0 auto 12px auto;display:block;background:#f5f5f5;">
                    <h3>${part.name}</h3>
                    <p><b>Brand:</b> ${part.brand}</p>
                    <p><b>Price:</b> Rs ${parseFloat(part.price)}</p>
                </div>
                <div class="bottom-section">
                    ${stockBadge}
                    ${cartBtn}
                </div>
            </div>
        `;
    });

    // After rendering parts, smoothly scroll the results into view
    try {
        const container = document.getElementById('parts-container');
        if (container) {
            // small timeout to allow layout to settle before scrolling
            setTimeout(() => {
                container.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }, 80);
        }
    } catch (e) {
        console.error('Scroll to parts failed', e);
    }
}



// ===============================
//  CATEGORY CLICK FUNCTION
// ===============================
function loadCategory(categoryName) {

    fetch(`/get-parts/?category=${encodeURIComponent(categoryName)}&type=bike`)
        .then(res => res.json())
        .then(data => {
            showCategoryParts(data.parts);
        })
        .catch(err => {
            console.error('Category load error', err);
            const container = document.getElementById('parts-container-category');
            if (container) container.innerHTML = `<div style="max-width:900px;margin:20px auto;padding:20px;border-radius:8px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;text-align:center;font-weight:700;">Failed to load category: ${err.message}</div>`;
        });
}


// Render parts into the category-results container (below the bike image)
function showCategoryParts(parts) {
    let container = document.getElementById("parts-container-category");
    if (!container) return;
    container.innerHTML = "";

    if (!parts || parts.length === 0) {
        container.innerHTML = `
            <div style="max-width:900px;margin:30px auto;padding:20px;border-radius:12px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;text-align:center;font-weight:700;">No parts found</div>
        `;
        // scroll into view so user sees the 'no parts' message
        setTimeout(() => container.scrollIntoView({ behavior: 'smooth', block: 'start' }), 80);
        return;
    }

    parts.forEach(part => {
        let stockBadge = "";
        if (part.stock === 0) {
            stockBadge = `<div style="background:#ff2d2d;color:white;font-weight:bold;padding:6px 14px;border-radius:8px;width:max-content;margin:0 auto;">OUT OF STOCK</div>`;
        } else {
            stockBadge = `<div style="background:#1cc43d;color:white;font-weight:bold;padding:6px 14px;border-radius:8px;width:max-content;margin:0 auto;">In Stock: ${part.stock}</div>`;
        }

        let cartBtn = part.stock === 0
            ? `<button class="add-cart-btn" disabled style="background:#777;cursor:not-allowed;">Out of Stock</button>`
            : `<button class="add-cart-btn" data-url="/cart/add/bike_part/${part.id}/">Add to Cart</button>`;

        container.innerHTML += `
            <div class="part-card">
                <div>
                    <img src="/static/${part.image}" style="width:200px;height:200px;object-fit:contain;border-radius:8px;margin:0 auto 12px auto;display:block;background:#f5f5f5;">
                    <h3>${part.name}</h3>
                    <p><b>Brand:</b> ${part.brand}</p>
                    <p><b>Price:</b> Rs ${parseFloat(part.price)}</p>
                </div>
                <div class="bottom-section">
                    ${stockBadge}
                    ${cartBtn}
                </div>
            </div>
        `;
    });

    // scroll the category results into view after render
    setTimeout(() => {
        try {
            container.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } catch (e) { console.error('scroll error', e); }
    }, 80);
}



// ===============================
//   FILTER FUNCTION (SEARCH + MODEL)
// ===============================
function applyFilters() {

    let model = document.getElementById("bike-model").value;
    let search = document.getElementById("search-box").value;
    // trim whitespace for accurate length checks
    if (search) search = search.trim();

    // If user typed something but it's too short, show a friendly message
    if (search && search.length > 0 && search.length < 3) {
        const container = document.getElementById('parts-container');
        if (container) container.innerHTML = '<div style="max-width:900px;margin:20px auto;padding:20px;border-radius:8px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;text-align:center;font-weight:700;">Please type at least 3 characters to search.</div>';
        return;
    }
    const qs = `?model=${encodeURIComponent(model)}&search=${encodeURIComponent(search)}`;
    const container = document.getElementById('parts-container');
    if (container) container.innerHTML = '<div style="text-align:center;padding:18px;font-weight:700;color:#0b4d9a;">Searching...</div>';

    // Use a consistent URL builder and add error handling + logging
    const url = '/search-bike-parts/' + qs;
    console.log('Searching bike parts:', url);
    fetch(url)
        .then(res => {
            if (!res.ok) throw new Error('HTTP ' + res.status);
            return res.json();
        })
        .then(data => {
            console.log('Search result count:', data.parts && data.parts.length);
            showParts(data.parts);
        })
        .catch(err => {
            console.error('Search error:', err);
            if (container) container.innerHTML = `<div style="max-width:900px;margin:20px auto;padding:20px;border-radius:8px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;text-align:center;font-weight:700;">Search failed: ${err.message}</div>`;
        });
}


// EMPTY PAGE on load — no auto data
document.addEventListener('DOMContentLoaded', function () {
    const searchBox = document.getElementById('search-box');

    // Enter key search
    if (searchBox) {
        searchBox.addEventListener('keypress', function (e) {
            if (e.key === 'Enter') {
                e.preventDefault();
                applyFilters();
            }
        });
    }
});

document.addEventListener('DOMContentLoaded', function () {
    // Event delegation for dynamically added buttons
    document.body.addEventListener('click', function (e) {
        if (e.target && e.target.classList.contains('add-cart-btn')) {
            e.preventDefault();
            const button = e.target;
            const url = button.getAttribute('data-url');

            if (!url) return; // If no URL, do nothing (or handle error)

            fetch(url, {
                method: 'GET',
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                }
            })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        // Update cart badge
                        let badge = document.querySelector('.cart-badge');
                        if (!badge) {
                            const cartIcon = document.querySelector('.cart-icon');
                            badge = document.createElement('span');
                            badge.className = 'cart-badge';
                            cartIcon.appendChild(badge);
                        }
                        badge.textContent = data.cart_count;

                        // Fetch updated dropdown content
                        fetch('/cart/dropdown/')
                            .then(response => response.text())
                            .then(html => {
                                document.querySelector('.cart-dropdown-content').innerHTML = html;
                            });

                        // Change button text temporarily
                        const originalText = button.textContent;
                        button.textContent = 'Added!';
                        button.style.backgroundColor = '#28a745';
                        setTimeout(() => {
                            button.textContent = originalText;
                            button.style.backgroundColor = ''; // Reset to default
                        }, 2000);
                    }
                })
                .catch(error => console.error('Error:', error));
        }
    });
});
