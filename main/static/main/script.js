function toggleMenu() {
    document.getElementById('sidebar').classList.toggle('open');
}

function toggleDescription() {
    document.getElementById('description').classList.toggle('open');
}

document.addEventListener('click', function(event) {
    const sidebar = document.getElementById('sidebar');
    const button = document.querySelector('.button-menu');

    if (!sidebar.contains(event.target) && !button.contains(event.target)) {
        sidebar.classList.remove('open');
    }
});

function toggleSearch() {
    let searchBox = document.getElementById('searchBox');
    searchBox.classList.toggle('active');
}


document.addEventListener("DOMContentLoaded", function () {

    const input = document.getElementById("searchPlaceholder");

    if (!input) return;

    const phrases = [
        "Поиск товаров...",
        "Найди свою идеальную футболку",
        "Новая коллекция уже здесь",
        "Открой свой стиль",
        "Корсет",
        "The best Shop"
    ];

    let phraseIndex = 0;
    let charIndex = 0;
    let deleting = false;

    function typeEffect() {

        // Если пользователь начал вводить текст — останавливаем анимацию
        if (input.value.length > 0) {
            input.placeholder = "";
            return;
        }

        const currentPhrase = phrases[phraseIndex];

        if (!deleting) {
            input.placeholder = currentPhrase.substring(0, charIndex + 1);
            charIndex++;

            if (charIndex === currentPhrase.length) {
                deleting = true;
                setTimeout(typeEffect, 1500);
                return;
            }

        } else {
            input.placeholder = currentPhrase.substring(0, charIndex - 1);
            charIndex--;

            if (charIndex === 0) {
                deleting = false;
                phraseIndex = (phraseIndex + 1) % phrases.length;
            }
        }

        setTimeout(typeEffect, deleting ? 45 : 85);
    }

    typeEffect();

});
