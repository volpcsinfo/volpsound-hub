// Navegación por rutas estáticas multilingües (SEO-friendly)
(function initLanguageNavigation() {
    const selector = document.getElementById("language-selector");
    if (!selector) return;

    selector.addEventListener("change", function (e) {
        const targetUrl = e.target.value;
        const selectedOption = e.target.options[e.target.selectedIndex];
        const lang = selectedOption ? selectedOption.getAttribute("data-lang") : null;
        if (lang) {
            try {
                localStorage.setItem("volpsound_lang", lang);
            } catch (err) {}
        }
        if (targetUrl) {
            window.location.href = targetUrl;
        }
    });
})();
