// Tinan automátiku iha footer
document.getElementById('year').textContent = new Date().getFullYear();

// Taka menu iha telemóvel depois klik link
const menu = document.getElementById('menu');
document.querySelectorAll('#menu .nav-link').forEach(function (link) {
    link.addEventListener('click', function () {
        if (menu.classList.contains('show')) {
            bootstrap.Collapse.getOrCreateInstance(menu).hide();
        }
    });
});

// Animasaun bainhira scroll
if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('show');
                observer.unobserve(entry.target);
            }
        });
    });
    document.querySelectorAll('.reveal').forEach(function (el) {
        observer.observe(el);
    });
}

// Prevene haruka mensajen dala rua
const contactForm = document.getElementById('contactForm');
contactForm.addEventListener('submit', function () {
    const button = contactForm.querySelector('button[type="submit"]');
    button.disabled = true;
    button.textContent = 'Haruka hela...';
});