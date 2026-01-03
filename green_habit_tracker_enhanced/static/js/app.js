// EcoTracker Enhanced JavaScript

// Application state
let currentUser = null;
let isAdmin = false;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    initializeCharts();
    initializeInteractivity();
});

function initializeApp() {
    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Add loading states to buttons
    document.querySelectorAll('.btn').forEach(btn => {
        btn.addEventListener('click', function() {
            if (this.type === 'submit' && !this.classList.contains('btn--disabled')) {
                addLoadingState(this);
            }
        });
    });

    // Mobile navigation toggle
    const navToggle = document.getElementById('navToggle');
    const navMenu = document.getElementById('navMenu');

    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
        });
    }

    // Auto-hide alerts
    setTimeout(() => {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            fadeOut(alert);
        });
    }, 4000);

    // Initialize tooltips and popovers
    initializeTooltips();

    // Initialize form validation
    initializeFormValidation();
}

function initializeCharts() {
    // Dashboard chart
    const dashboardChart = document.getElementById('progressChart');
    if (dashboardChart) {
        createProgressChart(dashboardChart);
    }

    // Admin charts
    const adminCharts = document.querySelectorAll('.admin-chart');
    adminCharts.forEach(chart => {
        createAdminChart(chart);
    });
}

function createProgressChart(canvas) {
    const ctx = canvas.getContext('2d');

    // Generate sample data based on current time to make it more dynamic
    const today = new Date();
    const labels = [];
    const data = [];

    for (let i = 6; i >= 0; i--) {
        const date = new Date(today);
        date.setDate(date.getDate() - i);
        labels.push(date.toLocaleDateString('en', { weekday: 'short' }));
        data.push(Math.floor(Math.random() * 10) + 1); // Random data for demo
    }

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Habits Completed',
                data: data,
                borderColor: getComputedStyle(document.documentElement).getPropertyValue('--primary-color'),
                backgroundColor: 'rgba(50, 205, 50, 0.1)',
                tension: 0.4,
                fill: true,
                pointBackgroundColor: '#32CD32',
                pointBorderColor: '#228B22',
                pointHoverBackgroundColor: '#228B22',
                pointHoverBorderColor: '#32CD32',
                pointRadius: 4,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    titleColor: '#fff',
                    bodyColor: '#fff',
                    borderColor: '#32CD32',
                    borderWidth: 1
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0,0,0,0.1)'
                    },
                    ticks: {
                        stepSize: 1
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            },
            animation: {
                duration: 2000,
                easing: 'easeInOutQuart'
            }
        }
    });
}

function initializeInteractivity() {
    // Add hover effects to cards
    document.querySelectorAll('.feature-card, .stat-card, .habit-card, .admin-btn').forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
            this.style.transition = 'transform 0.3s ease, box-shadow 0.3s ease';
        });

        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });

    // Animate counters on scroll
    const counters = document.querySelectorAll('.stat-content h3, .rank-number-large');
    if (counters.length > 0) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                }
            });
        });

        counters.forEach(counter => observer.observe(counter));
    }

    // Animate progress bars
    animateProgressBars();

    // Initialize search functionality
    initializeSearch();
}

function animateProgressBars() {
    const progressBars = document.querySelectorAll('.progress-fill');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const bar = entry.target;
                const width = bar.style.width;
                bar.style.width = '0%';
                setTimeout(() => {
                    bar.style.width = width;
                    bar.style.transition = 'width 1.5s ease-in-out';
                }, 200);
            }
        });
    });

    progressBars.forEach(bar => observer.observe(bar));
}

function initializeSearch() {
    const searchInput = document.getElementById('userSearch');
    if (searchInput) {
        searchInput.addEventListener('keyup', function() {
            const searchTerm = this.value.toLowerCase();
            const rows = document.querySelectorAll('#usersTableBody tr');

            rows.forEach(row => {
                const username = row.getAttribute('data-username') || '';
                const email = row.getAttribute('data-email') || '';

                if (username.includes(searchTerm) || email.includes(searchTerm)) {
                    row.style.display = '';
                    row.classList.add('fade-in');
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }
}

function initializeFormValidation() {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validateForm(form)) {
                e.preventDefault();
                showNotification('Please fill in all required fields correctly.', 'error');
            }
        });

        // Real-time validation
        const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateField(this);
            });

            input.addEventListener('input', function() {
                clearFieldError(this);
            });
        });
    });
}

