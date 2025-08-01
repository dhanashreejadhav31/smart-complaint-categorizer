// Form validation example
document.addEventListener('DOMContentLoaded', function() {
    // Enable Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });

    // Complaint submission form handling
    const complaintForm = document.getElementById('complaint-form');
    if (complaintForm) {
        complaintForm.addEventListener('submit', function(e) {
            const textarea = this.querySelector('textarea');
            if (textarea.value.trim().length < 20) {
                e.preventDefault();
                alert('Please enter at least 20 characters for your complaint.');
                textarea.focus();
            }
        });
    }
});

// Dashboard functionality
function confirmResolve(complaintId) {
    if (confirm('Mark this complaint as resolved?')) {
        fetch(`/resolve/${complaintId}`, { method: 'POST' })
            .then(response => location.reload());
    }
}