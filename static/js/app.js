// Smart Parking Management System - JavaScript
// Chart.js, AJAX real-time updates, interactions

document.addEventListener('DOMContentLoaded', function() {
    // Mobile sidebar toggle
    const sidebar = document.querySelector('.sidebar');
    const toggleBtn = document.getElementById('sidebar-toggle');
    if (toggleBtn) {
        toggleBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // Initialize dashboard charts
    initDashboardCharts();

    // Slots page real-time updates
    if (document.querySelector('.slots-grid')) {
        updateSlots();
        setInterval(updateSlots, 10000); // Update every 10s
    }

    // Form submissions AJAX
    handleAJAXForms();
});

function initDashboardCharts() {
    const pieCtx = document.getElementById('occupancyChart');
    if (pieCtx) {
        new Chart(pieCtx, {
            type: 'pie',
            data: {
                labels: ['Available', 'Occupied'],
                datasets: [{
                    data: [availableCount, occupiedCount], // Global vars or fetch
                    backgroundColor: ['#22C55E', '#EF4444']
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        labels: { color: '#F3F4F6' }
                    }
                }
            }
        });
    }

    const barCtx = document.getElementById('usageChart');
    if (barCtx) {
        new Chart(barCtx, {
            type: 'bar',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
                datasets: [{
                    label: 'Bookings',
                    data: [12, 19, 3, 5, 2],
                    backgroundColor: '#22C55E'
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: { beginAtZero: true, ticks: { color: '#F3F4F6' } },
                    x: { ticks: { color: '#F3F4F6' } }
                },
                plugins: {
                    legend: { labels: { color: '#F3F4F6' } }
                }
            }
        });
    }
}

function updateSlots() {
    fetch('/api/slots')
        .then(response => response.json())
        .then(slots => {
            slots.forEach(slot => {
                const slotEl = document.querySelector(`[data-slot-id="${slot.id}"]`);
                if (slotEl) {
                    slotEl.className = `slot ${slot.status}`;
                    slotEl.querySelector('.slot-number').textContent = slot.number;
                }
            });
        })
        .catch(error => console.error('Error updating slots:', error));
}

function handleAJAXForms() {
    const forms = document.querySelectorAll('.ajax-form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            
            fetch(this.action, {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showAlert('success', data.message);
                    updateSlots();
                    // Redirect or update UI
                } else {
                    showAlert('danger', data.error);
                }
            })
            .catch(error => {
                showAlert('danger', 'Error occurred');
            });
        });
    });
}

function showAlert(type, message) {
    const alert = document.createElement('div');
    alert.className = `alert alert-${type}`;
    alert.textContent = message;
    document.querySelector('.main-content').insertBefore(alert, document.querySelector('.main-content').firstChild);
    setTimeout(() => alert.remove(), 5000);
}

// Animate counters
function animateCounters() {
    const counters = document.querySelectorAll('.stat-number');
    counters.forEach(counter => {
        const target = parseInt(counter.textContent);
        const increment = target / 100;
        let current = 0;
        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                counter.textContent = target;
                clearInterval(timer);
            } else {
                counter.textContent = Math.floor(current);
            }
        }, 20);
    });
}

// Slot click handler
document.addEventListener('click', function(e) {
    if (e.target.closest('.slot.available')) {
        const slotId = e.target.closest('.slot').dataset.slotId;
        window.location.href = `/booking/${slotId}`;
    }
});

if (document.querySelector('.slots-grid')) {
    animateCounters();
}

