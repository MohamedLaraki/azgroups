console.log("Dashboard AZ loaded");
// Responsive sidebar and mobile menu
document.addEventListener('DOMContentLoaded', function() {
    // Sidebar toggle
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar');
    const dashboardContainer = document.querySelector('.dashboard-container');
    
    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function() {
            dashboardContainer.classList.toggle('sidebar-collapsed');
            sidebarToggle.setAttribute('aria-expanded', 
                dashboardContainer.classList.contains('sidebar-collapsed') ? 'false' : 'true'
            );
        });
    }
    
    // Mobile menu toggle
    const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
    if (mobileMenuToggle) {
        mobileMenuToggle.addEventListener('click', function() {
            sidebar.classList.toggle('mobile-open');
        });
    }
    
    // Close sidebar when clicking outside on mobile
    document.addEventListener('click', function(event) {
        if (window.innerWidth <= 768 && 
            sidebar && 
            !sidebar.contains(event.target) && 
            !mobileMenuToggle.contains(event.target)) {
            sidebar.classList.remove('mobile-open');
        }
    });
    
    // Responsive table handling
    const tables = document.querySelectorAll('.table-modern');
    tables.forEach(table => {
        if (window.innerWidth <= 768) {
            table.classList.add('responsive-table');
        }
    });
    
    // Window resize handling
    let resizeTimer;
    window.addEventListener('resize', function() {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(function() {
            // Adjust sidebar on resize
            if (window.innerWidth <= 768) {
                if (dashboardContainer) {
                    dashboardContainer.classList.remove('sidebar-collapsed');
                }
                tables.forEach(table => {
                    table.classList.add('responsive-table');
                });
            } else {
                tables.forEach(table => {
                    table.classList.remove('responsive-table');
                });
            }
        }, 250);
    });
    
    // Touch gestures for mobile sidebar
    let touchStartX = 0;
    let touchEndX = 0;
    
    document.addEventListener('touchstart', function(e) {
        touchStartX = e.changedTouches[0].screenX;
    });
    
    document.addEventListener('touchend', function(e) {
        touchEndX = e.changedTouches[0].screenX;
        handleSwipe();
    });
    
    function handleSwipe() {
        const swipeThreshold = 50;
        if (touchStartX - touchEndX > swipeThreshold) {
            // Swipe left - close sidebar on mobile
            if (window.innerWidth <= 768 && sidebar) {
                sidebar.classList.remove('mobile-open');
            }
        }
        if (touchEndX - touchStartX > swipeThreshold) {
            // Swipe right - open sidebar on mobile
            if (window.innerWidth <= 768 && sidebar) {
                sidebar.classList.add('mobile-open');
            }
        }
    }
    
    // Adjust content padding based on viewport
    function adjustContentPadding() {
        const navbar = document.querySelector('.top-navbar');
        const contentWrapper = document.querySelector('.content-wrapper');
        
        if (navbar && contentWrapper) {
            const navbarHeight = navbar.offsetHeight;
            contentWrapper.style.paddingTop = `${navbarHeight + 20}px`;
        }
    }
    
    // Initial adjustments
    adjustContentPadding();
    window.addEventListener('resize', adjustContentPadding);
});// Responsive sidebar and mobile menu
document.addEventListener('DOMContentLoaded', function() {
    // Sidebar toggle
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar');
    const dashboardContainer = document.querySelector('.dashboard-container');
    
    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function() {
            dashboardContainer.classList.toggle('sidebar-collapsed');
            sidebarToggle.setAttribute('aria-expanded', 
                dashboardContainer.classList.contains('sidebar-collapsed') ? 'false' : 'true'
            );
        });
    }
    
    // Mobile menu toggle
    const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
    if (mobileMenuToggle) {
        mobileMenuToggle.addEventListener('click', function() {
            sidebar.classList.toggle('mobile-open');
        });
    }
    
    // Close sidebar when clicking outside on mobile
    document.addEventListener('click', function(event) {
        if (window.innerWidth <= 768 && 
            sidebar && 
            !sidebar.contains(event.target) && 
            !mobileMenuToggle.contains(event.target)) {
            sidebar.classList.remove('mobile-open');
        }
    });
    
    // Responsive table handling
    const tables = document.querySelectorAll('.table-modern');
    tables.forEach(table => {
        if (window.innerWidth <= 768) {
            table.classList.add('responsive-table');
        }
    });
    
    // Window resize handling
    let resizeTimer;
    window.addEventListener('resize', function() {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(function() {
            // Adjust sidebar on resize
            if (window.innerWidth <= 768) {
                if (dashboardContainer) {
                    dashboardContainer.classList.remove('sidebar-collapsed');
                }
                tables.forEach(table => {
                    table.classList.add('responsive-table');
                });
            } else {
                tables.forEach(table => {
                    table.classList.remove('responsive-table');
                });
            }
        }, 250);
    });
    
    // Touch gestures for mobile sidebar
    let touchStartX = 0;
    let touchEndX = 0;
    
    document.addEventListener('touchstart', function(e) {
        touchStartX = e.changedTouches[0].screenX;
    });
    
    document.addEventListener('touchend', function(e) {
        touchEndX = e.changedTouches[0].screenX;
        handleSwipe();
    });
    
    function handleSwipe() {
        const swipeThreshold = 50;
        if (touchStartX - touchEndX > swipeThreshold) {
            // Swipe left - close sidebar on mobile
            if (window.innerWidth <= 768 && sidebar) {
                sidebar.classList.remove('mobile-open');
            }
        }
        if (touchEndX - touchStartX > swipeThreshold) {
            // Swipe right - open sidebar on mobile
            if (window.innerWidth <= 768 && sidebar) {
                sidebar.classList.add('mobile-open');
            }
        }
    }
    
    // Adjust content padding based on viewport
    function adjustContentPadding() {
        const navbar = document.querySelector('.top-navbar');
        const contentWrapper = document.querySelector('.content-wrapper');
        
        if (navbar && contentWrapper) {
            const navbarHeight = navbar.offsetHeight;
            contentWrapper.style.paddingTop = `${navbarHeight + 20}px`;
        }
    }
    
    // Initial adjustments
    adjustContentPadding();
    window.addEventListener('resize', adjustContentPadding);
});