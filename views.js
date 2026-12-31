/* VolpSound Hub — Interactive Engine for Gumroad, Apple Music & YouTube Views (v2026.12.31.1)
 * Trust-first & conversion-focused: zero exposed creator analytics (no CTR,
 * impressions, subscriber deltas, country shares, revenue, or raw play/view counts).
 * Drives Gumroad WAV sales, Apple Music plays, and Android App installs.
 * Pure vanilla JS · Zero npm · Unique SVG IDs · Full RTL support.
 */
(function () {
    "use strict";

    var DATA = window.VOLPSOUND_DATA;
    var I18N = window.VOLPSOUND_I18N;
    var GI18N = window.VOLPSOUND_GUMROAD_I18N || {};
    if (!DATA || !I18N) return;

    var lang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
    var T = I18N[lang] || I18N.en;
    var EN = I18N.en;
    var GT = GI18N[lang] || GI18N.en || {};
    var GEN = GI18N.en || {};
    var isES = lang === "es";
    var root = document.getElementById("volp-dynamic-view");
    if (!root) return;

    var viewType = root.getAttribute("data-view");
    var svgSeq = 0;

    function t(key) {
        return T[key] !== undefined ? T[key] : (EN[key] !== undefined ? EN[key] : key);
    }

    function gt(key) {
        return GT[key] !== undefined ? GT[key] : (GEN[key] !== undefined ? GEN[key] : key);
    }

    function colorLabel(code) {
        if (T.colors && T.colors[code]) return T.colors[code];
        return (EN.colors && EN.colors[code]) || code;
    }

    function gumColorLabel(code) {
        if (GT.colors && GT.colors[code]) return GT.colors[code];
        return (GEN.colors && GEN.colors[code]) || code;
    }

    function esc(str) {
        return String(str == null ? "" : str)
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function gumUrl(url, slug, medium) {
        var sep = url.indexOf("?") === -1 ? "?" : "&";
        return url + sep + "utm_source=hub&utm_medium=" + encodeURIComponent(medium) + "&utm_campaign=" + encodeURIComponent(slug + "_" + lang);
    }

    function matchBand(hz, band) {
        if (band === "all") return true;
        if (!hz) return false;
        if (band === "low") return hz >= 4000 && hz <= 5500;
        if (band === "mid") return hz >= 6000 && hz <= 7500;
        if (band === "high") return hz >= 8000 && hz <= 9500;
        if (band === "ultra") return hz >= 10000 && hz <= 12000;
        return true;
    }

    function getSingleUrl(hz) {
        if (!hz) return null;
        for (var i = 0; i < DATA.appleMusicSingles.length; i++) {
            if (DATA.appleMusicSingles[i].hz === hz) return DATA.appleMusicSingles[i].url;
        }
        return null;
    }

    function getYtUrlById(id) {
        return id ? "https://youtu.be/" + id : null;
    }

    function formatKhz(hz) {
        return (hz % 1000 === 0 ? hz / 1000 : (hz / 1000).toFixed(1)) + " kHz";
    }

    /* Inline SVG acoustic notch-spectrum graphic harmonized with the 6-band VolpSound logo */
    function renderSpectrumSvg(hz, colorCode, badgeText, primaryLabel) {
        svgSeq += 1;
        var uid = "vspec-" + svgSeq;
        var colorObj = DATA.noiseColors[colorCode] || { hex: "#6cc2f5" };
        var strokeHex = colorObj.hex;
        var notchX = 160;
        if (hz) {
            var norm = Math.max(0, Math.min(1, (hz - 4000) / 8000));
            notchX = Math.round(62 + norm * 196);
        }
        var lines = [];
        var topLabel = primaryLabel || (hz ? formatKhz(hz) : "Broadband");
        for (var row = 0; row < 7; row++) {
            var baseY = 58 + row * 12;
            var amp = hz ? 24 + (row === 3 ? 6 : 0) : 0;
            var path;
            if (hz) {
                var l1 = notchX - 38;
                var l2 = notchX - 16;
                var r1 = notchX + 16;
                var r2 = notchX + 38;
                path = "M 16 " + baseY +
                    " L " + l1 + " " + baseY +
                    " C " + l2 + " " + baseY + ", " + (notchX - 10) + " " + (baseY + amp) + ", " + notchX + " " + (baseY + amp) +
                    " C " + (notchX + 10) + " " + (baseY + amp) + ", " + r1 + " " + baseY + ", " + r2 + " " + baseY +
                    " L 304 " + baseY;
            } else {
                var wave = (row % 2 === 0 ? -5 : 5);
                path = "M 16 " + baseY + " Q 96 " + (baseY + wave) + ", 160 " + baseY + " T 304 " + baseY;
            }
            var opacity = (0.14 + (row === 3 ? 0.62 : row * 0.04)).toFixed(2);
            var sw = row === 3 ? "2" : "1";
            lines.push('<path d="' + path + '" fill="none" stroke="' + (row === 3 ? strokeHex : "#8f99a3") + '" stroke-opacity="' + opacity + '" stroke-width="' + sw + '"/>');
        }
        var axisLine = hz ? '<line x1="' + notchX + '" y1="26" x2="' + notchX + '" y2="148" stroke="' + strokeHex + '" stroke-opacity="0.3" stroke-dasharray="3 3"/>' : "";
        return (
            '<svg viewBox="0 0 320 180" aria-hidden="true" focusable="false">' +
                '<defs><linearGradient id="' + uid + '" x1="0" y1="0" x2="0" y2="1">' +
                    '<stop offset="0%" stop-color="#11192a"/><stop offset="100%" stop-color="#080b12"/>' +
                '</linearGradient></defs>' +
                '<rect width="320" height="180" fill="url(#' + uid + ')"/>' +
                /* Subtle 6-band top stripe echoing official VolpSound logo */
                '<rect x="0" y="0" width="53.3" height="3" fill="#6b4b38"/>' +
                '<rect x="53.3" y="0" width="53.3" height="3" fill="#8b5a55"/>' +
                '<rect x="106.6" y="0" width="53.3" height="3" fill="#a86e86"/>' +
                '<rect x="160" y="0" width="53.3" height="3" fill="#8f99a3"/>' +
                '<rect x="213.3" y="0" width="53.3" height="3" fill="#2d5f8d"/>' +
                '<rect x="266.6" y="0" width="53.4" height="3" fill="#5f3b85"/>' +
                axisLine +
                lines.join("") +
                '<text x="16" y="30" fill="#f3f6fb" font-family="IBM Plex Mono, monospace" font-size="12.5" font-weight="600">' + esc(topLabel) + '</text>' +
                '<text x="304" y="30" text-anchor="end" fill="#8b96aa" font-family="IBM Plex Mono, monospace" font-size="10.5">' + esc(badgeText) + '</text>' +
                '<text x="16" y="164" fill="#64748b" font-family="IBM Plex Mono, monospace" font-size="9.5">4 kHz</text>' +
                '<text x="160" y="164" text-anchor="middle" fill="#64748b" font-family="IBM Plex Mono, monospace" font-size="9.5">8 kHz</text>' +
                '<text x="304" y="164" text-anchor="end" fill="#64748b" font-family="IBM Plex Mono, monospace" font-size="9.5">12 kHz</text>' +
            '</svg>'
        );
    }

    function renderPackCoverSvg(product) {
        svgSeq += 1;
        var uid = "vpack-" + svgSeq;
        var colorObj = DATA.noiseColors[product.color] || { hex: "#6cc2f5" };
        var accent = colorObj.hex;
        var isBundle = product.category === "bundle";
        var bars = [];
        var palette = ["#6b4b38", "#8b5a55", "#a86e86", "#8f99a3", "#2d5f8d", "#5f3b85"];
        for (var i = 0; i < 6; i++) {
            var x = i * 53.34;
            var op = isBundle ? "0.42" : "0.14";
            bars.push('<rect x="' + x.toFixed(1) + '" y="0" width="54" height="180" fill="' + palette[i] + '" fill-opacity="' + op + '"/>');
        }
        var waves = [];
        for (var r = 0; r < 5; r++) {
            var by = 72 + r * 12;
            var d;
            if (product.category === "notch" || product.category === "bundle" || product.category === "free") {
                var cx = 160;
                var amp = (r === 2 ? 24 : 16);
                d = "M 16 " + by + " L " + (cx - 46) + " " + by + " C " + (cx - 22) + " " + by + ", " + (cx - 12) + " " + (by + amp) + ", " + cx + " " + (by + amp) + " C " + (cx + 12) + " " + (by + amp) + ", " + (cx + 22) + " " + by + ", " + (cx + 46) + " " + by + " L 304 " + by;
            } else {
                var w = (r % 2 === 0 ? -7 : 7);
                d = "M 16 " + by + " Q 88 " + (by + w) + ", 160 " + by + " T 304 " + by;
            }
            waves.push('<path d="' + d + '" fill="none" stroke="' + (r === 2 ? accent : "#cbd5e1") + '" stroke-opacity="' + (r === 2 ? "0.9" : "0.24") + '" stroke-width="' + (r === 2 ? "2.2" : "1") + '"/>');
        }
        return (
            '<svg viewBox="0 0 320 180" aria-hidden="true" focusable="false">' +
                '<defs><linearGradient id="' + uid + '" x1="0" y1="0" x2="0" y2="1">' +
                    '<stop offset="0%" stop-color="#0e1422" stop-opacity="0.65"/><stop offset="100%" stop-color="#080b12" stop-opacity="0.96"/>' +
                '</linearGradient></defs>' +
                '<rect width="320" height="180" fill="#080b12"/>' +
                bars.join("") +
                '<rect width="320" height="180" fill="url(#' + uid + ')"/>' +
                '<rect x="0" y="0" width="53.3" height="3" fill="#6b4b38"/>' +
                '<rect x="53.3" y="0" width="53.3" height="3" fill="#8b5a55"/>' +
                '<rect x="106.6" y="0" width="53.3" height="3" fill="#a86e86"/>' +
                '<rect x="160" y="0" width="53.3" height="3" fill="#8f99a3"/>' +
                '<rect x="213.3" y="0" width="53.3" height="3" fill="#2d5f8d"/>' +
                '<rect x="266.6" y="0" width="53.4" height="3" fill="#5f3b85"/>' +
                waves.join("") +
                '<text x="16" y="30" fill="#f3f6fb" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600">' + esc(product.hzLabel) + '</text>' +
                '<text x="304" y="30" text-anchor="end" fill="' + accent + '" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600">' + esc(product.price) + '</text>' +
                '<text x="16" y="162" fill="#94a3b8" font-family="IBM Plex Mono, monospace" font-size="10">' + esc(product.tracks + " " + gt("tracks")) + '</text>' +
                '<text x="304" y="162" text-anchor="end" fill="#94a3b8" font-family="IBM Plex Mono, monospace" font-size="10">' + esc(product.lengthLabel) + '</text>' +
            '</svg>'
        );
    }

    function copyText(url, btn) {
        function markCopied() {
            var orig = btn.getAttribute("data-orig") || btn.textContent;
            btn.setAttribute("data-orig", orig);
            btn.textContent = t("copied");
            btn.classList.add("copied");
            setTimeout(function () {
                btn.textContent = orig;
                btn.classList.remove("copied");
            }, 1500);
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(url).then(markCopied).catch(function () {
                fallbackCopy(url, markCopied);
            });
        } else {
            fallbackCopy(url, markCopied);
        }
    }

    function fallbackCopy(text, cb) {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); cb(); } catch (e) {}
        document.body.removeChild(ta);
    }

    function bindCopyButtons(container) {
        container.querySelectorAll("[data-copy-url]").forEach(function (btn) {
            btn.addEventListener("click", function () {
                copyText(btn.getAttribute("data-copy-url"), btn);
            });
        });
    }

    function renderEcosystemSection(context) {
        var freeUrl = gumUrl(DATA.meta.gumroadFreeUrl, "free-sampler", context);
        var storeUrl = gumUrl(DATA.meta.gumroadStoreUrl, "store", context);
        var playUrl = DATA.meta.playUrl + "&referrer=" + encodeURIComponent("utm_source=hub&utm_medium=" + context + "&utm_campaign=app_" + lang);
        var guideUrl = DATA.meta.kindleBridgeUrl + "?utm_source=hub&utm_medium=" + context + "&utm_campaign=guia_" + lang;
        var appFeatures = (T.ecoAppFeatures || EN.ecoAppFeatures).map(function (f) {
            return "<li>" + esc(f) + "</li>";
        }).join("");

        var cardFree =
            '<div class="eco-card ' + (!isES ? "featured" : "") + '">' +
                '<div class="schedule-kicker">Gumroad · WAV</div>' +
                '<h3>' + esc(t("ecoFreeTitle")) + '</h3>' +
                '<p>' + esc(t("ecoFreeDesc")) + '</p>' +
                '<div class="cta-row">' +
                    '<a class="cta-btn ' + (!isES ? "primary" : "secondary") + '" href="' + esc(freeUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("ecoFreeBtn")) + '</a>' +
                    '<a class="cta-btn ghost" href="' + esc(storeUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("ecoStoreBtn")) + '</a>' +
                '</div>' +
            '</div>';

        var cardApp =
            '<div class="eco-card ' + (isES ? "featured" : "") + '">' +
                '<div class="schedule-kicker">Google Play · Freemium $2.99/mo</div>' +
                '<h3>' + esc(t("ecoAppTitle")) + '</h3>' +
                '<p>' + esc(t("ecoAppDesc")) + '</p>' +
                '<ul class="eco-list">' + appFeatures + '</ul>' +
                '<div class="cta-row">' +
                    '<a class="cta-btn ' + (isES ? "primary" : "secondary") + '" href="' + esc(playUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("ecoAppBtn")) + '</a>' +
                    '<a class="cta-btn ghost" href="' + esc(guideUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("ecoGuideBtn")) + '</a>' +
                '</div>' +
            '</div>';

        var first = isES ? cardApp : cardFree;
        var second = isES ? cardFree : cardApp;

        return (
            '<section class="insights-section">' +
                '<div class="section-heading-row"><div><h2 class="section-title">' + esc(t("ecoTitle")) + '</h2></div></div>' +
                '<div class="eco-spotlight">' + first + second + '</div>' +
            '</section>'
        );
    }

    function renderStartPathPanel(context) {
        var freeUrl = gumUrl(DATA.meta.gumroadFreeUrl, "quick-free", context);
        var playUrl = DATA.meta.playUrl + "&referrer=" + encodeURIComponent("utm_source=hub&utm_medium=" + context + "&utm_campaign=quick-app_" + lang);
        var appleUrl = DATA.meta.artistUrl;
        return (
            '<div class="panel">' +
                '<div class="panel-head"><span class="panel-title">' + esc(t("pathTitle")) + '</span></div>' +
                '<div class="breakdown-rows">' +
                    '<div class="breakdown-row">' +
                        '<div><div class="breakdown-label">1 · ' + esc(t("pathStep1Title")) + '</div><div class="breakdown-detail">' + esc(t("pathStep1Desc")) + '</div></div>' +
                        '<a class="icon-btn" href="' + esc(appleUrl) + '" target="_blank" rel="noopener noreferrer">Apple Music &#8599;</a>' +
                    '</div>' +
                    '<div class="breakdown-row">' +
                        '<div><div class="breakdown-label">2 · ' + esc(t("pathStep2Title")) + '</div><div class="breakdown-detail">' + esc(t("pathStep2Desc")) + '</div></div>' +
                        '<a class="icon-btn" href="' + esc(freeUrl) + '" target="_blank" rel="noopener noreferrer">$0+ WAV &#8599;</a>' +
                    '</div>' +
                    '<div class="breakdown-row">' +
                        '<div><div class="breakdown-label">3 · ' + esc(t("pathStep3Title")) + '</div><div class="breakdown-detail">' + esc(t("pathStep3Desc")) + '</div></div>' +
                        '<a class="icon-btn" href="' + esc(playUrl) + '" target="_blank" rel="noopener noreferrer">Google Play &#8599;</a>' +
                    '</div>' +
                '</div>' +
                '<div class="cta-row" style="justify-content:flex-start;margin-top:1.15rem;">' +
                    '<a class="cta-btn primary" href="' + esc(isES ? playUrl : freeUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(isES ? t("ecoAppBtn") : t("ecoFreeBtn")) + '</a>' +
                    '<a class="cta-btn secondary" href="' + esc(appleUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("listenApple")) + '</a>' +
                '</div>' +
            '</div>'
        );
    }

    /* ============================================================
     * GUMROAD STOREFRONT VIEW (Filterable 8-Pack WAV Catalog)
     * ============================================================ */
    function initGumroadView() {
        var grid = document.getElementById("gr-grid");
        var toolbar = document.getElementById("gr-toolbar");
        if (!grid || !toolbar) return;

        var state = { cat: "all", search: "", sort: "featured" };
        var PRODUCTS = DATA.gumroadProducts || [];

        toolbar.innerHTML =
            '<div class="filter-row">' +
                '<div class="segmented" role="tablist">' +
                    '<button type="button" class="seg-btn active" data-gcat="all">' + esc(gt("all")) + ' (' + PRODUCTS.length + ')</button>' +
                    '<button type="button" class="seg-btn" data-gcat="free">' + esc(gt("free")) + '</button>' +
                    '<button type="button" class="seg-btn" data-gcat="bundle">' + esc(gt("bundle")) + '</button>' +
                    '<button type="button" class="seg-btn" data-gcat="notch">' + esc(gt("notch")) + '</button>' +
                    '<button type="button" class="seg-btn" data-gcat="ambient">' + esc(gt("ambient")) + '</button>' +
                '</div>' +
                '<div class="search-sort-group">' +
                    '<input type="search" id="gr-search" class="search-input" placeholder="' + esc(gt("searchPh")) + '" aria-label="' + esc(gt("searchPh")) + '">' +
                    '<select id="gr-sort" class="sort-select" aria-label="Sort">' +
                        '<option value="featured">' + esc(gt("sortFeatured")) + '</option>' +
                        '<option value="price-asc">' + esc(gt("sortPriceAsc")) + '</option>' +
                        '<option value="price-desc">' + esc(gt("sortPriceDesc")) + '</option>' +
                    '</select>' +
                '</div>' +
            '</div>';

        function reset() {
            state = { cat: "all", search: "", sort: "featured" };
            toolbar.querySelectorAll("[data-gcat]").forEach(function (b) {
                b.classList.toggle("active", b.getAttribute("data-gcat") === "all");
            });
            var s = document.getElementById("gr-search");
            if (s) s.value = "";
            var sort = document.getElementById("gr-sort");
            if (sort) sort.value = "featured";
            render();
        }

        function render() {
            var filtered = PRODUCTS.filter(function (p) {
                if (state.cat !== "all" && p.category !== state.cat) return false;
                if (state.search) {
                    var hay = (p.titleEn + " " + p.titleEs + " " + p.descEn + " " + p.descEs + " " + p.hzLabel + " " + p.slug + " " + p.price).toLowerCase();
                    if (hay.indexOf(state.search) === -1) return false;
                }
                return true;
            });

            if (state.sort === "price-asc") {
                filtered.sort(function (a, b) { return a.priceNum - b.priceNum || a.order - b.order; });
            } else if (state.sort === "price-desc") {
                filtered.sort(function (a, b) { return b.priceNum - a.priceNum || a.order - b.order; });
            } else {
                filtered.sort(function (a, b) { return a.order - b.order; });
            }

            var summary = document.getElementById("gr-summary");
            var hasActive = state.cat !== "all" || state.search !== "";
            if (summary) {
                summary.innerHTML =
                    '<span>' + esc(gt("showing")) + ' <strong class="mono">' + filtered.length + '</strong> ' + esc(gt("of")) + ' <span class="mono">' + PRODUCTS.length + '</span> ' + esc(gt("packs")) + '</span>' +
                    (hasActive ? '<button type="button" class="text-action-btn" id="gr-reset">' + esc(gt("clear")) + '</button>' : '');
                var rb = document.getElementById("gr-reset");
                if (rb) rb.addEventListener("click", reset);
            }

            if (filtered.length === 0) {
                grid.innerHTML = '<div class="empty-state"><p>' + esc(gt("noResults")) + '</p><button type="button" class="cta-btn secondary" id="gr-empty-reset">' + esc(gt("clear")) + '</button></div>';
                var er = document.getElementById("gr-empty-reset");
                if (er) er.addEventListener("click", reset);
                return;
            }

            grid.innerHTML = filtered.map(function (p) {
                var title = isES ? p.titleEs : p.titleEn;
                var desc = isES ? p.descEs : p.descEn;
                var href = gumUrl(p.url, p.slug, "gumroad");
                return (
                    '<article class="product-card">' +
                        '<div class="product-cover">' + renderPackCoverSvg(p) + '</div>' +
                        '<div class="product-body">' +
                            '<div class="product-meta">' + esc(p.format) + ' · ' + esc(p.tracks + " " + gt("tracks")) + ' · ' + esc(gumColorLabel(p.color)) + '</div>' +
                            '<h3 class="product-title">' + esc(title) + '</h3>' +
                            '<p class="product-desc">' + esc(desc) + '</p>' +
                            (p.slug === "all-access" ? '<div class="offer-save">' + esc(gt("saveNote")) + '</div>' : '') +
                            '<div class="product-foot">' +
                                '<span class="product-price">' + esc(p.price) + ' USD</span>' +
                                '<div class="media-action-secondary-group">' +
                                    '<button type="button" class="icon-btn" data-copy-url="' + esc(p.url) + '">' + esc(gt("copy")) + '</button>' +
                                    '<a class="media-action-primary" href="' + esc(href) + '" target="_blank" rel="noopener noreferrer">' + esc(gt("openPack")) + ' &#8599;</a>' +
                                '</div>' +
                            '</div>' +
                        '</div>' +
                    '</article>'
                );
            }).join("");

            bindCopyButtons(grid);
        }

        toolbar.querySelectorAll("[data-gcat]").forEach(function (btn) {
            btn.addEventListener("click", function () {
                state.cat = btn.getAttribute("data-gcat");
                toolbar.querySelectorAll("[data-gcat]").forEach(function (b) { b.classList.toggle("active", b === btn); });
                render();
            });
        });

        var searchEl = document.getElementById("gr-search");
        if (searchEl) {
            searchEl.addEventListener("input", function () {
                state.search = searchEl.value.trim().toLowerCase();
                render();
            });
        }

        var sortEl = document.getElementById("gr-sort");
        if (sortEl) {
            sortEl.addEventListener("change", function () {
                state.sort = sortEl.value;
                render();
            });
        }

        render();
    }

    /* ============================================================
     * APPLE MUSIC VIEW (Trust & Conversion First — Zero Raw Stats)
     * ============================================================ */
    function initAppleMusicView() {
        var state = { tab: "all", band: "all", color: "all", freq: null, search: "", sort: "featured" };
        var topSingles = DATA.appleMusicSingles
            .filter(function (s) { return s.popularRank != null && s.popularRank <= 6; })
            .sort(function (a, b) { return a.popularRank - b.popularRank; });

        function buildItems() {
            var list = [];
            DATA.appleMusicSingles.forEach(function (s) {
                list.push({
                    kind: "single", hz: s.hz, color: null, rank: s.popularRank || 99,
                    isPopular: s.popularRank != null && s.popularRank <= 6,
                    title: s.label, url: s.url, ytUrl: getYtUrlById(s.ytId)
                });
            });
            DATA.appleMusicColorTracks.forEach(function (c) {
                var cName = colorLabel(c.color);
                var khz = formatKhz(c.hz);
                list.push({
                    kind: "color", hz: c.hz, color: c.color, rank: 150, isPopular: false,
                    title: cName + " · " + khz, url: c.url, ytUrl: null
                });
            });
            return list;
        }

        var ALL_ITEMS = buildItems();
        var COLOR_KEYS = ["brown", "pink", "silver", "blue", "violet", "green", "white"];

        function renderShell() {
            var popularButtonsHtml = topSingles.map(function (s, idx) {
                return (
                    '<button type="button" class="freq-pick-btn" data-bar-hz="' + s.hz + '">' +
                        '<span class="freq-pick-main">' +
                            '<span class="freq-pick-hz">' + s.hz + ' Hz</span>' +
                            '<span class="freq-pick-tag">' + (idx === 0 ? esc(t("popularLead")) : esc(t("rank")) + ' #' + (idx + 1)) + '</span>' +
                        '</span>' +
                        '<span class="freq-pick-hint">' + esc(formatKhz(s.hz)) + ' · ' + esc(t("filterBtn")) + '</span>' +
                    '</button>'
                );
            }).join("");

            var colorChips = '<button type="button" class="filter-chip active" data-color="all">' + esc(t("colorAll")) + '</button>' +
                COLOR_KEYS.map(function (c) {
                    return '<button type="button" class="filter-chip" data-color="' + c + '">' + esc(colorLabel(c)) + '</button>';
                }).join("");

            root.innerHTML =
                '<section class="kpi-section">' +
                    '<div class="kpi-grid">' +
                        '<div class="kpi-cell"><span class="kpi-value">17</span><span class="kpi-label">' + esc(t("amTrust1Label")) + '</span><span class="kpi-sub">' + esc(t("amTrust1Sub")) + '</span></div>' +
                        '<div class="kpi-cell"><span class="kpi-value">28</span><span class="kpi-label">' + esc(t("amTrust2Label")) + '</span><span class="kpi-sub">' + esc(t("amTrust2Sub")) + '</span></div>' +
                        '<div class="kpi-cell"><span class="kpi-value">4–12 kHz</span><span class="kpi-label">' + esc(t("amTrust3Label")) + '</span><span class="kpi-sub">' + esc(t("amTrust3Sub")) + '</span></div>' +
                        '<div class="kpi-cell"><span class="kpi-value">' + esc(t("amTrust4Val")) + '</span><span class="kpi-label">' + esc(t("amTrust4Label")) + '</span><span class="kpi-sub">' + esc(t("amTrust4Sub")) + '</span></div>' +
                    '</div>' +
                '</section>' +

                '<section class="insights-section">' +
                    '<div class="section-heading-row">' +
                        '<div><h2 class="section-title">' + esc(t("amTopTitle")) + '</h2><p class="section-subtitle">' + esc(t("amTopSub")) + '</p></div>' +
                    '</div>' +
                    '<div class="insights-grid">' +
                        '<div class="panel">' +
                            '<div class="panel-head"><span class="panel-title">' + esc(t("amPickTitle")) + '</span><span class="kpi-note">Apple Music</span></div>' +
                            '<div class="freq-pick-grid" id="am-freq-picks">' + popularButtonsHtml + '</div>' +
                        '</div>' +
                        renderStartPathPanel("apple-music") +
                    '</div>' +
                '</section>' +

                '<section class="catalog-section">' +
                    '<div class="section-heading-row">' +
                        '<div><h2 class="section-title">' + esc(t("amCatalogTitle")) + '</h2><p class="section-subtitle">' + esc(t("amCatalogSub")) + '</p></div>' +
                    '</div>' +
                    '<div class="filter-toolbar">' +
                        '<div class="filter-row">' +
                            '<div class="segmented" role="tablist">' +
                                '<button type="button" class="seg-btn active" data-tab="all">' + esc(t("all")) + ' (45)</button>' +
                                '<button type="button" class="seg-btn" data-tab="top">' + esc(t("tabTop")) + ' (6)</button>' +
                                '<button type="button" class="seg-btn" data-tab="singles">' + esc(t("tabSingles")) + '</button>' +
                                '<button type="button" class="seg-btn" data-tab="colors">' + esc(t("tabColors")) + '</button>' +
                            '</div>' +
                            '<div class="search-sort-group">' +
                                '<input type="search" id="am-search" class="search-input" placeholder="' + esc(t("searchPhAm")) + '" aria-label="' + esc(t("searchPhAm")) + '">' +
                                '<select id="am-sort" class="sort-select" aria-label="Sort">' +
                                    '<option value="featured">' + esc(t("sortFeatured")) + '</option>' +
                                    '<option value="freq">' + esc(t("sortFreq")) + '</option>' +
                                '</select>' +
                            '</div>' +
                        '</div>' +
                        '<div class="filter-row">' +
                            '<div class="filter-chips" id="am-band-chips">' +
                                '<button type="button" class="filter-chip active" data-band="all">' + esc(t("bandAll")) + '</button>' +
                                '<button type="button" class="filter-chip" data-band="low">' + esc(t("bandLow")) + '</button>' +
                                '<button type="button" class="filter-chip" data-band="mid">' + esc(t("bandMid")) + '</button>' +
                                '<button type="button" class="filter-chip" data-band="high">' + esc(t("bandHigh")) + '</button>' +
                                '<button type="button" class="filter-chip" data-band="ultra">' + esc(t("bandUltra")) + '</button>' +
                            '</div>' +
                        '</div>' +
                        '<div class="filter-row" id="am-color-row">' +
                            '<div class="filter-chips" id="am-color-chips">' + colorChips + '</div>' +
                        '</div>' +
                    '</div>' +
                    '<div class="results-summary" id="am-summary"></div>' +
                    '<div class="catalog-grid" id="am-grid"></div>' +
                '</section>' +

                renderEcosystemSection("apple-music");

            bindAppleEvents();
            renderAppleList();
        }

        function bindAppleEvents() {
            root.querySelectorAll("[data-tab]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    state.tab = btn.getAttribute("data-tab");
                    if (state.tab !== "colors" && state.tab !== "all") state.color = "all";
                    root.querySelectorAll("[data-tab]").forEach(function (b) { b.classList.toggle("active", b === btn); });
                    var colorRow = document.getElementById("am-color-row");
                    if (colorRow) colorRow.style.display = (state.tab === "colors" || state.tab === "all") ? "flex" : "none";
                    renderAppleList();
                });
            });

            root.querySelectorAll("[data-band]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    state.band = btn.getAttribute("data-band");
                    state.freq = null;
                    root.querySelectorAll("[data-band]").forEach(function (b) { b.classList.toggle("active", b === btn); });
                    root.querySelectorAll("[data-bar-hz]").forEach(function (b) { b.classList.remove("active"); });
                    renderAppleList();
                });
            });

            root.querySelectorAll("[data-color]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    state.color = btn.getAttribute("data-color");
                    if (state.color !== "all" && state.tab !== "colors") {
                        state.tab = "colors";
                        root.querySelectorAll("[data-tab]").forEach(function (b) {
                            b.classList.toggle("active", b.getAttribute("data-tab") === "colors");
                        });
                    }
                    root.querySelectorAll("[data-color]").forEach(function (b) { b.classList.toggle("active", b === btn); });
                    renderAppleList();
                });
            });

            root.querySelectorAll("[data-bar-hz]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    var hz = parseInt(btn.getAttribute("data-bar-hz"), 10);
                    state.freq = (state.freq === hz) ? null : hz;
                    state.band = "all";
                    root.querySelectorAll("[data-bar-hz]").forEach(function (b) {
                        b.classList.toggle("active", state.freq === parseInt(b.getAttribute("data-bar-hz"), 10));
                    });
                    root.querySelectorAll("[data-band]").forEach(function (b) {
                        b.classList.toggle("active", b.getAttribute("data-band") === "all");
                    });
                    renderAppleList();
                    var grid = document.getElementById("am-grid");
                    if (grid && state.freq) grid.scrollIntoView({ behavior: "smooth", block: "nearest" });
                });
            });

            var searchInput = document.getElementById("am-search");
            if (searchInput) {
                searchInput.addEventListener("input", function () {
                    state.search = searchInput.value.trim().toLowerCase();
                    renderAppleList();
                });
            }

            var sortSel = document.getElementById("am-sort");
            if (sortSel) {
                sortSel.addEventListener("change", function () {
                    state.sort = sortSel.value;
                    renderAppleList();
                });
            }
        }

        function resetAppleFilters() {
            state = { tab: "all", band: "all", color: "all", freq: null, search: "", sort: "featured" };
            root.querySelectorAll("[data-tab]").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-tab") === "all"); });
            root.querySelectorAll("[data-band]").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-band") === "all"); });
            root.querySelectorAll("[data-color]").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-color") === "all"); });
            root.querySelectorAll("[data-bar-hz]").forEach(function (b) { b.classList.remove("active"); });
            var s = document.getElementById("am-search");
            if (s) s.value = "";
            var cr = document.getElementById("am-color-row");
            if (cr) cr.style.display = "flex";
            renderAppleList();
        }

        function renderAppleList() {
            var filtered = ALL_ITEMS.filter(function (item) {
                if (state.tab === "top" && !item.isPopular) return false;
                if (state.tab === "singles" && item.kind !== "single") return false;
                if (state.tab === "colors" && item.kind !== "color") return false;
                if (state.freq && item.hz !== state.freq) return false;
                if (!matchBand(item.hz, state.band)) return false;
                if (state.color !== "all" && item.color !== state.color) return false;
                if (state.search) {
                    var hay = (item.title + " " + item.hz + " " + (item.color || "") + " " + (item.color ? colorLabel(item.color) : "")).toLowerCase();
                    if (hay.indexOf(state.search) === -1) return false;
                }
                return true;
            });

            if (state.sort === "freq") {
                filtered.sort(function (a, b) { return a.hz - b.hz || a.kind.localeCompare(b.kind); });
            } else {
                filtered.sort(function (a, b) { return a.rank - b.rank || a.hz - b.hz; });
            }

            var hasActiveFilter = state.tab !== "all" || state.band !== "all" || state.color !== "all" || state.freq !== null || state.search !== "";
            var summary = document.getElementById("am-summary");
            if (summary) {
                summary.innerHTML =
                    '<span>' + esc(t("showing")) + ' <strong class="mono">' + filtered.length + '</strong> ' + esc(t("of")) + ' <span class="mono">' + ALL_ITEMS.length + '</span> ' + esc(t("items")) +
                    (state.freq ? ' · <span class="mono">' + state.freq + ' Hz</span>' : '') + '</span>' +
                    (hasActiveFilter ? '<button type="button" class="text-action-btn" id="am-reset-btn">' + esc(t("clearFilters")) + '</button>' : '');
                var resetBtn = document.getElementById("am-reset-btn");
                if (resetBtn) resetBtn.addEventListener("click", resetAppleFilters);
            }

            var grid = document.getElementById("am-grid");
            if (!grid) return;

            if (filtered.length === 0) {
                grid.innerHTML = '<div class="empty-state"><p>' + esc(t("noResults")) + '</p><button type="button" class="cta-btn secondary" id="am-empty-reset">' + esc(t("clearFilters")) + '</button></div>';
                var er = document.getElementById("am-empty-reset");
                if (er) er.addEventListener("click", resetAppleFilters);
                return;
            }

            grid.innerHTML = filtered.map(function (item) {
                var isColor = item.kind === "color";
                var hex = isColor ? (DATA.noiseColors[item.color] ? DATA.noiseColors[item.color].hex : "#6cc2f5") : "#6cc2f5";
                var kickerParts = [];
                if (isColor) {
                    kickerParts.push(esc(t("individualSong")));
                    kickerParts.push(esc(colorLabel(item.color)));
                } else if (item.isPopular) {
                    kickerParts.push(esc(item.rank === 1 ? t("popularLead") : t("rank") + " #" + item.rank));
                    kickerParts.push(esc(t("pureFreq")));
                } else {
                    kickerParts.push(esc(t("pureFreq")));
                    kickerParts.push("EP / Single");
                }
                var khz = formatKhz(item.hz);
                var ytLink = item.ytUrl
                    ? '<a class="icon-btn" href="' + esc(item.ytUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("matchYoutube")) + '</a>'
                    : '';

                return (
                    '<article class="track-card">' +
                        '<div class="track-top">' +
                            '<div>' +
                                '<div class="track-freq">' + item.hz + ' Hz</div>' +
                                '<div class="track-meta">' + kickerParts.join(' <span aria-hidden="true">·</span> ') + '</div>' +
                            '</div>' +
                            '<span class="track-swatch" style="background:' + esc(hex) + '" title="' + esc(isColor ? colorLabel(item.color) : khz) + '"></span>' +
                        '</div>' +
                        '<div class="track-title">' + esc(isColor ? colorLabel(item.color) + " · " + khz : item.title) + '</div>' +
                        '<div class="track-actions">' +
                            '<a class="media-action-primary" href="' + esc(item.url) + '" target="_blank" rel="noopener noreferrer">' + esc(isColor ? t("openTrack") : t("openSingle")) + ' &#8599;</a>' +
                            '<div class="media-action-secondary-group">' +
                                ytLink +
                                '<button type="button" class="icon-btn" data-copy-url="' + esc(item.url) + '">' + esc(t("copy")) + '</button>' +
                            '</div>' +
                        '</div>' +
                    '</article>'
                );
            }).join("");

            bindCopyButtons(grid);
        }

        renderShell();
    }

    /* ============================================================
     * YOUTUBE VIEW (Trust & Conversion First — Zero Raw Stats)
     * ============================================================ */
    function initYouTubeView() {
        var state = { format: "all", langFilter: "all", freq: null, search: "", sort: "featured" };
        var pickFreqs = DATA.priorityFrequencies || [];

        function renderShell() {
            var freqButtonsHtml = pickFreqs.map(function (f) {
                var activeCls = state.freq === f.hz ? " active" : "";
                return (
                    '<button type="button" class="freq-pick-btn' + activeCls + '" data-yt-hz="' + f.hz + '">' +
                        '<span class="freq-pick-main">' +
                            '<span class="freq-pick-hz">' + f.hz + ' Hz</span>' +
                            '<span class="freq-pick-tag">' + esc(formatKhz(f.hz)) + '</span>' +
                        '</span>' +
                        '<span class="freq-pick-hint">' + esc(t("filterBtn")) + '</span>' +
                    '</button>'
                );
            }).join("");

            root.innerHTML =
                '<section class="kpi-section">' +
                    '<div class="kpi-grid">' +
                        '<div class="kpi-cell"><span class="kpi-value">10 h</span><span class="kpi-label">' + esc(t("ytTrust1Label")) + '</span><span class="kpi-sub">' + esc(t("ytTrust1Sub")) + '</span></div>' +
                        '<div class="kpi-cell"><span class="kpi-value">1 h</span><span class="kpi-label">' + esc(t("ytTrust2Label")) + '</span><span class="kpi-sub">' + esc(t("ytTrust2Sub")) + '</span></div>' +
                        '<div class="kpi-cell"><span class="kpi-value">16–31 s</span><span class="kpi-label">' + esc(t("ytTrust3Label")) + '</span><span class="kpi-sub">' + esc(t("ytTrust3Sub")) + '</span></div>' +
                        '<div class="kpi-cell"><span class="kpi-value">EN / ES</span><span class="kpi-label">' + esc(t("ytTrust4Label")) + '</span><span class="kpi-sub">' + esc(t("ytTrust4Sub")) + '</span></div>' +
                    '</div>' +
                '</section>' +

                '<section class="insights-section">' +
                    '<div class="section-heading-row">' +
                        '<div><h2 class="section-title">' + esc(t("ytFreqTitle")) + '</h2><p class="section-subtitle">' + esc(t("ytFreqSub")) + '</p></div>' +
                    '</div>' +
                    '<div class="insights-grid">' +
                        '<div class="panel">' +
                            '<div class="panel-head"><span class="panel-title">' + esc(t("ytPickTitle")) + '</span><span class="kpi-note">YouTube · Apple Music</span></div>' +
                            '<div class="freq-pick-grid" id="yt-freq-picks">' + freqButtonsHtml + '</div>' +
                        '</div>' +
                        renderStartPathPanel("youtube") +
                    '</div>' +
                '</section>' +

                '<section class="catalog-section">' +
                    '<div class="section-heading-row">' +
                        '<div><h2 class="section-title">' + esc(t("ytCatTitle")) + '</h2><p class="section-subtitle">' + esc(t("ytCatSub")) + '</p></div>' +
                    '</div>' +
                    '<div class="filter-toolbar">' +
                        '<div class="filter-row">' +
                            '<div class="segmented" role="tablist">' +
                                '<button type="button" class="seg-btn active" data-format="all">' + esc(t("all")) + ' (' + DATA.youtubeVideos.length + ')</button>' +
                                '<button type="button" class="seg-btn" data-format="10h">' + esc(t("tab10h")) + ' (10)</button>' +
                                '<button type="button" class="seg-btn" data-format="1h">' + esc(t("tab1h")) + ' (4)</button>' +
                                '<button type="button" class="seg-btn" data-format="short">' + esc(t("tabShort")) + ' (16)</button>' +
                            '</div>' +
                            '<div class="search-sort-group">' +
                                '<input type="search" id="yt-search" class="search-input" placeholder="' + esc(t("searchPhYt")) + '" aria-label="' + esc(t("searchPhYt")) + '">' +
                                '<select id="yt-sort" class="sort-select" aria-label="Sort">' +
                                    '<option value="featured">' + esc(t("sortFeatured")) + '</option>' +
                                    '<option value="longest">' + esc(t("sortLongest")) + '</option>' +
                                    '<option value="newest">' + esc(t("sortNewest")) + '</option>' +
                                '</select>' +
                            '</div>' +
                        '</div>' +
                        '<div class="filter-row">' +
                            '<div class="filter-chips">' +
                                '<button type="button" class="filter-chip active" data-vlang="all">' + esc(t("langAll")) + '</button>' +
                                '<button type="button" class="filter-chip" data-vlang="en">' + esc(t("langEn")) + '</button>' +
                                '<button type="button" class="filter-chip" data-vlang="es">' + esc(t("langEs")) + '</button>' +
                            '</div>' +
                        '</div>' +
                    '</div>' +
                    '<div class="results-summary" id="yt-summary"></div>' +
                    '<div class="catalog-grid" id="yt-grid"></div>' +
                '</section>' +

                '<section class="insights-section">' +
                    '<div class="section-heading-row">' +
                        '<div><h2 class="section-title">' + esc(t("schedTitle")) + '</h2><p class="section-subtitle">' + esc(t("schedSub")) + '</p></div>' +
                    '</div>' +
                    '<div class="schedule-grid">' +
                        '<div class="schedule-card"><span class="schedule-kicker">' + esc(t("schedEnTitle")) + '</span><span class="schedule-time">' + esc(t("schedEnTime")) + '</span><p class="schedule-desc">' + esc(t("schedEnDesc")) + '</p></div>' +
                        '<div class="schedule-card"><span class="schedule-kicker">' + esc(t("schedEsTitle")) + '</span><span class="schedule-time">' + esc(t("schedEsTime")) + '</span><p class="schedule-desc">' + esc(t("schedEsDesc")) + '</p></div>' +
                    '</div>' +
                '</section>' +

                renderEcosystemSection("youtube");

            bindYouTubeEvents();
            renderVideoGrid();
        }

        function bindYouTubeEvents() {
            root.querySelectorAll("[data-yt-hz]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    var hz = parseInt(btn.getAttribute("data-yt-hz"), 10);
                    state.freq = (state.freq === hz) ? null : hz;
                    root.querySelectorAll("[data-yt-hz]").forEach(function (b) {
                        b.classList.toggle("active", state.freq === parseInt(b.getAttribute("data-yt-hz"), 10));
                    });
                    renderVideoGrid();
                    var g = document.getElementById("yt-grid");
                    if (g && state.freq) g.scrollIntoView({ behavior: "smooth", block: "nearest" });
                });
            });

            root.querySelectorAll("[data-format]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    state.format = btn.getAttribute("data-format");
                    root.querySelectorAll("[data-format]").forEach(function (b) { b.classList.toggle("active", b === btn); });
                    renderVideoGrid();
                });
            });

            root.querySelectorAll("[data-vlang]").forEach(function (btn) {
                btn.addEventListener("click", function () {
                    state.langFilter = btn.getAttribute("data-vlang");
                    root.querySelectorAll("[data-vlang]").forEach(function (b) { b.classList.toggle("active", b === btn); });
                    renderVideoGrid();
                });
            });

            var searchInput = document.getElementById("yt-search");
            if (searchInput) {
                searchInput.addEventListener("input", function () {
                    state.search = searchInput.value.trim().toLowerCase();
                    renderVideoGrid();
                });
            }

            var sortSel = document.getElementById("yt-sort");
            if (sortSel) {
                sortSel.addEventListener("change", function () {
                    state.sort = sortSel.value;
                    renderVideoGrid();
                });
            }
        }

        function resetYtFilters() {
            state = { format: "all", langFilter: "all", freq: null, search: "", sort: "featured" };
            root.querySelectorAll("[data-format]").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-format") === "all"); });
            root.querySelectorAll("[data-vlang]").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-vlang") === "all"); });
            root.querySelectorAll("[data-yt-hz]").forEach(function (b) { b.classList.remove("active"); });
            var s = document.getElementById("yt-search");
            if (s) s.value = "";
            var sl = document.getElementById("yt-sort");
            if (sl) sl.value = "featured";
            renderVideoGrid();
        }

        function renderVideoGrid() {
            var filtered = DATA.youtubeVideos.filter(function (v) {
                if (state.format !== "all" && v.format !== state.format) return false;
                if (state.langFilter !== "all" && v.lang !== state.langFilter) return false;
                if (state.freq && v.hz !== state.freq) return false;
                if (state.search) {
                    var hay = (v.titleEn + " " + v.titleEs + " " + (v.hz || "") + " " + v.dur + " " + v.id).toLowerCase();
                    if (hay.indexOf(state.search) === -1) return false;
                }
                return true;
            });

            if (state.sort === "longest") {
                filtered.sort(function (a, b) { return b.durSec - a.durSec || a.featuredOrder - b.featuredOrder; });
            } else if (state.sort === "newest") {
                filtered.sort(function (a, b) { return b.date.localeCompare(a.date); });
            } else {
                filtered.sort(function (a, b) { return a.featuredOrder - b.featuredOrder; });
            }

            var matchAppleLink = state.freq ? getSingleUrl(state.freq) : null;
            var hasActive = state.format !== "all" || state.langFilter !== "all" || state.freq !== null || state.search !== "";
            var summary = document.getElementById("yt-summary");
            if (summary) {
                summary.innerHTML =
                    '<span>' + esc(t("showing")) + ' <strong class="mono">' + filtered.length + '</strong> ' + esc(t("of")) + ' <span class="mono">' + DATA.youtubeVideos.length + '</span> ' + esc(t("items")) +
                    (state.freq ? ' · <span class="mono">' + state.freq + ' Hz</span>' : '') +
                    (matchAppleLink ? ' · <a class="text-action-btn" href="' + esc(matchAppleLink) + '" target="_blank" rel="noopener noreferrer">' + esc(t("matchApple")) + ' ' + state.freq + ' Hz &#8599;</a>' : '') +
                    '</span>' +
                    (hasActive ? '<button type="button" class="text-action-btn" id="yt-reset-btn">' + esc(t("clearFilters")) + '</button>' : '');
                var rb = document.getElementById("yt-reset-btn");
                if (rb) rb.addEventListener("click", resetYtFilters);
            }

            var grid = document.getElementById("yt-grid");
            if (!grid) return;

            if (filtered.length === 0) {
                grid.innerHTML = '<div class="empty-state"><p>' + esc(t("noResults")) + '</p><button type="button" class="cta-btn secondary" id="yt-empty-reset">' + esc(t("clearFilters")) + '</button></div>';
                var er = document.getElementById("yt-empty-reset");
                if (er) er.addEventListener("click", resetYtFilters);
                return;
            }

            grid.innerHTML = filtered.map(function (v) {
                var url = "https://youtu.be/" + v.id;
                var title = isES ? v.titleEs : v.titleEn;
                var appleUrl = getSingleUrl(v.hz);
                var badge = v.dur + " · " + v.lang.toUpperCase();
                var formatLabel = v.format === "10h" ? t("tab10h") : (v.format === "1h" ? t("tab1h") : t("tabShort"));
                return (
                    '<article class="media-card">' +
                        '<div class="media-thumb">' + renderSpectrumSvg(v.hz, v.color, badge) + '</div>' +
                        '<div class="media-body">' +
                            '<div class="media-kicker">' +
                                (v.hz ? '<span class="freq-text">' + v.hz + ' Hz</span><span class="sep">·</span>' : '') +
                                '<span>' + esc(v.dur) + '</span><span class="sep">·</span>' +
                                '<span>' + v.lang.toUpperCase() + '</span><span class="sep">·</span>' +
                                '<span>' + esc(formatLabel) + '</span>' +
                            '</div>' +
                            '<h3 class="media-title">' + esc(title) + '</h3>' +
                            '<div class="media-actions">' +
                                '<a class="media-action-primary" href="' + esc(url) + '" target="_blank" rel="noopener noreferrer">' + esc(t("watchYt")) + ' &#8599;</a>' +
                                '<div class="media-action-secondary-group">' +
                                    (appleUrl ? '<a class="icon-btn" href="' + esc(appleUrl) + '" target="_blank" rel="noopener noreferrer">' + esc(t("matchApple")) + '</a>' : '') +
                                    '<button type="button" class="icon-btn" data-copy-url="' + esc(url) + '">' + esc(t("copy")) + '</button>' +
                                '</div>' +
                            '</div>' +
                        '</div>' +
                    '</article>'
                );
            }).join("");

            bindCopyButtons(grid);
        }

        renderShell();
    }

    if (viewType === "gumroad") {
        initGumroadView();
    } else if (viewType === "apple-music") {
        initAppleMusicView();
    } else if (viewType === "youtube") {
        initYouTubeView();
    }
})();
