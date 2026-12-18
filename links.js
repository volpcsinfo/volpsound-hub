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


// VolpSound Smart CTA routing (localized in 16 languages).
// Android -> Google Play (with UTM referrer) | iOS / desktop -> Gumroad + Apple Music + YouTube.
(function initSmartCTARouting() {
    var SOURCE = "hub";
    var LBL = {"en": ["Get on Google Play", "Offline Pack (Gumroad)"], "es": ["Descargar en Google Play", "Pack Offline (Gumroad)"], "de": ["Bei Google Play laden", "Offline-Pack (Gumroad)"], "fr": ["Télécharger sur Google Play", "Pack hors ligne (Gumroad)"], "it": ["Scarica su Google Play", "Pack offline (Gumroad)"], "pt": ["Baixar no Google Play", "Pacote offline (Gumroad)"], "nl": ["Downloaden op Google Play", "Offline pakket (Gumroad)"], "tr": ["Google Play’den indir", "Çevrimdışı paket (Gumroad)"], "ru": ["Скачать в Google Play", "Офлайн-пакет (Gumroad)"], "ko": ["Google Play에서 받기", "오프라인 팩 (Gumroad)"], "ja": ["Google Playで入手", "オフラインパック (Gumroad)"], "el": ["Λήψη στο Google Play", "Πακέτο Offline (Gumroad)"], "ar": ["احصل عليه من Google Play", "حزمة أوفلاين (Gumroad)"], "zh": ["在 Google Play 下载", "离线包 (Gumroad)"], "hi": ["Google Play पर पाएं", "ऑफ़लाइन पैक (Gumroad)"], "sv": ["Hämta på Google Play", "Offlinepaket (Gumroad)"]};
    var DESK = {"en": "Offline / Desktop Pack (Gumroad)", "es": "Pack Offline / Desktop (Gumroad)", "de": "Offline-/Desktop-Pack (Gumroad)", "fr": "Pack hors ligne / Desktop (Gumroad)", "it": "Pack offline / Desktop (Gumroad)", "pt": "Pacote offline / Desktop (Gumroad)", "nl": "Offline / Desktop-pakket (Gumroad)", "tr": "Çevrimdışı / Masaüstü paket (Gumroad)", "ru": "Офлайн / Desktop-пакет (Gumroad)", "ko": "오프라인 / 데스크톱 팩 (Gumroad)", "ja": "オフライン / デスクトップパック (Gumroad)", "el": "Πακέτο Offline / Desktop (Gumroad)", "ar": "حزمة أوفلاين / سطح المكتب (Gumroad)", "zh": "离线 / 桌面包 (Gumroad)", "hi": "ऑफ़लाइन / डेस्कटॉप पैक (Gumroad)", "sv": "Offline-/skrivbordspaket (Gumroad)"};
    var REC = {"en": "Recommended for your device", "es": "Recomendado para tu dispositivo", "de": "Empfohlen für dein Gerät", "fr": "Recommandé pour votre appareil", "it": "Consigliato per il tuo dispositivo", "pt": "Recomendado para o seu dispositivo", "nl": "Aanbevolen voor jouw apparaat", "tr": "Cihazın için önerilen", "ru": "Рекомендуем для вашего устройства", "ko": "내 기기에 추천", "ja": "お使いのデバイスにおすすめ", "el": "Προτείνεται για τη συσκευή σας", "ar": "موصى به لجهازك", "zh": "为你的设备推荐", "hi": "आपके डिवाइस के लिए अनुशंसित", "sv": "Rekommenderas för din enhet"};
    var ua = (navigator.userAgent || navigator.vendor || window.opera || "").toLowerCase();
    var isAndroid = /android/i.test(ua);
    var isIOS = /iphone|ipad|ipod/i.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

    var lang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
    var L = LBL[lang] || LBL.en;
    var deskLabel = DESK[lang] || DESK.en;
    var recLabel = REC[lang] || REC.en;

    var playBase = "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp";
    var referrer = encodeURIComponent("utm_source=" + SOURCE + "&utm_medium=web&utm_campaign=smart_cta_" + lang);
    var playUrl = playBase + "&referrer=" + referrer;
    var gumroadUrl = "https://volpsound.gumroad.com/?utm_source=" + SOURCE + "&utm_medium=web&utm_campaign=smart_cta_" + lang;
    var appleUrl = "https://music.apple.com/es/artist/volpsound/1885946987";
    var youtubeUrl = "https://youtube.com/@volpsound?sub_confirmation=1";

    window.VOLPSOUND_SMART_CTA = {
        device: isAndroid ? "android" : (isIOS ? "ios" : "desktop"),
        primaryUrl: isAndroid ? playUrl : gumroadUrl,
        secondaryUrl: isAndroid ? gumroadUrl : appleUrl,
        youtubeUrl: youtubeUrl, playUrl: playUrl, gumroadUrl: gumroadUrl, appleUrl: appleUrl
    };

    function applyToDOM() {
        // 1. Tag existing Google Play links with the UTM referrer
        document.querySelectorAll('a[href*="play.google.com/store/apps/details?id=com.volpcs.volptasksapp"]').forEach(function (a) {
            if (a.href.indexOf("referrer=") === -1) a.href = playUrl;
        });

        // 2. Optional explicit hooks (data-smart-cta) keep their static text on desktop / iOS
        if (isAndroid) {
            document.querySelectorAll("[data-smart-cta='primary']").forEach(function (el) {
                el.setAttribute("href", playUrl); el.textContent = L[0];
            });
            document.querySelectorAll("[data-smart-cta='secondary']").forEach(function (el) {
                el.setAttribute("href", gumroadUrl); el.textContent = L[1];
            });
        }

        // 3. Small dismissible device-aware bar
        if (document.getElementById("volp-smart-cta-bar")) return;
        var bar = document.createElement("div");
        bar.id = "volp-smart-cta-bar";
        bar.setAttribute("role", "region");
        bar.setAttribute("aria-label", recLabel);
        bar.style.cssText = [
            "position:fixed", "bottom:14px", "left:50%", "transform:translateX(-50%)", "z-index:9999",
            "display:flex", "flex-wrap:wrap", "align-items:center", "justify-content:center", "gap:8px",
            "padding:10px 14px", "background:rgba(15,23,42,0.96)", "color:#f8fafc",
            "border:1px solid rgba(148,163,184,0.35)", "border-radius:12px", "box-shadow:0 8px 24px rgba(0,0,0,0.35)",
            "font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif", "font-size:13px", "max-width:94vw",
            "backdrop-filter:blur(6px)"
        ].join(";");

        var btnPrimaryStyle = "display:inline-block;padding:6px 12px;border-radius:8px;background:#38bdf8;color:#0f172a;font-weight:700;text-decoration:none;white-space:nowrap;";
        var btnSecStyle = "display:inline-block;padding:6px 11px;border-radius:8px;background:rgba(255,255,255,0.1);color:#f8fafc;font-weight:600;text-decoration:none;border:1px solid rgba(255,255,255,0.2);white-space:nowrap;";
        var closeStyle = "background:transparent;border:none;color:#94a3b8;font-size:16px;cursor:pointer;padding:0 4px;line-height:1;";

        function link(href, style, text) {
            var a = document.createElement("a");
            a.href = href; a.target = "_blank"; a.rel = "noopener"; a.style.cssText = style; a.textContent = text;
            return a;
        }
        if (isAndroid) {
            bar.appendChild(link(playUrl, btnPrimaryStyle, "\u25B6 " + L[0]));
            bar.appendChild(link(gumroadUrl, btnSecStyle, L[1]));
        } else {
            bar.appendChild(link(gumroadUrl, btnPrimaryStyle, "\u2605 " + (isIOS ? "iOS" : "Desktop") + ": " + deskLabel));
            bar.appendChild(link(appleUrl, btnSecStyle, "Apple Music"));
            bar.appendChild(link(youtubeUrl, btnSecStyle, "YouTube"));
        }
        var closeBtn = document.createElement("button");
        closeBtn.type = "button"; closeBtn.setAttribute("aria-label", "Close"); closeBtn.style.cssText = closeStyle;
        closeBtn.innerHTML = "&times;";
        closeBtn.addEventListener("click", function () { bar.remove(); });
        bar.appendChild(closeBtn);
        document.body.appendChild(bar);
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", applyToDOM);
    } else {
        applyToDOM();
    }
})();
