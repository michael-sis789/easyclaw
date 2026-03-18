// EasyClaw - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all components
    initAnimations();
    initMobileMenu();
    initSmoothScroll();
    initFaqAccordion();
});

// Show video modal
function showVideo() {
    const modal = document.createElement('div');
    modal.className = 'modal active';
    modal.innerHTML = `
        <div class="modal-content">
            <div class="p-4 border-b border-gray-700 flex justify-between items-center">
                <h3 class="text-xl font-bold">EasyClaw Demo</h3>
                <button onclick="closeModal(this)" class="text-gray-400 hover:text-white text-2xl">&times;</button>
            </div>
            <div class="p-8 text-center">
                <div class="text-6xl mb-4">🎬</div>
                <p class="text-gray-400 mb-4">Demo video coming soon!</p>
                <p class="text-sm text-gray-500">Subscribe to get notified when the demo is ready.</p>
            </div>
        </div>
    `;
    document.body.appendChild(modal);
    modal.addEventListener('click', function(e) {
        if (e.target === modal) closeModal(modal.querySelector('button'));
    });
}

// Close modal
function closeModal(btn) {
    const modal = btn.closest('.modal');
    modal.remove();
}

// Copy install command
function copyCommand() {
    const command = 'curl -fsSL easyclaw.it.com/install.sh | bash';
    navigator.clipboard.writeText(command).then(() => {
        const btn = document.getElementById('copyBtn');
        const original = btn.innerHTML;
        btn.innerHTML = '✅ Copied!';
        btn.classList.add('bg-green-600');
        setTimeout(() => {
            btn.innerHTML = original;
            btn.classList.remove('bg-green-600');
        }, 2000);
    });
}

// Initialize scroll animations
function initAnimations() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in-up');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.feature-card, section h2').forEach(el => {
        el.style.opacity = '0';
        observer.observe(el);
    });
}

// Mobile menu toggle
function initMobileMenu() {
    const nav = document.querySelector('nav');
    const menuBtn = document.createElement('button');
    menuBtn.className = 'md:hidden text-white text-2xl';
    menuBtn.innerHTML = '☰';
    menuBtn.onclick = toggleMobileMenu;
    nav.querySelector('.flex').appendChild(menuBtn);
}

function toggleMobileMenu() {
    const nav = document.querySelector('nav .hidden.md\\:flex');
    nav.classList.toggle('hidden');
    nav.classList.toggle('absolute');
    nav.classList.toggle('top-16');
    nav.classList.toggle('left-0');
    nav.classList.toggle('right-0');
    nav.classList.toggle('bg-gray-900');
    nav.classList.toggle('p-4');
    nav.classList.toggle('flex-col');
}

// Smooth scroll for anchor links
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
}

// FAQ accordion
function initFaqAccordion() {
    document.querySelectorAll('#faq details').forEach(detail => {
        detail.addEventListener('toggle', function() {
            if (this.open) {
                document.querySelectorAll('#faq details').forEach(d => {
                    if (d !== this) d.open = false;
                });
            }
        });
    });
}

// Track button clicks (for analytics)
function trackClick(action) {
    console.log('Track:', action);
    // Add analytics integration here
}

// Countdown timer for special offers
function startCountdown(hours = 24) {
    const endTime = new Date();
    endTime.setHours(endTime.getHours() + hours);
    
    setInterval(() => {
        const now = new Date();
        const diff = endTime - now;
        
        if (diff <= 0) return;
        
        const h = Math.floor(diff / (1000 * 60 * 60));
        const m = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
        const s = Math.floor((diff % (1000 * 60)) / 1000);
        
        const timer = document.getElementById('countdown');
        if (timer) {
            timer.textContent = `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
        }
    }, 1000);
}
