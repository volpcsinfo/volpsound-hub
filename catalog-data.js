/* VolpSound Hub — Verified Catalog & Performance Data
 * Source: VolpSound Master Memory (Dec 29, 2026) + YouTube Studio CSV (Dec 23, 2026)
 * Rules enforced:
 *  - Clean Apple Music URLs WITHOUT /es/ or /ar/
 *  - ZERO links to the 4 full Color albums (6821670969, 6820564884, 6818432872, 6823350320)
 *  - Only the 17 pure-frequency singles/EPs and 28 individual Color+Hz songs
 *  - Clean non-medical display labels for YouTube videos and Android App
 */
window.VOLPSOUND_DATA = {
    meta: {
        updatedDate: "2026-12-29",
        youtubeExportDate: "2026-12-23",
        artistUrl: "https://music.apple.com/artist/volpsound/1885946987",
        spotifyUrl: "https://open.spotify.com/artist/13FTmj2I6k1Cp0mE8f2nvO",
        youtubeUrl: "https://youtube.com/@volpsound?sub_confirmation=1",
        playUrl: "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp",
        gumroadFreeUrl: "https://volpsound.gumroad.com/l/free-sampler",
        gumroadAllAccessUrl: "https://volpsound.gumroad.com/l/all-access",
        gumroadStoreUrl: "https://volpsound.gumroad.com/",
        kindleBridgeUrl: "https://volpcsinfo.github.io/volpsound-guia",
        officialSiteUrl: "https://volpcsinfo.github.io/VolpSoundM/",
        toolsUrl: "https://volpcsinfo.github.io/utilsvolpsound/"
    },

    /* Apple Music verified stats (Mar–Nov 2026 CSV + Apple Music for Artists Dec 29, 2026) */
    appleMusicStats: {
        streams4Weeks: "~1,500",
        streamsPrev28d: "~1,200",
        singlesCount: 17,
        colorTracksCount: 28,
        caUsShare: "94.3%",
        caShare: "57.1%",
        usShare: "37.2%",
        asOf: "2026-12-29"
    },

    /* 17 Pure-frequency Singles / EPs (Section 2.E.2 — clean URLs, no /es/ or /ar/) */
    appleMusicSingles: [
        { hz: 6000, label: "6000 Hz (6 kHz)", streams: 1647, rank: 1, url: "https://music.apple.com/album/6000-hz-notch-filter-for-tinnitus-relief-single-ep/1886457956", ytId: "fNKg_tEBnUY", colorMix: true },
        { hz: 5500, label: "5500 Hz (5.5 kHz)", streams: 1036, rank: 2, url: "https://music.apple.com/album/5500-hz-notch-filter-for-tinnitus-relief-single-ep/1890675300", ytId: "H8tX8RUlTas" },
        { hz: 7500, label: "7500 Hz (7.5 kHz)", streams: 465, rank: 3, url: "https://music.apple.com/album/7500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542212", ytId: "DTFEZjMFfsI", colorMix: true },
        { hz: 11000, label: "11000 Hz (11 kHz)", streams: 207, rank: 4, url: "https://music.apple.com/album/11000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664843", ytId: "SOAJwP0FIAo", colorMix: true },
        { hz: 10000, label: "10000 Hz (10 kHz)", streams: 147, rank: 5, url: "https://music.apple.com/album/10000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691324", ytId: "Nmdq10cD65k" },
        { hz: 8500, label: "8500 Hz (8.5 kHz)", streams: 142, rank: 6, url: "https://music.apple.com/album/8500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542651", ytId: "ZziF0ihoY_g" },
        { hz: 4000, label: "4000 Hz (4 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/tinnitus-4000hz-relief-single-ep/1886014029", ytId: "RPOyA6ziE_Y" },
        { hz: 4500, label: "4500 Hz (4.5 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/4500-hz-notch-filter-for-tinnitus-relief-single-ep/1891138871", ytId: "YlpP8wr8dg4" },
        { hz: 5000, label: "5000 Hz (5 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/5khz-notch-filter-for-tinnitus-relief-ep/6808578446", ytId: "sR960xFN7gM" },
        { hz: 6500, label: "6500 Hz (6.5 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/6500-hz-notch-filter-for-tinnitus-relief-single-ep/1890554903", ytId: "BSvp4hj1L98" },
        { hz: 7000, label: "7000 Hz (7 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/7000-hz-notch-filter-for-tinnitus-relief-single-ep/1887705955", ytId: "qSF2lZyeEPI" },
        { hz: 8000, label: "8000 Hz (8 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/8000-hz-notch-filter-for-tinnitus-relief-single-ep/6818900453", ytId: "lZ7olOaNHhc" },
        { hz: 9000, label: "9000 Hz (9 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/9000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664781", ytId: "1asSXZk6JPQ", colorMix: true },
        { hz: 9500, label: "9500 Hz (9.5 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/9500-hz-notch-filter-for-tinnitus-relief-single-ep/1890420447", ytId: "44C9qnQCSC8" },
        { hz: 10500, label: "10500 Hz (10.5 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/10500-hz-notch-filter-for-tinnitus-relief-single-ep/1890554942", ytId: "KEoY4pMAK-E" },
        { hz: 11500, label: "11500 Hz (11.5 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/11500-hz-notch-filter-for-tinnitus-relief-single-ep/1890690850", ytId: "86ZF5pJfj6g" },
        { hz: 12000, label: "12000 Hz (12 kHz)", streams: null, rank: null, url: "https://music.apple.com/album/12000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691218", ytId: "bQTjYX_GamE" }
    ],

    /* 28 Individual Color + Hz songs (Section 2.E.3 — NEVER links full parent album) */
    appleMusicColorTracks: [
        /* 6 kHz */
        { hz: 6000, color: "pink", url: "https://music.apple.com/song/pink-6khz-tinnitus-relief/6821670972" },
        { hz: 6000, color: "silver", url: "https://music.apple.com/song/silver-6khz-tinnitus-relief/6821670974" },
        { hz: 6000, color: "blue", url: "https://music.apple.com/song/blue-6khz-tinnitus-relief/6821670976" },
        { hz: 6000, color: "green", url: "https://music.apple.com/song/green-6khz-tinnitus-relief/6821670977" },
        { hz: 6000, color: "white", url: "https://music.apple.com/song/white-6khz-tinnitus-relief/6821670978" },
        { hz: 6000, color: "violet", url: "https://music.apple.com/song/violet-6khz-tinnitus-relief/6821670979" },
        { hz: 6000, color: "brown", url: "https://music.apple.com/song/brown-6khz-tinnitus-relief/6821670980" },
        /* 7.5 kHz */
        { hz: 7500, color: "pink", url: "https://music.apple.com/song/pink-7-5-khz-tinnitus-relief/6820564886" },
        { hz: 7500, color: "blue", url: "https://music.apple.com/song/blue-7-5-khz-tinnitus-relief/6820564888" },
        { hz: 7500, color: "white", url: "https://music.apple.com/song/white-7-5-khz-tinnitus-relief/6820564889" },
        { hz: 7500, color: "green", url: "https://music.apple.com/song/green-7-5-khz-tinnitus-relief/6820564890" },
        { hz: 7500, color: "brown", url: "https://music.apple.com/song/brown-7-5-khz-tinnitus-relief/6820564891" },
        { hz: 7500, color: "silver", url: "https://music.apple.com/song/silver-7-5-khz-tinnitus-relief/6820564892" },
        { hz: 7500, color: "violet", url: "https://music.apple.com/song/violet-7-5-khz-tinnitus-relief/6820564893" },
        /* 9 kHz */
        { hz: 9000, color: "pink", url: "https://music.apple.com/song/pink-9khz-tinnitus-filter/6818432873" },
        { hz: 9000, color: "blue", url: "https://music.apple.com/song/blue-9khz-tinnitus-filter/6818432874" },
        { hz: 9000, color: "white", url: "https://music.apple.com/song/white-9khz-tinnitus-filter/6818432875" },
        { hz: 9000, color: "green", url: "https://music.apple.com/song/green-9khz-tinnitus-filter/6818432876" },
        { hz: 9000, color: "brown", url: "https://music.apple.com/song/brown-9khz-tinnitus-filter/6818432877" },
        { hz: 9000, color: "silver", url: "https://music.apple.com/song/silver-9khz-tinnitus-filter/6818432878" },
        { hz: 9000, color: "violet", url: "https://music.apple.com/song/violet-9khz-tinnitus-filter/6818432879" },
        /* 11 kHz */
        { hz: 11000, color: "pink", url: "https://music.apple.com/song/pink-11khz-tinnitus-relief/6823350322" },
        { hz: 11000, color: "blue", url: "https://music.apple.com/song/blue-11khz-tinnitus-relief/6823350324" },
        { hz: 11000, color: "white", url: "https://music.apple.com/song/white-11khz-tinnitus-relief/6823350325" },
        { hz: 11000, color: "brown", url: "https://music.apple.com/song/brown-11khz-tinnitus-relief/6823350326" },
        { hz: 11000, color: "green", url: "https://music.apple.com/song/green-11khz-tinnitus-relief/6823350328" },
        { hz: 11000, color: "silver", url: "https://music.apple.com/song/silver-11khz-tinnitus-relief/6823350329" },
        { hz: 11000, color: "violet", url: "https://music.apple.com/song/violet-11khz-tinnitus-relief/6823350330" }
    ],

    noiseColors: {
        pink:   { hex: "#f472b6", en: "Pink Noise",   es: "Ruido Rosa" },
        silver: { hex: "#cbd5e1", en: "Silver Noise", es: "Ruido Plateado" },
        blue:   { hex: "#38bdf8", en: "Blue Noise",   es: "Ruido Azul" },
        green:  { hex: "#4ade80", en: "Green Noise",  es: "Ruido Verde" },
        white:  { hex: "#f1f5f9", en: "White Noise",  es: "Ruido Blanco" },
        violet: { hex: "#a78bfa", en: "Violet Noise", es: "Ruido Violeta" },
        brown:  { hex: "#c08457", en: "Brown Noise",  es: "Ruido Marrón" }
    },

    /* YouTube Studio CSV stats (exported 2026-12-23)
     * Period A: Sep 24 – Dec 22, 2026 (90 days)
     * Period B: Nov 25 – Dec 22, 2026 (28 days, INSIDE Period A — do NOT sum)
     */
    youtubeStats: {
        period90: {
            views: 23187,
            viewsFmt: "23,187",
            hours: 796.8,
            hoursFmt: "796.8 h",
            ctr: "3.03%",
            impressions: "147,562",
            subs: "+40",
            videos: 376,
            range: "Sep 24 – Dec 22, 2026"
        },
        period28: {
            views: 10030,
            viewsFmt: "10,030",
            hours: 406.2,
            hoursFmt: "406.2 h",
            ctr: "4.75%",
            impressions: "42,973",
            subs: "+14 (Dec 1–22)",
            videos: 376,
            range: "Nov 25 – Dec 22, 2026"
        },
        durationBreakdown: [
            { id: "long8", videos: 58, views: 1756, hours: 583.3, hoursPct: 73.2, ctr: "9.46%" },
            { id: "short3", videos: 123, views: 19263, hours: 174.3, hoursPct: 21.9, ctr: "3.10%" },
            { id: "mid", videos: 195, views: 2156, hours: 39.2, hoursPct: 4.9, ctr: "1.99%" }
        ]
    },

    /* Section 11.3 — YouTube performance by frequency (Period A, 90d) */
    youtubeFrequencies: [
        { hz: 6500, videos: 4, views: 8151, hours: 191.9, subs: 10 },
        { hz: 8000, videos: 21, views: 1180, hours: 128.3, subs: 0 },
        { hz: 6000, videos: 34, views: 2487, hours: 89.7, subs: 7 },
        { hz: 4000, videos: 8, views: 807, hours: 83.6, subs: 3 },
        { hz: 8500, videos: 18, views: 591, hours: 77.7, subs: 1 },
        { hz: 12000, videos: 36, views: 1534, hours: 60.6, subs: 0 },
        { hz: 10500, videos: 3, views: 58, hours: 18.3, subs: 0 },
        { hz: 7500, videos: 19, views: 1633, hours: 8.9, subs: 2 },
        { hz: 10000, videos: 12, views: 693, hours: 7.3, subs: 0 },
        { hz: 7000, videos: 10, views: 356, hours: 7.1, subs: 0 },
        { hz: 9000, videos: 44, views: 988, hours: 6.7, subs: 0 },
        { hz: 9500, videos: 3, views: 97, hours: 6.4, subs: 1 },
        { hz: 5000, videos: 4, views: 55, hours: 6.3, subs: 0 },
        { hz: 5500, videos: 13, views: 1200, hours: 6.2, subs: 0 },
        { hz: 11000, videos: 25, views: 660, hours: 4.5, subs: 1 },
        { hz: 4500, videos: 4, views: 73, hours: 3.1, subs: 0 },
        { hz: 11500, videos: 5, views: 79, hours: 1.8, subs: 0 }
    ],

    /* Curated verified YouTube videos (Section 11.4, 11.5, 11.7, 11.8, 11.11)
     * Display titles cleaned of medical claims ("Alivio", "Relief", "Terapia", "Quirúrgico").
     */
    youtubeVideos: [
        /* 10-Hour Black Screen Sessions (top watch hours & CTR) */
        { id: "lZ7olOaNHhc", hz: 8000, color: "white", format: "10h", dur: "10 h", lang: "es", date: "2026-01-18", views: 64, hours: 89.8, ctr: "11.86%", subs: 0, titleEn: "8000 Hz Notched White Noise · 10 Hours", titleEs: "Ruido Blanco Filtro Notch 8000 Hz · 10 Horas" },
        { id: "ZziF0ihoY_g", hz: 8500, color: "white", format: "10h", dur: "10 h", lang: "en", date: "2026-03-09", views: 137, hours: 75.8, ctr: "14.05%", subs: 1, titleEn: "8500 Hz Notched Noise · 10 Hours Black Screen", titleEs: "Filtro Notch 8500 Hz · 10 Horas Pantalla Negra" },
        { id: "RPOyA6ziE_Y", hz: 4000, color: "white", format: "10h", dur: "10 h", lang: "es", date: "2026-02-03", views: 71, hours: 64.7, ctr: "19.39%", subs: 0, titleEn: "4000 Hz Notched White Noise · 10 Hours Black Screen", titleEs: "Ruido Blanco Notch 4000 Hz · 10 Horas Pantalla Negra" },
        { id: "2FladBc7R0c", hz: 6500, color: "white", format: "10h", dur: "10 h", lang: "es", date: "2026-03-01", views: 73, hours: 59.5, ctr: "14.86%", subs: 0, titleEn: "6500 Hz Notched White Noise · 10 Hours Black Screen", titleEs: "Ruido Blanco Notch 6500 Hz · 10 Horas Pantalla Negra" },
        { id: "fNKg_tEBnUY", hz: 6000, color: "pink",  format: "10h", dur: "10 h", lang: "es", date: "2026-07-06", views: 111, hours: 53.2, ctr: "8.43%", subs: 0, titleEn: "6000 Hz Notch + Pink Noise & Rain · 10 Hours", titleEs: "Filtro Notch 6000 Hz + Ruido Rosa y Lluvia · 10 Horas" },
        { id: "rcpUInB2x3Y", hz: null, color: "brown", format: "10h", dur: "10 h", lang: "es", date: "2026-02-14", views: 22, hours: 20.3, ctr: "1.35%", subs: 0, titleEn: "Deep Brown Noise · 10 Hours Black Screen", titleEs: "Ruido Marrón Profundo · 10 Horas Pantalla Negra" },
        { id: "bQTjYX_GamE", hz: 12000, color: "white", format: "10h", dur: "10 h", lang: "es", date: "2026-02-07", views: 108, hours: 20.0, ctr: "19.65%", subs: 0, titleEn: "12000 Hz Notched White Noise · 10 Hours Black Screen", titleEs: "Ruido Blanco Notch 12000 Hz · 10 Horas Pantalla Negra" },
        { id: "uuEtt3uucTE", hz: 12000, color: "brown", format: "10h", dur: "10 h", lang: "es", date: "2026-03-10", views: 90, hours: 19.8, ctr: "13.86%", subs: 0, titleEn: "12000 Hz Notch + Brown Noise · 10 Hours Black Screen", titleEs: "Filtro Notch 12000 Hz + Ruido Marrón · 10 Horas" },
        { id: "jK03Vm2J4QY", hz: 4000, color: "white", format: "10h", dur: "10 h", lang: "es", date: "2026-01-18", views: 89, hours: 16.4, ctr: "14.78%", subs: 0, titleEn: "4000 Hz Notched White Noise Session · 10 Hours", titleEs: "Ruido Blanco Notch 4000 Hz · Sesión 10 Horas" },
        { id: "KEoY4pMAK-E", hz: 10500, color: "white", format: "10h", dur: "10 h", lang: "es", date: "2026-03-15", views: 21, hours: 16.4, ctr: "4.08%", subs: 0, titleEn: "10500 Hz Notched Noise · 10 Hours Black Screen", titleEs: "Filtro Notch 10500 Hz · 10 Horas Pantalla Negra" },

        /* New 1-Hour Sessions (December 2026) */
        { id: "1asSXZk6JPQ", hz: 9000, color: "pink", format: "1h", dur: "1 h", lang: "en", date: "2026-12-11", views: 39, hours: 2.9, ctr: "4.44%", subs: 0, titleEn: "9000 Hz Notch Pink Noise · 1 Hour Neon Aura", titleEs: "Ruido Rosa Notch 9000 Hz · 1 Hora Neon Aura" },
        { id: "SOAJwP0FIAo", hz: 11000, color: "pink", format: "1h", dur: "1 h", lang: "en", date: "2026-12-15", views: 20, hours: 1.4, ctr: "4.24%", subs: 0, titleEn: "11000 Hz Notch Pink Noise · 1 Hour Sound Masking", titleEs: "Ruido Rosa Notch 11000 Hz · 1 Hora Enmascaramiento" },
        { id: "DTFEZjMFfsI", hz: 7500, color: "pink", format: "1h", dur: "1 h", lang: "en", date: "2026-12-22", views: 21, hours: 0.4, ctr: "1.82%", subs: 1, titleEn: "7500 Hz Notch Pink Noise · 1 Hour Deep Night Stars", titleEs: "Ruido Rosa Notch 7500 Hz · 1 Hora Noche Estrellada" },
        { id: "Ple__jhyKzU", hz: 8500, color: "pink", format: "1h", dur: "1 h", lang: "en", date: "2026-12-18", views: 22, hours: 0.1, ctr: "1.77%", subs: 0, titleEn: "8500 Hz Notch Pink Noise · 1 Hour Rain Visuals", titleEs: "Ruido Rosa Notch 8500 Hz · 1 Hora Lluvia Visual" },

        /* Top Shorts & 30s Headphone Tests */
        { id: "BSvp4hj1L98", hz: 6500, color: "white", format: "short", dur: "16 s", lang: "es", date: "2026-03-02", views: 8043, hours: 131.3, ctr: "6.88%", subs: 10, titleEn: "6500 Hz Notched White Noise · Short Test", titleEs: "Ruido Blanco con Filtro Notch 6500 Hz · Short" },
        { id: "H8tX8RUlTas", hz: 5500, color: "white", format: "short", dur: "31 s", lang: "es", date: "2026-11-26", views: 757, hours: 1.1, ctr: "4.66%", subs: 0, titleEn: "5500 Hz Notch Filter · 30s Headphone Test", titleEs: "Filtro Notch 5500 Hz · Prueba 30s con Auriculares" },
        { id: "9y2WX_kkeLU", hz: 7500, color: "white", format: "short", dur: "31 s", lang: "es", date: "2026-11-19", views: 552, hours: 0.7, ctr: "4.62%", subs: 0, titleEn: "7500 Hz Notch Filter · 30s Headphone Test", titleEs: "Filtro Notch 7500 Hz · Prueba 30s con Auriculares" },
        { id: "j7LPrtCqquM", hz: 4000, color: "white", format: "short", dur: "31 s", lang: "es", date: "2026-11-12", views: 231, hours: 0.5, ctr: "1.49%", subs: 2, titleEn: "4000 Hz Notch Filter · 30s Headphone Check", titleEs: "Filtro Notch 4000 Hz · Prueba Auditiva 30s" },
        { id: "yC6vhgbjeUM", hz: 6000, color: "white", format: "short", dur: "31 s", lang: "en", date: "2026-11-17", views: 224, hours: 0.3, ctr: "1.36%", subs: 0, titleEn: "6000 Hz Notch Filter · 30s Sound Test", titleEs: "Filtro Notch 6000 Hz · Prueba 30s" },
        { id: "sCQK6XzP1KA", hz: 6000, color: "pink",  format: "short", dur: "31 s", lang: "en", date: "2026-10-13", views: 217, hours: 0.7, ctr: "1.67%", subs: 0, titleEn: "6000 Hz Color Noise Comparison (Pink, Silver, Blue, Green)", titleEs: "Comparativa 6000 Hz (Rosa, Plateado, Azul y Verde)" },
        { id: "SPdknR6GSGA", hz: null, color: "violet", format: "short", dur: "16 s", lang: "es", date: "2026-03-02", views: 208, hours: 2.9, ctr: "3.28%", subs: 0, titleEn: "Violet & Blue Noise · High-Frequency Masking", titleEs: "Ruido Violeta y Azul · Alta Frecuencia" },
        { id: "-er2fZB1B9g", hz: 6000, color: "white", format: "short", dur: "31 s", lang: "es", date: "2026-11-17", views: 182, hours: 0.3, ctr: "1.00%", subs: 2, titleEn: "6000 Hz Notch Filter · Sound Sample", titleEs: "Filtro Notch 6000 Hz · Muestra Sonora" },
        { id: "9oqoW98270Q", hz: 7500, color: "white", format: "short", dur: "31 s", lang: "es", date: "2026-12-03", views: 180, hours: 0.3, ctr: "5.31%", subs: 0, titleEn: "7500 Hz Notch Filter · 30s Short Test", titleEs: "Filtro Notch 7500 Hz · Short Prueba 30s" },
        { id: "WkVXmXQ8Yl4", hz: null, color: "blue",  format: "short", dur: "12 s", lang: "en", date: "2026-12-14", views: 179, hours: 0.3, ctr: "3.79%", subs: 0, titleEn: "How Notch Filtering Works (4 kHz – 12 kHz)", titleEs: "Cómo Funciona el Filtro Notch (4 kHz – 12 kHz)" },
        { id: "sky2Tr8UWf8", hz: 7500, color: "white", format: "short", dur: "31 s", lang: "en", date: "2026-11-19", views: 176, hours: 0.5, ctr: "3.08%", subs: 0, titleEn: "7500 Hz Notch Filter · Quick Preview", titleEs: "Filtro Notch 7500 Hz · Vista Rápida" },
        { id: "tdB5NW5gaSc", hz: 6000, color: "white", format: "short", dur: "31 s", lang: "en", date: "2026-11-27", views: 169, hours: 0.3, ctr: "2.33%", subs: 0, titleEn: "6000 Hz Notch Filter · 30s Headphone Test", titleEs: "Filtro Notch 6000 Hz · Prueba 30s con Auriculares" },
        { id: "Efiec1JI2Os", hz: 8500, color: "white", format: "short", dur: "31 s", lang: "es", date: "2026-12-08", views: 149, hours: 0.4, ctr: "6.18%", subs: 0, titleEn: "8500 Hz Notch Filter · 30s Short Test", titleEs: "Filtro Notch 8500 Hz · Short Prueba 30s" },
        { id: "kxT0frAFOZc", hz: 7500, color: "white", format: "short", dur: "31 s", lang: "en", date: "2026-12-03", views: 149, hours: 0.6, ctr: "3.88%", subs: 1, titleEn: "7500 Hz Notch Filter · 30s Headphone Short", titleEs: "Filtro Notch 7500 Hz · Short 30s" },
        { id: "uoKyBWBy5UI", hz: 8500, color: "white", format: "short", dur: "31 s", lang: "en", date: "2026-12-08", views: 146, hours: 0.5, ctr: "1.12%", subs: 0, titleEn: "8500 Hz Notch Filter · 30s Headphone Short", titleEs: "Filtro Notch 8500 Hz · Short 30s" },
        { id: "v_4JGK8HwaY", hz: 8000, color: "white", format: "short", dur: "31 s", lang: "en", date: "2026-12-10", views: 69, hours: 1.0, ctr: "2.02%", subs: 0, titleEn: "8000 Hz Notch + White Noise · 30s Test", titleEs: "Filtro Notch 8000 Hz + Ruido Blanco · 30s" }
    ]
};
