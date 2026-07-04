document.addEventListener('DOMContentLoaded', () => {
    console.log('🚗 car.js: DOMContentLoaded fired');

    const carContainer = document.getElementById('car-image-container');
    const mainCarImage = document.getElementById('main-car-image');
    const statusMessage = document.getElementById('status-message');
    const productList = document.getElementById('product-list');
    const carDiagramArea = document.querySelector('.car-diagram-area');

    console.log('carContainer found:', !!carContainer);

    // Local sample data (fallback) — extend as needed
    const partData = {
        'headlight': {
            name: 'Headlight',
            products: ['LED Assembly', 'Xenon Kit', 'Standard Bulb'],
            compatible: 'Honda City 2017-2021',
            model: 'Sedan',
            stock: 4,
            prices: [8500, 15000, 1200]
        },
        'frontbumper': {
            name: 'Front Bumper',
            products: ['Fiber Bumper', 'Plastic Cover'],
            compatible: 'Toyota Corolla 2014-2019',
            model: 'Sedan',
            stock: 5,
            prices: [15000, 5000]
        },
        'sidemirror': {
            name: 'Side Mirror',
            products: ['Electric Mirror', 'Manual Mirror'],
            compatible: 'Universal Fit',
            model: 'Any',
            stock: 10,
            prices: [4500, 2500]
        },
        'sidemirrorleft': {
            name: 'Side Mirror (Left)',
            products: ['Electric Mirror (Left)', 'Manual Mirror (Left)'],
            compatible: 'Universal Fit',
            model: 'Any',
            stock: 6,
            prices: [4500, 2500]
        },
        'sidemirrorright': {
            name: 'Side Mirror (Right)',
            products: ['Electric Mirror (Right)', 'Manual Mirror (Right)'],
            compatible: 'Universal Fit',
            model: 'Any',
            stock: 6,
            prices: [4500, 2500]
        },
        'frontwheel': {
            name: 'Tyre',
            products: ['Alloy Rim 15"', 'Steel Rim 14"'],
            compatible: 'Universal',
            model: 'Any',
            stock: 7,
            prices: [8500, 4500]
        },
        'taillight': {
            name: 'Tail Light',
            products: ['LED Tail Light', 'Standard Tail Light'],
            compatible: 'Honda Civic 2016-2020',
            model: 'Sedan',
            stock: 3,
            prices: [5500, 3500]
        },
        'sidedoor': {
            name: 'Front Door',
            products: ['Metal Door Frame', 'Plastic Door Cover'],
            compatible: 'Universal',
            model: 'Sedan',
            stock: 2,
            prices: [12000, 3000]
        },
        'rearwheel': {
            name: 'Alloy rims',
            products: ['Alloy Rim 15"', 'Steel Rim 14"'],
            compatible: 'Universal',
            model: 'Any',
            stock: 5,
            prices: [8500, 4500]
        }
        ,
        /* New fallback entries for additional hotspots */
        'hood': {
            name: 'Hood / Bonnet',
            products: ['Hood Cover (Painted)', 'Hood Insulation Pad'],
            compatible: 'Universal',
            model: 'Any',
            stock: 4,
            prices: [6500, 1200]
        },
        'trunk': {
            name: 'Trunk',
            products: ['Trunk Lid', 'Trunk Seal Rubber'],
            compatible: 'Universal',
            model: 'Any',
            stock: 3,
            prices: [8500, 400]
        },
        'backdoor': {
            name: 'Back Door',
            products: ['Back Door Panel', 'Back Door Handle'],
            compatible: 'Universal',
            model: 'Any',
            stock: 5,
            prices: [9500, 450]
        },
        'backbumper': {
            name: 'Back Bumper',
            products: ['Rear Bumper (Painted)', 'Bumper Reinforcement'],
            compatible: 'Universal',
            model: 'Any',
            stock: 2,
            prices: [11500, 4200]
        }
    };

    // Populate hotspot labels with canonical part names (do not replace with product/brand names)
    function populateHotspotLabels() {
        const labels = document.querySelectorAll('.hotspot-label-box');
        const displayMap = {
            'headlight': 'Headlight',
            'frontbumper': 'Front Bumper',
            'frontwheel': 'Tyre',
            'sidemirror': 'Side Mirror',
            'sidemirrorleft': 'Side Mirror',
            'sidemirrorright': 'Side Mirror',
            'taillight': 'Tail Light',
            'frontdoor': 'Front Door',
            'rearwheel': 'Alloy rims',
            'hood': 'Hood',
            'trunk': 'Trunk',
            'backbumper': 'Back Bumper',
            'backdoor': 'Back Door'
        };

        labels.forEach(lbl => {
            const keyRaw = (lbl.getAttribute('data-part') || lbl.textContent || '').toString();
            if (!keyRaw) return;
            const key = keyRaw.toLowerCase();
            // prefer canonical display name, fallback to original text
            const display = displayMap[key] || lbl.dataset.original || lbl.textContent.trim();
            lbl.textContent = display;
            // set title with original/long info if exists (keeps product info available on hover)
            if (lbl.dataset.original) {
                lbl.title = lbl.dataset.original;
            } else {
                lbl.title = display;
            }
        });
    }

    // Run after DOM content load to set canonical labels
    populateHotspotLabels();

    // Normalize helper: lower-case, remove non-alphanum
    function normalizeKey(s) {
        if (!s) return '';
        return String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
    }

    // Try to find matching keys in partData using data-part first, else fallback to label text
    function resolvePartKeys(clickedKey, labelText) {
        const keys = [];

        if (clickedKey) {
            const k = normalizeKey(clickedKey);
            // direct match
            if (partData[k]) keys.push(k);
            // exact original-key also may be stored differently
            if (partData[clickedKey]) keys.push(clickedKey);
        }

        // fallback: try based on visible label text
        const txt = normalizeKey(labelText);
        if (txt) {
            // find any partData key that includes the label text
            for (const pk of Object.keys(partData)) {
                if (pk.includes(txt) && !keys.includes(pk)) keys.push(pk);
            }
        }

        // If nothing matched, try very loose contains on known keys
        if (keys.length === 0) {
            for (const pk of Object.keys(partData)) {
                if (pk.includes(clickedKey ? normalizeKey(clickedKey) : '') && !keys.includes(pk)) keys.push(pk);
            }
        }

        return keys;
    }

    function renderCombined(keys, sourceLabel) {
        const container = document.getElementById('product-list-category');
        if (!container) return;
        container.classList.remove('hidden');
        let html = `<h2 style="grid-column: 1/-1; color: #ff2d2d; margin-top: 0; margin-bottom: 10px;">${sourceLabel} — Available Parts</h2>`;

        keys.forEach(k => {
            const d = partData[k];
            if (!d) return;
            d.products.forEach((product, idx) => {
                const price = d.prices[idx] || 0;
                html += `<div class="product-result-card" style="border:1px solid #e5e7eb;padding:15px;border-radius:8px;background:white;"><h4 style="margin:0 0 8px 0;">${product} — Rs ${parseFloat(price)}</h4><p style="margin:5px 0;font-size:13px;"><small>Brand: Unknown | Model: ${d.model} | Stock: ${d.stock}</small></p><button class="btn-add-to-cart" data-url="/cart/add/car_part/${d.id || 0}/" style="width:100%;padding:10px;border-radius:5px;border:none;color:white;font-weight:bold;background:#0b4d9a;cursor:pointer;">Add to Cart</button></div>`;
            });
        });

        container.innerHTML = html;

        setTimeout(() => {
            container.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 100);
    }

    // Show parts below the car diagram (renamed to showCategoryParts)
    function showCategoryParts(parts, partLabel) {
        const container = document.getElementById('product-list-category');
        if (!container) return;
        container.classList.remove('hidden');

        if (!parts || parts.length === 0) {
            container.innerHTML = `<div style="grid-column: 1/-1; text-align:center;padding:40px;color:#999;font-size:16px;">No parts found for this selection</div>`;
            return;
        }

        let html = `<h2 style="grid-column: 1/-1; color: #ff2d2d; margin-top: 0; margin-bottom: 10px;">${partLabel} — Available Parts</h2>`;
        parts.forEach(p => {
            const stockBadge = p.stock > 0
                ? `<div style="color:#1cc43d;font-weight:bold;margin:8px 0;">In Stock: ${p.stock}</div>`
                : `<div style="color:#ff2d2d;font-weight:bold;margin:8px 0;">OUT OF STOCK</div>`;

            // Build image URL - handle both full URLs and relative paths
            let imgUrl = '';
            if (p.image) {
                if (p.image.startsWith('/') || p.image.startsWith('http')) {
                    imgUrl = p.image;
                } else {
                    imgUrl = `/static/${p.image}`;
                }
            }

            const imgHtml = imgUrl ? `<img src="${imgUrl}" alt="${p.name}" style="width:170px;height:170px;object-fit:contain;border-radius:8px;margin:0 auto 12px auto;display:block;background:#f5f5f5;">` : '';

            const cartBtn = p.stock === 0
                ? `<button class="btn-add-to-cart" disabled style="background:#999;cursor:not-allowed;width:100%;padding:10px;border-radius:5px;border:none;color:white;font-weight:bold;">Out of Stock</button>`
                : `<button class="btn-add-to-cart" data-url="/cart/add/car_part/${p.id}/" style="width:100%;padding:10px;border-radius:5px;border:none;color:white;font-weight:bold;background:#0b4d9a;cursor:pointer;">Add to Cart</button>`;

            html += `
                <div class="product-result-card" style="border:1px solid #e5e7eb;padding:15px;border-radius:8px;background:white;box-shadow:0 1px 3px rgba(0,0,0,0.1);display:flex;flex-direction:column;justify-content:space-between;min-height:400px;">
                    <div>
                    ${imgHtml}
                    <h4 style="margin:0 0 8px 0;font-size:15px;font-weight:700;color:#1a202c;">${p.name}</h4>
                    <p style="margin:5px 0;font-size:14px;font-weight:700;color:#0b4d9a;">Rs ${parseFloat(p.price)}</p>
                    <p style="margin:5px 0;font-size:13px;color:#4a5568;"><b>Brand:</b> ${p.brand || 'Unknown'}</p>
                    <p style="margin:5px 0;font-size:13px;color:#4a5568;"><b>Model:</b> ${p.model || 'Universal'}</p>
                    </div>
                    <div style="margin-top:auto;display:flex;flex-direction:column;gap:10px;">
                    ${stockBadge}
                    ${cartBtn}
                    </div>
                </div>
            `;
        });
        container.innerHTML = html;

        // Scroll to results
        setTimeout(() => {
            container.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 100);
    }

    // Unified handler used for both click and keyboard activation
    function handleHotspotActivate(labelBox) {
        if (!labelBox) return;
        const rawKey = labelBox.getAttribute('data-part');
        const labelText = labelBox.textContent.trim();
        console.log('Hotspot activate:', rawKey, '|', labelText);

        statusMessage.textContent = `Loading ${labelText}...`;

        const apiUrl = `/get-parts/?category=${encodeURIComponent(rawKey || labelText)}&type=car`;
        fetch(apiUrl)
            .then(res => {
                if (!res.ok) throw new Error('HTTP ' + res.status);
                return res.json();
            })
            .then(json => {
                if (json.parts && json.parts.length > 0) {
                    statusMessage.textContent = `Chuna Gaya: ${labelText} (server)`;
                    // show in right panel
                    showCategoryParts(json.parts, labelText);
                } else {
                    // Try matching local fallback by normalized keys
                    const keys = resolvePartKeys(rawKey, labelText);
                    if (keys.length === 1) {
                        statusMessage.textContent = `Chuna Gaya: ${partData[keys[0]].name} (offline)`;
                        const d = partData[keys[0]];
                        // Convert to api format for showCategoryParts
                        const converted = d.products.map((p, i) => ({
                            name: p,
                            price: d.prices[i] || 0,
                            brand: 'Unknown',
                            model: d.model,
                            stock: d.stock,
                            image: ''
                        }));
                        showCategoryParts(converted, d.name);
                    } else if (keys.length > 1) {
                        statusMessage.textContent = `Chuna Gaya: ${labelText} (combined offline)`;
                        renderCombined(keys, labelText);
                    } else {
                        statusMessage.textContent = `Maaf kijiye, ${labelText} ke products abhi dastiyab nahi.`;
                    }
                }
            })
            .catch(err => {
                console.warn('API parts fetch failed, using fallback data', err);
                const keys = resolvePartKeys(rawKey, labelText);
                if (keys.length === 1) {
                    statusMessage.textContent = `Chuna Gaya: ${partData[keys[0]].name} (offline)`;
                    const d = partData[keys[0]];
                    const converted = d.products.map((p, i) => ({
                        name: p,
                        price: d.prices[i] || 0,
                        brand: 'Unknown',
                        model: d.model,
                        stock: d.stock,
                        image: ''
                    }));
                    showCategoryParts(converted, d.name);
                } else if (keys.length > 1) {
                    statusMessage.textContent = `Chuna Gaya: ${labelText} (combined offline)`;
                    renderCombined(keys, labelText);
                } else {
                    statusMessage.textContent = `Maaf kijiye, ${labelText} ke products abhi dastiyab nahi.`;
                }
            });
    }

    // Click listener on container (delegation) — image labels will be handled here
    carContainer.addEventListener('click', (event) => {
        const labelBox = event.target.closest('.hotspot-label-box');
        if (labelBox) handleHotspotActivate(labelBox);
    });

    // Keyboard accessibility: trigger on Enter or Space when hotspot is focused
    carContainer.addEventListener('keydown', (event) => {
        const labelBox = event.target.closest('.hotspot-label-box') || (event.target.classList && event.target.classList.contains('hotspot-label-box') ? event.target : null);
        if (!labelBox) return;
        if (event.key === 'Enter' || event.key === ' ') {
            event.preventDefault();
            handleHotspotActivate(labelBox);
        }
    });

    // Optional: make sure labels visually look clickable (in case CSS missing)
    document.querySelectorAll('.hotspot-label-box').forEach(el => {
        el.style.cursor = 'pointer';
    });
});

// ===============================
//   FILTER FUNCTION (SEARCH + MODEL)
// ===============================
function applyFilters() {

    let model = document.getElementById("car-model").value;
    let search = document.getElementById("search-box").value;
    // trim whitespace for accurate length checks
    if (search) search = search.trim();

    // If user typed something but it's too short, show a friendly message
    if (search && search.length > 0 && search.length < 3) {
        const container = document.getElementById('product-list');
        if (container) {
            container.classList.remove('hidden');
            container.innerHTML = '<div style="grid-column: 1/-1; max-width:900px;margin:20px auto;padding:20px;border-radius:8px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;text-align:center;font-weight:700;">Please type at least 3 characters to search.</div>';
        }
        return;
    }
    const qs = `?model=${encodeURIComponent(model)}&search=${encodeURIComponent(search)}`;
    const container = document.getElementById('product-list');
    if (container) {
        container.classList.remove('hidden');
        container.innerHTML = '<div style="grid-column: 1/-1; text-align:center;padding:18px;font-weight:700;color:#0b4d9a;">Searching...</div>';
    }

    // Use a consistent URL builder and add error handling + logging
    const url = '/search-car-parts/' + qs;
    console.log('Searching car parts:', url);
    fetch(url)
        .then(res => {
            if (!res.ok) throw new Error('HTTP ' + res.status);
            return res.json();
        })
        .then(data => {
            console.log('Search result count:', data.parts && data.parts.length);
            showSearchResults(data.parts);
        })
        .catch(err => {
            console.error('Search error:', err);
            if (container) container.innerHTML = `<div style="grid-column: 1/-1; max-width:900px;margin:20px auto;padding:20px;border-radius:8px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;text-align:center;font-weight:700;">Search failed: ${err.message}</div>`;
        });
}

function showSearchResults(parts) {
    let container = document.getElementById("product-list");
    if (!container) return;
    container.classList.remove('hidden');
    container.innerHTML = "";

    if (!parts || parts.length === 0) {
        container.innerHTML = `
            <div style="grid-column: 1/-1; max-width:900px;margin:30px auto;padding:20px;border-radius:12px;background:#fff5f5;border:1px solid #ffd4d4;color:#922;
                text-align:center;font-weight:700;">
                No parts found
            </div>
        `;
        return;
    }

    let html = "";
    parts.forEach(part => {
        // STOCK BADGE
        let stockBadge = "";
        if (part.stock === 0) {
            stockBadge = `<div style="background:#ff2d2d;color:white;font-weight:bold;padding:6px 14px;border-radius:8px;width:max-content;margin:10px auto;">OUT OF STOCK</div>`;
        } else {
            stockBadge = `<div style="background:#1cc43d;color:white;font-weight:bold;padding:6px 14px;border-radius:8px;width:max-content;margin:10px auto;">In Stock: ${part.stock}</div>`;
        }

        // CART BUTTON
        let cartBtn = part.stock === 0
            ? `<button class="btn-add-to-cart" disabled style="background:#999;cursor:not-allowed;width:100%;padding:10px;border-radius:5px;border:none;color:white;font-weight:bold;">Out of Stock</button>`
            : `<button class="btn-add-to-cart" data-url="/cart/add/car_part/${part.id}/" style="width:100%;padding:10px;border-radius:5px;border:none;color:white;font-weight:bold;background:#0b4d9a;cursor:pointer;">Add to Cart</button>`;

        // CARD HTML - Matching bike page card structure
        html += `
            <div class="product-result-card" style="border:1px solid #e5e7eb;padding:15px;border-radius:8px;background:white;box-shadow:0 1px 3px rgba(0,0,0,0.1);display:flex;flex-direction:column;justify-content:space-between;min-height:400px;">
                <div>
                <img src="${part.image.startsWith('/') || part.image.startsWith('http') ? part.image : '/static/' + part.image}" style="width:170px;height:170px;object-fit:contain;border-radius:8px;margin:0 auto 12px auto;display:block;background:#f5f5f5;">

                <h3>${part.name}</h3>
                <p><b>Brand:</b> ${part.brand}</p>
                <p><b>Price:</b> Rs ${parseFloat(part.price)}</p>
                </div>
                <div style="margin-top:auto;display:flex;flex-direction:column;gap:10px;">

                ${stockBadge}

                ${cartBtn}
                </div>
            </div>
        `;
    });

    container.innerHTML = html;

    // After rendering parts, smoothly scroll the results into view
    setTimeout(() => {
        container.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 80);
}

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

// Add to Cart Event Listener (Moved from inline script)
document.addEventListener('DOMContentLoaded', function () {
    document.body.addEventListener('click', function (e) {
        // Handle both .btn-add-to-cart (existing) and .add-cart-btn (new search)
        if (e.target && (e.target.classList.contains('btn-add-to-cart') || e.target.classList.contains('add-cart-btn'))) {
            e.preventDefault();
            const button = e.target;
            const url = button.getAttribute('data-url');

            if (!url) return;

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
                            if (cartIcon) {
                                badge = document.createElement('span');
                                badge.className = 'cart-badge';
                                cartIcon.appendChild(badge);
                            }
                        }
                        if (badge) badge.textContent = data.cart_count;

                        // Fetch updated dropdown content
                        fetch('/cart/dropdown/')
                            .then(response => response.text())
                            .then(html => {
                                const dropdown = document.querySelector('.cart-dropdown-content');
                                if (dropdown) dropdown.innerHTML = html;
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