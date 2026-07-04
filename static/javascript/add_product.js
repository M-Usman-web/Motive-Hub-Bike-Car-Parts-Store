// add_product.js - moved from add_product.html
// Get CSRF token from the form
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const categorySelect = document.getElementById('id_category');
const subcategorySelect = document.getElementById('id_subcategory');
const loadingDiv = document.getElementById('loading');

// Handle category change
categorySelect.addEventListener('change', function() {
    const categoryId = this.value;
    if (!categoryId) {
        subcategorySelect.innerHTML = '<option value="">---------</option>';
        return;
    }
    loadingDiv.style.display = 'block';
    // Fetch subcategories
    fetch(`/api/get-subcategories/?category_id=${categoryId}`)
        .then(response => response.json())
        .then(data => {
            loadingDiv.style.display = 'none';
            // Clear current options
            subcategorySelect.innerHTML = '<option value="">---------</option>';
            // Add new options
            data.forEach(subcategory => {
                const option = document.createElement('option');
                option.value = subcategory.id;
                option.textContent = subcategory.name;
                // attach company info to option for later display
                if (subcategory.company) {
                    option.dataset.company = subcategory.company;
                } else {
                    option.dataset.company = '';
                }
                subcategorySelect.appendChild(option);
            });
        })
        .catch(error => {
            loadingDiv.style.display = 'none';
            console.error('Error:', error);
            alert('Error loading subcategories');
        });
});

// When subcategory changes, update company display
subcategorySelect.addEventListener('change', function() {
    const selected = this.options[this.selectedIndex];
    const company = selected ? selected.dataset.company || '' : '';
    const display = document.getElementById('company-display');
    display.textContent = company || '\u00A0';
});

// Load subcategories on page load if category is already selected
if (categorySelect.value) {
    categorySelect.dispatchEvent(new Event('change'));
}

// If a subcategory is pre-selected (editing), trigger change to show company
if (subcategorySelect.value) {
    const ev = new Event('change');
    subcategorySelect.dispatchEvent(ev);
}
