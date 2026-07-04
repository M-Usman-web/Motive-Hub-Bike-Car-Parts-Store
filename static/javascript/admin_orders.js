document.addEventListener('DOMContentLoaded', function () {
    const statusSelects = document.querySelectorAll('.action-select');

    statusSelects.forEach(select => {
        select.addEventListener('change', function () {
            this.form.submit();
        });
    });
});
