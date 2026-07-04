// Admin Add Product Page JavaScript
document.addEventListener('DOMContentLoaded', function () {
    const typeBtns = document.querySelectorAll('.type-btn');
    const bikeForm = document.getElementById('bike-form');
    const carForm = document.getElementById('car-form');

    if (typeBtns.length > 0) {
        typeBtns.forEach(btn => {
            btn.addEventListener('click', function () {
                const type = this.dataset.type;

                // Update active state
                typeBtns.forEach(b => b.classList.remove('active'));
                this.classList.add('active');

                // Toggle forms
                if (type === 'bike') {
                    bikeForm.classList.add('active');
                    carForm.classList.remove('active');
                } else if (type === 'car') {
                    bikeForm.classList.remove('active');
                    carForm.classList.add('active');
                }
            });
        });
    }
});
