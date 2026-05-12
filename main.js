function setupTableSearch(inputId, tableId) {
    const input = document.getElementById(inputId);
    const table = document.getElementById(tableId);
    if (!input || !table) return;

    input.addEventListener('input', function () {
        const filter = input.value.toLowerCase();
        const rows = table.querySelectorAll('tbody tr');

        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(filter) ? '' : 'none';
        });
    });
}

window.addEventListener('DOMContentLoaded', function () {
    setupTableSearch('patientSearch', 'patientsTable');
    setupTableSearch('doctorSearch', 'doctorsTable');
    setupTableSearch('appointmentSearch', 'appointmentsTable');

    const bellButton = document.getElementById('notificationBell');
    const dropdown = document.getElementById('notificationDropdown');

    if (bellButton && dropdown) {
        bellButton.addEventListener('click', function (event) {
            event.stopPropagation();
            dropdown.classList.toggle('visible');
        });

        dropdown.addEventListener('click', function (event) {
            event.stopPropagation();
        });

        window.addEventListener('click', function () {
            dropdown.classList.remove('visible');
        });
    }
});