function validateForm(form) {
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;

    inputs.forEach(input => {
        if (!validateField(input)) {
            isValid = false;
        }
    });

    return isValid;
}

function validateField(field) {
    const value = field.value.trim();
    let isValid = true;
    let errorMessage = '';

    if (!value) {
        isValid = false;
        errorMessage = 'This field is required.';
    } else if (field.type === 'email' && !isValidEmail(value)) {
        isValid = false;
        errorMessage = 'Please enter a valid email address.';
    } else if (field.type === 'number') {
        const min = parseInt(field.getAttribute('min'));
        const max = parseInt(field.getAttribute('max'));
        const num = parseInt(value);

        if (isNaN(num) || (min && num < min) || (max && num > max)) {
            isValid = false;
            errorMessage = `Please enter a number between ${min || 0} and ${max || 'infinity'}.`;
        }
    }

    if (isValid) {
        field.classList.remove('error');
        clearFieldError(field);
    } else {
        field.classList.add('error');
        showFieldError(field, errorMessage);
    }

    return isValid;
}

function showFieldError(field, message) {
    clearFieldError(field);
    const errorDiv = document.createElement('div');
    errorDiv.className = 'field-error';
    errorDiv.textContent = message;
    errorDiv.style.color = 'var(--danger-color)';
    errorDiv.style.fontSize = '0.875rem';
    errorDiv.style.marginTop = '0.25rem';

    field.parentNode.appendChild(errorDiv);
    field.style.borderColor = 'var(--danger-color)';
}

function clearFieldError(field) {
    const existingError = field.parentNode.querySelector('.field-error');
    if (existingError) {
        existingError.remove();
    }
    field.style.borderColor = '';
}

function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function initializeTooltips() {
    const elementsWithTooltips = document.querySelectorAll('[data-tooltip]');
    elementsWithTooltips.forEach(element => {
        element.addEventListener('mouseenter', showTooltip);
        element.addEventListener('mouseleave', hideTooltip);
    });
}

function showTooltip(e) {
    const tooltip = document.createElement('div');
    tooltip.className = 'tooltip';
    tooltip.textContent = e.target.getAttribute('data-tooltip');
    tooltip.style.cssText = `
        position: absolute;
        background: rgba(0, 0, 0, 0.8);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 4px;
        font-size: 0.875rem;
        z-index: 10000;
        pointer-events: none;
        white-space: nowrap;
    `;

    document.body.appendChild(tooltip);

    const rect = e.target.getBoundingClientRect();
    tooltip.style.left = rect.left + (rect.width / 2) - (tooltip.offsetWidth / 2) + 'px';
    tooltip.style.top = rect.top - tooltip.offsetHeight - 5 + 'px';
}

function hideTooltip() {
    const tooltip = document.querySelector('.tooltip');
    if (tooltip) {
        tooltip.remove();
    }
}

// Utility functions
function showNotification(message, type = 'info', duration = 4000) {
    const notification = document.createElement('div');
    notification.className = `alert alert--${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 9999;
        max-width: 400px;
        animation: slideIn 0.3s ease;
    `;

    document.body.appendChild(notification);

    setTimeout(() => {
        fadeOut(notification);
    }, duration);
}

function fadeOut(element) {
    element.style.opacity = '0';
    element.style.transform = 'translateX(100%)';
    element.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
    setTimeout(() => {
        if (element.parentNode) {
            element.parentNode.removeChild(element);
        }
    }, 300);
}

function addLoadingState(button) {
    const originalText = button.textContent;
    button.textContent = 'Loading...';
    button.style.opacity = '0.7';
    button.style.pointerEvents = 'none';

    setTimeout(() => {
        button.textContent = originalText;
        button.style.opacity = '1';
        button.style.pointerEvents = 'auto';
    }, 2000);
}

