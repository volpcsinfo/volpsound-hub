/* VolpSound Hub — Multilingual route navigation & compact Smart CTA bar (v2026.12.31.2)
 * Pure vanilla JS · Zero npm · Preserves query/hash across language switches.
 * Strategy routing:
 *   ES: Android App ($2.99/mo freemium) + 7-Night Kindle Guide + YouTube
 *   EN & other 14 langs: Free WAV Pack ($0+) + Apple Music + YouTube
 *   Android (non-ES): Android App + Free WAV Pack ($0+)
 */
(function initLanguageNavigation() {
    var inPreviewFrame = false;
    try {
        inPreviewFrame = window.self !== window.top && window.location.pathname.indexOf("/volpsound-hub/") === 0;
    } catch (e) {}

    function resolvePreviewUrl(rawHref) {
        if (!inPreviewFrame || !rawHref) return rawHref;
        try {
            var u = new URL(rawHref, window.location.href);
            if (u.origin !== window.location.origin) return rawHref;
            if (u.pathname.indexOf("/volpsound-hub/") !== 0) return rawHref;
            if (!/\.[a-z0-9]+$/i.test(u.pathname)) {
                var p = u.pathname.endsWith("/") ? u.pathname : (u.pathname + "/");
                u.pathname = p + "index.html";
            }
            return u.pathname + u.search + u.hash;
        } catch (err) {
            return rawHref;
        }
    }

    if (inPreviewFrame) {
        try {
            window.parent.postMessage({
                type: "volpsound-hub-nav",
                pathname: window.location.pathname
            }, window.location.origin);
        } catch (err) {}

        document.addEventListener("click", function (e) {
            if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
            var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
            if (!a) return;
            var target = a.getAttribute("target");
            if (target && target !== "_self") return;
            var href = a.getAttribute("href");
            if (!href || href.charAt(0) === "#" || /^(https?:|mailto:|tel:|javascript:)/i.test(href)) return;
            var resolved = resolvePreviewUrl(href);
            if (resolved && resolved !== href) {
                e.preventDefault();
                window.location.href = resolved;
            }
        });
    }

    var selector = document.getElementById("language-selector");
    if (!selector) return;

    selector.addEventListener("change", function (e) {
        var targetUrl = e.target.value;
        var selectedOption = e.target.options[e.target.selectedIndex];
        var lang = selectedOption ? selectedOption.getAttribute("data-lang") : null;
        if (lang) {
            try { localStorage.setItem("volpsound_lang", lang); } catch (err) {}
        }
        if (targetUrl) {
            var next = targetUrl + window.location.search + window.location.hash;
            window.location.href = inPreviewFrame ? resolvePreviewUrl(next) : next;
        }
    });
})();

