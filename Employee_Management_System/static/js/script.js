document.addEventListener('DOMContentLoaded', function () {

    // 1. Auto-hide alert messages after 4 seconds
    document.querySelectorAll('.alert').forEach(function (alertBox) {
        setTimeout(function () {
            alertBox.style.transition = 'opacity 0.4s';
            alertBox.style.opacity = '0';
            setTimeout(function () { alertBox.remove(); }, 400);
        }, 4000);
    });

    // 2. Live search: filter table rows while typing
    var searchInput = document.querySelector('.search-form input[name="search"]');
    var rows = document.querySelectorAll('.table tbody tr');

    if (searchInput && rows.length) {
        searchInput.addEventListener('input', function () {
            var query = searchInput.value.trim().toLowerCase();
            rows.forEach(function (row) {
                if (row.querySelector('.empty')) return;
                row.style.display = row.textContent.toLowerCase().includes(query) ? '' : 'none';
            });
        });
    }

    // 3. Show/Hide password toggle
    document.querySelectorAll('input[type="password"]').forEach(function (input) {
        var wrapper = document.createElement('div');
        wrapper.className = 'password-wrap';
        input.parentNode.insertBefore(wrapper, input);
        wrapper.appendChild(input);

        var toggle = document.createElement('button');
        toggle.type = 'button';
        toggle.className = 'password-toggle';
        toggle.textContent = 'Show';
        wrapper.appendChild(toggle);

        toggle.addEventListener('click', function () {
            var hidden = input.type === 'password';
            input.type = hidden ? 'text' : 'password';
            toggle.textContent = hidden ? 'Hide' : 'Show';
        });
    });

    // 4. Prevent double submit on forms
    document.querySelectorAll('form').forEach(function (form) {
        form.addEventListener('submit', function () {
            var button = form.querySelector('button[type="submit"]');
            if (button && !form.hasAttribute('onsubmit')) {
                setTimeout(function () {
                    button.disabled = true;
                    button.textContent = 'Please wait...';
                }, 0);
            }
        });
    });
});