function formatDate(dateString) {
    const options = { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric' 
    };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

function animateCounter(element) {
    const target = parseInt(element.textContent) || 0;
    const duration = 2000;
    const step = target / (duration / 16);
    let current = 0;

    const timer = setInterval(() => {
        current += step;
        element.textContent = Math.floor(current);

        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
        }
    }, 16);
}

// Habit completion functionality
function setupHabitCompletion() {
    document.querySelectorAll('.complete-habit-btn').forEach(btn => {
        btn.addEventListener('click', async function() {
            const habitId = this.dataset.habitId;
            const habitName = this.dataset.habitName;
            const points = this.dataset.points;

            // Disable button immediately
            this.disabled = true;
            const originalText = this.textContent;
            this.textContent = 'Processing...';

            try {
                const response = await fetch('/complete_habit', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({habit_id: parseInt(habitId)})
                });

                const result = await response.json();

                if (result.success) {
                    this.textContent = '✅ Completed Today';
                    this.classList.remove('btn--primary');
                    this.classList.add('btn--success', 'btn--disabled');

                    // Show success animation
                    this.style.animation = 'pulse 0.6s ease-in-out';

                    showNotification(`Great! You earned ${result.points} points for "${habitName}"!`, 'success');

                    if (result.new_badges > 0) {
                        setTimeout(() => {
                            showNotification(`🎉 You earned ${result.new_badges} new badge(s)!`, 'success');
                        }, 1500);
                    }

                    // Update points display if it exists
                    updatePointsDisplay(result.points);

                } else {
                    this.disabled = false;
                    this.textContent = originalText;
                    showNotification(result.message || 'Error completing habit', 'error');
                }
            } catch (error) {
                this.disabled = false;
                this.textContent = originalText;
                showNotification('Network error. Please try again.', 'error');
            }
        });
    });
}

function updatePointsDisplay(pointsEarned) {
    const pointsElements = document.querySelectorAll('.user-points, .stat-content h3');
    pointsElements.forEach(element => {
        if (element.textContent.includes('points') || !isNaN(parseInt(element.textContent))) {
            const currentPoints = parseInt(element.textContent) || 0;
            const newPoints = currentPoints + pointsEarned;
            element.textContent = newPoints;

            // Add animation
            element.style.animation = 'pulse 0.6s ease-in-out';
        }
    });
}

// Filter functionality
function setupFilters() {
    // Habit category filter
    window.filterHabits = function(category) {
        const habits = document.querySelectorAll('.habit-card');
        const tabs = document.querySelectorAll('.filter-tab');

        // Update active tab
        tabs.forEach(tab => tab.classList.remove('active'));
        event.target.classList.add('active');

        // Filter habits with animation
        habits.forEach(habit => {
            const habitCategory = habit.dataset.category;
            if (category === 'all' || habitCategory === category) {
                habit.style.display = 'block';
                habit.style.animation = 'fadeIn 0.5s ease';
            } else {
                habit.style.animation = 'fadeOut 0.3s ease';
                setTimeout(() => {
                    habit.style.display = 'none';
                }, 300);
            }
        });
    };

    // Admin table filters
    window.filterHabitsTable = function() {
        const filterValue = document.getElementById('categoryFilter').value;
        const rows = document.querySelectorAll('#habitsTableBody tr');

        rows.forEach(row => {
            const category = row.dataset.category;
            if (filterValue === '' || category === filterValue) {
                row.style.display = '';
                row.classList.add('fade-in');
            } else {
                row.style.display = 'none';
            }
        });
    };
}