(function initSmartCTARouting() {
    var SOURCE = "hub";
    var DISMISS_KEY = "volp_cta_bar_dismissed_v3";

    var PLAY_LBL = {
        en: "Android App ($2.99/mo)", es: "App Android ($2.99/mes)", de: "Android-App", fr: "App Android",
        it: "App Android", pt: "App Android", nl: "Android-app", tr: "Android Uygulama",
        ru: "Android-приложение", ko: "Android 앱", ja: "Androidアプリ", el: "Εφαρμογή Android",
        ar: "تطبيق Android", zh: "Android 应用", hi: "Android ऐप", sv: "Android-app"
    };
    var FREE_LBL = {
        en: "Free WAV Pack ($0+)", es: "Pack WAV Gratis ($0+)", de: "Gratis-WAV ($0+)", fr: "Pack WAV gratuit ($0+)",
        it: "WAV gratis ($0+)", pt: "WAV grátis ($0+)", nl: "Gratis WAV ($0+)", tr: "Ücretsiz WAV ($0+)",
        ru: "Бесплатный WAV ($0+)", ko: "무료 WAV ($0+)", ja: "無料WAV ($0+)", el: "Δωρεάν WAV ($0+)",
        ar: "WAV مجاني ($0+)", zh: "免费 WAV ($0+)", hi: "मुफ़्त WAV ($0+)", sv: "Gratis WAV ($0+)"
    };
    var GUIDE_LBL = {
        en: "Kindle Guide", es: "Guía 7 Noches", de: "Guide", fr: "Guide", it: "Guida", pt: "Guia",
        nl: "Gids", tr: "Rehber", ru: "Гид", ko: "가이드", ja: "ガイド", el: "Οδηγός",
        ar: "الدليل", zh: "指南", hi: "गाइड", sv: "Guide"
    };
    var REC_LBL = {
        en: "Quick links", es: "Accesos rápidos", de: "Schnelllinks", fr: "Liens rapides",
        it: "Link rapidi", pt: "Links rápidos", nl: "Snelle links", tr: "Hızlı bağlantılar",
        ru: "Быстрые ссылки", ko: "빠른 링크", ja: "クイックリンク", el: "Γρήγοροι σύνδεσμοι",
        ar: "روابط سريعة", zh: "快捷链接", hi: "त्वरित लिंक", sv: "Snabblänkar"
    };
    var CLOSE_LBL = {
        en: "Close", es: "Cerrar", de: "Schließen", fr: "Fermer", it: "Chiudi", pt: "Fechar",
        nl: "Sluiten", tr: "Kapat", ru: "Закрыть", ko: "닫기", ja: "閉じる", el: "Κλείσιμο",
        ar: "إغلاق", zh: "关闭", hi: "बंद करें", sv: "Stäng"
    };

    var ua = (navigator.userAgent || navigator.vendor || window.opera || "").toLowerCase();
    var isAndroid = /android/i.test(ua);
    var lang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
    var isES = lang === "es";

    var playBase = "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp";
    var referrer = encodeURIComponent("utm_source=" + SOURCE + "&utm_medium=web&utm_campaign=smart_cta_" + lang);
    var playUrl = playBase + "&referrer=" + referrer;
    var freeUrl = "https://volpsound.gumroad.com/l/free-sampler?utm_source=" + SOURCE + "&utm_medium=smart_cta&utm_campaign=free-sampler_" + lang;
    var guideUrl = "https://volpcsinfo.github.io/volpsound-guia?utm_source=" + SOURCE + "&utm_medium=smart_cta&utm_campaign=guia_" + lang;
    var appleUrl = "https://music.apple.com/artist/volpsound/1885946987";
    var youtubeUrl = "https://youtube.com/@volpsound?sub_confirmation=1";

    function applyToDOM() {
        document.querySelectorAll('a[href*="play.google.com/store/apps/details?id=com.volpcs.volptasksapp"]').forEach(function (a) {
            if (a.href.indexOf("referrer=") === -1) a.href = playUrl;
        });

        try {
            if (sessionStorage.getItem(DISMISS_KEY) === "1") return;
        } catch (err) {}

        if (document.getElementById("volp-smart-cta-bar")) return;

        var bar = document.createElement("div");
        bar.id = "volp-smart-cta-bar";
        bar.setAttribute("role", "region");
        bar.setAttribute("aria-label", REC_LBL[lang] || REC_LBL.en);

        function makeLink(href, cls, text) {
            var a = document.createElement("a");
            a.href = href;
            a.target = "_blank";
            a.rel = "noopener noreferrer";
            a.className = cls;
            a.textContent = text;
            return a;
        }

        if (isES) {
            bar.appendChild(makeLink(playUrl, "smart-cta-primary", PLAY_LBL.es));
            bar.appendChild(makeLink(guideUrl, "smart-cta-sec", GUIDE_LBL.es));
            bar.appendChild(makeLink(youtubeUrl, "smart-cta-sec hide-mobile", "YouTube"));
        } else if (isAndroid) {
            bar.appendChild(makeLink(playUrl, "smart-cta-primary", PLAY_LBL[lang] || PLAY_LBL.en));
            bar.appendChild(makeLink(freeUrl, "smart-cta-sec", FREE_LBL[lang] || FREE_LBL.en));
        } else {
            bar.appendChild(makeLink(freeUrl, "smart-cta-primary", FREE_LBL[lang] || FREE_LBL.en));
            bar.appendChild(makeLink(appleUrl, "smart-cta-sec", "Apple Music"));
            bar.appendChild(makeLink(youtubeUrl, "smart-cta-sec hide-mobile", "YouTube"));
        }

        var closeBtn = document.createElement("button");
        closeBtn.type = "button";
        closeBtn.className = "smart-cta-close";
        closeBtn.setAttribute("aria-label", CLOSE_LBL[lang] || CLOSE_LBL.en);
        closeBtn.innerHTML = "&times;";
        closeBtn.addEventListener("click", function () {
            try { sessionStorage.setItem(DISMISS_KEY, "1"); } catch (err) {}
            bar.remove();
        });
        bar.appendChild(closeBtn);

        document.body.appendChild(bar);
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", applyToDOM);
    } else {
        applyToDOM();
    }
})();
