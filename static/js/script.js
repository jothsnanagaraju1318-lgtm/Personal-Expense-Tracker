
document.addEventListener("DOMContentLoaded", function () {

    // Automatically close flash messages
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {
        setTimeout(function () {
            const closeButton = alert.querySelector(".btn-close");

            if (closeButton) {
                closeButton.click();
            }
        }, 4000);
    });

    // Confirm before deleting an expense
    const deleteForms = document.querySelectorAll(
        'form[action*="/delete/"]'
    );

    deleteForms.forEach(function (form) {
        form.addEventListener("submit", function (event) {
            const confirmed = confirm(
                "Are you sure you want to delete this expense?"
            );

            if (!confirmed) {
                event.preventDefault();
            }
        });
    });

});