// Modal functionality
function setupModals() {
    // Add habit modal
    window.openAddHabitModal = function() {
        document.getElementById('addHabitModal').style.display = 'block';
    };

    window.closeAddHabitModal = function() {
        document.getElementById('addHabitModal').style.display = 'none';
    };

    // Edit habit modal
    window.closeEditHabitModal = function() {
        document.getElementById('editHabitModal').style.display = 'none';
    };

    window.editHabit = function(id, name, description, points, category) {
        document.getElementById('editHabitName').value = name;
        document.getElementById('editHabitDescription').value = description;
        document.getElementById('editHabitPoints').value = points;
        document.getElementById('editHabitCategory').value = category;
        document.getElementById('editHabitForm').action = '/admin/edit_habit/' + id;
        document.getElementById('editHabitModal').style.display = 'block';
    };

    // Badge modals
    window.openAddBadgeModal = function() {
        document.getElementById('addBadgeModal').style.display = 'block';
    };

    window.closeAddBadgeModal = function() {
        document.getElementById('addBadgeModal').style.display = 'none';
    };

    window.closeEditBadgeModal = function() {
        document.getElementById('editBadgeModal').style.display = 'none';
    };

    window.editBadge = function(id, name, description, threshold, icon, color) {
        document.getElementById('editBadgeName').value = name;
        document.getElementById('editBadgeDescription').value = description;
        document.getElementById('editBadgeThreshold').value = threshold;
        document.getElementById('editBadgeIcon').value = icon;
        document.getElementById('editBadgeColor').value = color;
        document.getElementById('editBadgeForm').action = '/admin/edit_badge/' + id;
        document.getElementById('editBadgeModal').style.display = 'block';
    };

    // User edit modal
    window.editUser = function(userId) {
        showNotification('User edit functionality - Can be extended with a modal form', 'info');
    };

    // Close modals when clicking outside
    window.onclick = function(event) {
        const modals = document.querySelectorAll('.modal');
        modals.forEach(modal => {
            if (event.target === modal) {
                modal.style.display = 'none';
            }
        });
    };
}

// Custom habit functionality
function setupCustomHabits() {
    const addCustomHabitBtn = document.getElementById('addCustomHabitBtn');
    const addCustomHabitModal = document.getElementById('addCustomHabitModal');

    if (addCustomHabitBtn && addCustomHabitModal) {
        addCustomHabitBtn.onclick = function() {
            addCustomHabitModal.style.display = 'block';
        };

        const closeBtn = addCustomHabitModal.querySelector('.close');
        if (closeBtn) {
            closeBtn.onclick = function() {
                addCustomHabitModal.style.display = 'none';
            };
        }

        const form = document.getElementById('addCustomHabitForm');
        if (form) {
            form.addEventListener('submit', async function(e) {
                e.preventDefault();

                const formData = {
                    name: document.getElementById('customHabitName').value,
                    description: document.getElementById('customHabitDescription').value,
                    points: parseInt(document.getElementById('customHabitPoints').value),
                    category: document.getElementById('customHabitCategory').value
                };

                try {
                    const response = await fetch('/add_custom_habit', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify(formData)
                    });

                    const result = await response.json();

                    if (result.success) {
                        addCustomHabitModal.style.display = 'none';
                        showNotification('Custom habit added successfully!', 'success');
                        setTimeout(() => {
                            location.reload();
                        }, 1000);
                    } else {
                        showNotification('Error adding custom habit', 'error');
                    }
                } catch (error) {
                    showNotification('Network error. Please try again.', 'error');
                }
            });
        }
    }
}

// Admin functionality
function setupAdminFunctions() {
    // Generate report function
    window.generateReport = function() {
        showNotification('Refreshing report data...', 'info');
        setTimeout(() => {
            location.reload();
        }, 1000);
    };
}

// CSS animations
const css = `
@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.05); }
    100% { transform: scale(1); }
}

@keyframes fadeOut {
    from { opacity: 1; }
    to { opacity: 0; }
}

.error {
    border-color: var(--danger-color) !important;
    box-shadow: 0 0 0 2px rgba(220, 53, 69, 0.2) !important;
}
`;

// Inject CSS
const style = document.createElement('style');
style.textContent = css;
document.head.appendChild(style);

// Initialize all functionality when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    setupHabitCompletion();
    setupFilters();
    setupModals();
    setupCustomHabits();
    setupAdminFunctions();
});

// Export functions for global use
window.EcoTracker = {
    showNotification,
    formatDate,
    animateCounter,
    validateForm,
    fadeOut,
    addLoadingState
};

// Service Worker registration for PWA (optional)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/service-worker.js')
            .then(function(registration) {
                console.log('ServiceWorker registration successful');
            })
            .catch(function(err) {
                console.log('ServiceWorker registration failed');
            });
    });
}
