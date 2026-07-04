// Home Page JavaScript - Add to Cart without page reload
document.addEventListener('DOMContentLoaded', function () {
    const buyButtons = document.querySelectorAll('.btn-buy');

    buyButtons.forEach(button => {
        button.addEventListener('click', function (e) {
            e.preventDefault();
            
            // Skip if button is disabled (out of stock)
            if (this.classList.contains('btn-out-of-stock')) {
                return;
            }

            const url = this.getAttribute('href');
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
                            badge = document.createElement('span');
                            badge.className = 'cart-badge';
                            cartIcon.appendChild(badge);
                        }
                        badge.textContent = data.cart_count;

                        // Fetch updated dropdown content
                        if (window.cartDropdownUrl) {
                            fetch(window.cartDropdownUrl)
                                .then(response => response.text())
                                .then(html => {
                                    const dropdown = document.querySelector('.cart-dropdown-content');
                                    if (dropdown) {
                                        dropdown.innerHTML = html;
                                    }
                                });
                        }

                        // Change button text temporarily
                        const originalText = this.textContent;
                        this.textContent = 'Added!';
                        this.style.backgroundColor = '#28a745';
                        setTimeout(() => {
                            this.textContent = originalText;
                            this.style.backgroundColor = '';
                        }, 2000);
                    }
                })
                .catch(error => console.error('Error:', error));
        });
    });
});
