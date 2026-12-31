/* VolpSound Hub — Verified Public Catalog Data (v2026.12.31.1)
 * Pure static JS · Zero private analytics (no views, watch hours, CTR,
 * impressions, subscriber counts, streams, revenue, or country shares).
 * Rules enforced:
 *  - Clean Apple Music URLs WITHOUT /es/ or /ar/
 *  - ZERO links to the 4 full Color albums (6821670969, 6820564884, 6818432872, 6823350320)
 *  - Only the 17 pure-frequency singles/EPs and 28 individual Color+Hz songs
 *  - Only the 8 published Gumroad products (zero drafts)
 *  - Clean non-medical display labels for YouTube videos and Android App
 */
window.VOLPSOUND_DATA = {
    meta: {
        version: "2026.12.31.1",
        updatedDate: "2026-12-31",
        artistUrl: "https://music.apple.com/artist/volpsound/1885946987",
        spotifyUrl: "https://open.spotify.com/artist/13FTmj2I6k1Cp0mE8f2nvO",
        youtubeUrl: "https://youtube.com/@volpsound?sub_confirmation=1",
        playUrl: "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp",
        gumroadFreeUrl: "https://volpsound.gumroad.com/l/free-sampler",
        gumroadAllAccessUrl: "https://volpsound.gumroad.com/l/all-access",
        gumroadStoreUrl: "https://volpsound.gumroad.com/",
        kindleBridgeUrl: "https://volpcsinfo.github.io/volpsound-guia",
        officialSiteUrl: "https://volpcsinfo.github.io/VolpSoundM/",
        toolsUrl: "https://volpcsinfo.github.io/utilsvolpsound/",
        bundleIndividualTotal: 40.00,
        bundlePrice: 19.99,
        bundleSavings: 20.01,
        bundleSavingsPct: 50
    },

    /* 8 Published Gumroad Products (verified live catalog — zero drafts) */
    gumroadProducts: [
        {
            slug: "free-sampler",
            price: "$0+",
            priceNum: 0,
            tracks: 3,
            format: "WAV",
            lengthLabel: "Extended WAV",
            category: "free",
            color: "blue",
            hzLabel: "Notch + Color",
            featured: true,
            order: 1,
            url: "https://volpsound.gumroad.com/l/free-sampler",
            titleEn: "Free Acoustic Notch & Color Noise Starter Pack",
            titleEs: "Pack Inicial Gratis de Notch Acústico y Ruido de Color",
            descEn: "3 extended uncompressed WAV tracks to test offline with headphones or speakers before buying.",
            descEs: "3 pistas WAV extendidas sin compresión para probar sin conexión con auriculares o altavoces."
        },
        {
            slug: "all-access",
            price: "$19.99",
            priceNum: 19.99,
            tracks: 68,
            format: "WAV · 6 Packs",
            lengthLabel: "Complete Library",
            category: "bundle",
            color: "silver",
            hzLabel: "4–12 kHz + Ambient",
            featured: true,
            order: 2,
            url: "https://volpsound.gumroad.com/l/all-access",
            titleEn: "All-Access Bundle: Complete Notch & Ambient WAV Library",
            titleEs: "Bundle All-Access: Librería WAV Completa de Notch y Ambiente",
            descEn: "All 6 paid packs combined (68 uncompressed WAV files). Save $20.01 (50%) vs buying individually ($40.00).",
            descEs: "Los 6 packs de pago juntos (68 archivos WAV sin compresión). Ahorra $20.01 (50%) frente a comprar por separado ($40.00)."
        },
        {
            slug: "uoymaj",
            price: "$9",
            priceNum: 9,
            tracks: 5,
            format: "WAV",
            lengthLabel: "1h & 3h",
            category: "ambient",
            color: "brown",
            hzLabel: "Long-Form",
            featured: false,
            order: 3,
            url: "https://volpsound.gumroad.com/l/uoymaj",
            titleEn: "1h & 3h Ambient, Rain & Color Noise WAV Pack",
            titleEs: "Pack WAV 1h y 3h: Ambiente, Lluvia y Ruido de Color",
            descEn: "5 long-form uncompressed WAV sessions ready for overnight offline playback without streaming cuts.",
            descEs: "5 sesiones WAV de larga duración sin compresión listas para reproducción offline nocturna sin cortes."
        },
        {
            slug: "oxpgry",
            price: "$10",
            priceNum: 10,
            tracks: 17,
            format: "WAV",
            lengthLabel: "3m30s",
            category: "notch",
            color: "violet",
            hzLabel: "4.0–12.0 kHz",
            featured: false,
            order: 4,
            url: "https://volpsound.gumroad.com/l/oxpgry",
            titleEn: "4.0–12.0 kHz Extended Acoustic Notch Pack",
            titleEs: "Pack Notch Acústico Extendido 4.0–12.0 kHz",
            descEn: "17 extended WAV tracks (3m30s each) spanning 4.0 to 12.0 kHz in 0.5 kHz steps.",
            descEs: "17 pistas WAV extendidas (3m30s cada una) de 4.0 a 12.0 kHz en pasos de 0.5 kHz."
        },
        {
            slug: "bdhtq",
            price: "$7",
            priceNum: 7,
            tracks: 19,
            format: "WAV Loops",
            lengthLabel: "60s Seamless",
            category: "notch",
            color: "pink",
            hzLabel: "4–11 kHz",
            featured: false,
            order: 5,
            url: "https://volpsound.gumroad.com/l/bdhtq",
            titleEn: "4–11 kHz Acoustic Notch Loop Pack",
            titleEs: "Pack de Loops Notch Acústico 4–11 kHz",
            descEn: "19 seamless 60-second WAV loops engineered for continuous looping, editing and custom mixes.",
            descEs: "19 loops WAV continuos de 60 segundos listos para repetición infinita, edición y mezclas propias."
        },
        {
            slug: "mlkgtv",
            price: "$5",
            priceNum: 5,
            tracks: 9,
            format: "WAV Loops",
            lengthLabel: "3.5-Min Seamless",
            category: "ambient",
            color: "green",
            hzLabel: "Fan · Rain · Color",
            featured: false,
            order: 6,
            url: "https://volpsound.gumroad.com/l/mlkgtv",
            titleEn: "3.5-Min Seamless Ambient, Fan, Rain & Color Noise Pack",
            titleEs: "Pack WAV 3.5 Min: Ambiente, Ventilador, Lluvia y Ruido de Color",
            descEn: "9 seamless 3.5-minute WAV loops covering fan hum, gentle rain, room tone and color noises.",
            descEs: "9 loops WAV continuos de 3.5 minutos con ventilador, lluvia suave, ambiente y ruidos de color."
        },
        {
            slug: "wnuwyt",
            price: "$5",
            priceNum: 5,
            tracks: 12,
            format: "WAV Loops",
            lengthLabel: "60s Seamless",
            category: "ambient",
            color: "umber",
            hzLabel: "Color + Everyday",
            featured: false,
            order: 7,
            url: "https://volpsound.gumroad.com/l/wnuwyt",
            titleEn: "Color Noise & Everyday Ambient 60s Loop Pack",
            titleEs: "Pack Loops 60s: Ruido de Color y Ambiente Cotidiano",
            descEn: "12 compact 60-second seamless WAV loops for quick looping, focus workspaces and video backdrops.",
            descEs: "12 loops WAV continuos de 60 segundos para repetición rápida, estudio y fondos de video."
        },
        {
            slug: "flkeeh",
            price: "$4",
            priceNum: 4,
            tracks: 6,
            format: "WAV Loops",
            lengthLabel: "High-Freq",
            category: "notch",
            color: "blue",
            hzLabel: "11.5 & 12.0 kHz",
            featured: false,
            order: 8,
            url: "https://volpsound.gumroad.com/l/flkeeh",
            titleEn: "11.5 & 12.0 kHz High-Frequency Acoustic Notch Pack",
            titleEs: "Pack Notch Alta Frecuencia 11.5 y 12.0 kHz",
            descEn: "6 specialized high-frequency WAV loops in White, Green and Blue noise profiles.",
            descEs: "6 loops WAV especializados de alta frecuencia con perfiles de ruido Blanco, Verde y Azul."
        }
    ],

    /* 17 Pure-frequency Singles / EPs (Section 2.E.2 — clean URLs, no /es/ or /ar/)
     * popularRank orders by listener demand without exposing private counts.
     */
    appleMusicSingles: [
        { hz: 6000, label: "6000 Hz (6 kHz)", popularRank: 1, url: "https://music.apple.com/album/6000-hz-notch-filter-for-tinnitus-relief-single-ep/1886457956", ytId: "fNKg_tEBnUY", colorMix: true },
        { hz: 5500, label: "5500 Hz (5.5 kHz)", popularRank: 2, url: "https://music.apple.com/album/5500-hz-notch-filter-for-tinnitus-relief-single-ep/1890675300", ytId: "H8tX8RUlTas" },
        { hz: 7500, label: "7500 Hz (7.5 kHz)", popularRank: 3, url: "https://music.apple.com/album/7500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542212", ytId: "DTFEZjMFfsI", colorMix: true },
        { hz: 11000, label: "11000 Hz (11 kHz)", popularRank: 4, url: "https://music.apple.com/album/11000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664843", ytId: "SOAJwP0FIAo", colorMix: true },
        { hz: 10000, label: "10000 Hz (10 kHz)", popularRank: 5, url: "https://music.apple.com/album/10000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691324", ytId: "Nmdq10cD65k" },
        { hz: 8500, label: "8500 Hz (8.5 kHz)", popularRank: 6, url: "https://music.apple.com/album/8500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542651", ytId: "ZziF0ihoY_g" },
        { hz: 4000, label: "4000 Hz (4 kHz)", popularRank: null, url: "https://music.apple.com/album/tinnitus-4000hz-relief-single-ep/1886014029", ytId: "RPOyA6ziE_Y" },
        { hz: 4500, label: "4500 Hz (4.5 kHz)", popularRank: null, url: "https://music.apple.com/album/4500-hz-notch-filter-for-tinnitus-relief-single-ep/1891138871", ytId: "YlpP8wr8dg4" },
        { hz: 5000, label: "5000 Hz (5 kHz)", popularRank: null, url: "https://music.apple.com/album/5khz-notch-filter-for-tinnitus-relief-ep/6808578446", ytId: "sR960xFN7gM" },
        { hz: 6500, label: "6500 Hz (6.5 kHz)", popularRank: null, url: "https://music.apple.com/album/6500-hz-notch-filter-for-tinnitus-relief-single-ep/1890554903", ytId: "BSvp4hj1L98" },
        { hz: 7000, label: "7000 Hz (7 kHz)", popularRank: null, url: "https://music.apple.com/album/7000-hz-notch-filter-for-tinnitus-relief-single-ep/1887705955", ytId: "qSF2lZyeEPI" },
        { hz: 8000, label: "8000 Hz (8 kHz)", popularRank: null, url: "https://music.apple.com/album/8000-hz-notch-filter-for-tinnitus-relief-single-ep/6818900453", ytId: "lZ7olOaNHhc" },
        { hz: 9000, label: "9000 Hz (9 kHz)", popularRank: null, url: "https://music.apple.com/album/9000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664781", ytId: "1asSXZk6JPQ", colorMix: true },
        { hz: 9500, label: "9500 Hz (9.5 kHz)", popularRank: null, url: "https://music.apple.com/album/9500-hz-notch-filter-for-tinnitus-relief-single-ep/1890420447", ytId: "44C9qnQCSC8" },
        { hz: 10500, label: "10500 Hz (10.5 kHz)", popularRank: null, url: "https://music.apple.com/album/10500-hz-notch-filter-for-tinnitus-relief-single-ep/1890554942", ytId: "KEoY4pMAK-E" },
        { hz: 11500, label: "11500 Hz (11.5 kHz)", popularRank: null, url: "https://music.apple.com/album/11500-hz-notch-filter-for-tinnitus-relief-single-ep/1890690850", ytId: "86ZF5pJfj6g" },
        { hz: 12000, label: "12000 Hz (12 kHz)", popularRank: null, url: "https://music.apple.com/album/12000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691218", ytId: "bQTjYX_GamE" }
    ],

    /* 28 Individual Color + Hz songs (Section 2.E.3 — NEVER links full parent album) */
    appleMusicColorTracks: [
        /* 6 kHz */
        { hz: 6000, color: "pink",   url: "https://music.apple.com/song/pink-6khz-tinnitus-relief/6821670972" },
        { hz: 6000, color: "silver", url: "https://music.apple.com/song/silver-6khz-tinnitus-relief/6821670974" },
        { hz: 6000, color: "blue",   url: "https://music.apple.com/song/blue-6khz-tinnitus-relief/6821670976" },
        { hz: 6000, color: "green",  url: "https://music.apple.com/song/green-6khz-tinnitus-relief/6821670977" },
        { hz: 6000, color: "white",  url: "https://music.apple.com/song/white-6khz-tinnitus-relief/6821670978" },
        { hz: 6000, color: "violet", url: "https://music.apple.com/song/violet-6khz-tinnitus-relief/6821670979" },
        { hz: 6000, color: "brown",  url: "https://music.apple.com/song/brown-6khz-tinnitus-relief/6821670980" },
        /* 7.5 kHz */
        { hz: 7500, color: "pink",   url: "https://music.apple.com/song/pink-7-5-khz-tinnitus-relief/6820564886" },
        { hz: 7500, color: "blue",   url: "https://music.apple.com/song/blue-7-5-khz-tinnitus-relief/6820564888" },
        { hz: 7500, color: "white",  url: "https://music.apple.com/song/white-7-5-khz-tinnitus-relief/6820564889" },
        { hz: 7500, color: "green",  url: "https://music.apple.com/song/green-7-5-khz-tinnitus-relief/6820564890" },
        { hz: 7500, color: "brown",  url: "https://music.apple.com/song/brown-7-5-khz-tinnitus-relief/6820564891" },
        { hz: 7500, color: "silver", url: "https://music.apple.com/song/silver-7-5-khz-tinnitus-relief/6820564892" },
        { hz: 7500, color: "violet", url: "https://music.apple.com/song/violet-7-5-khz-tinnitus-relief/6820564893" },
        /* 9 kHz */
        { hz: 9000, color: "pink",   url: "https://music.apple.com/song/pink-9khz-tinnitus-filter/6818432873" },
        { hz: 9000, color: "blue",   url: "https://music.apple.com/song/blue-9khz-tinnitus-filter/6818432874" },
        { hz: 9000, color: "white",  url: "https://music.apple.com/song/white-9khz-tinnitus-filter/6818432875" },
        { hz: 9000, color: "green",  url: "https://music.apple.com/song/green-9khz-tinnitus-filter/6818432876" },
        { hz: 9000, color: "brown",  url: "https://music.apple.com/song/brown-9khz-tinnitus-filter/6818432877" },
        { hz: 9000, color: "silver", url: "https://music.apple.com/song/silver-9khz-tinnitus-filter/6818432878" },
        { hz: 9000, color: "violet", url: "https://music.apple.com/song/violet-9khz-tinnitus-filter/6818432879" },
        /* 11 kHz */
        { hz: 11000, color: "pink",   url: "https://music.apple.com/song/pink-11khz-tinnitus-relief/6823350322" },
        { hz: 11000, color: "blue",   url: "https://music.apple.com/song/blue-11khz-tinnitus-relief/6823350324" },
        { hz: 11000, color: "white",  url: "https://music.apple.com/song/white-11khz-tinnitus-relief/6823350325" },
        { hz: 11000, color: "brown",  url: "https://music.apple.com/song/brown-11khz-tinnitus-relief/6823350326" },
        { hz: 11000, color: "green",  url: "https://music.apple.com/song/green-11khz-tinnitus-relief/6823350328" },
        { hz: 11000, color: "silver", url: "https://music.apple.com/song/silver-11khz-tinnitus-relief/6823350329" },
        { hz: 11000, color: "violet", url: "https://music.apple.com/song/violet-11khz-tinnitus-relief/6823350330" }
    ],

    /* Signature noise spectrum palette harmonized with official VolpSound logo */
    noiseColors: {
        brown:  { hex: "#9b6d52", en: "Brown Noise",  es: "Ruido Marrón" },
        umber:  { hex: "#b0766f", en: "Ambient",      es: "Ambiente" },
        pink:   { hex: "#c985a1", en: "Pink Noise",   es: "Ruido Rosa" },
        silver: { hex: "#a9b4bf", en: "Silver Noise", es: "Ruido Plateado" },
        blue:   { hex: "#6cc2f5", en: "Blue Noise",   es: "Ruido Azul" },
        violet: { hex: "#8e66bd", en: "Violet Noise", es: "Ruido Violeta" },
        green:  { hex: "#5cb88a", en: "Green Noise",  es: "Ruido Verde" },
        white:  { hex: "#e6edf5", en: "White Noise",  es: "Ruido Blanco" }
    },

    /* Priority frequency list for quick picker (zero private stats exposed) */
    priorityFrequencies: [
        { hz: 6500 }, { hz: 8000 }, { hz: 6000 }, { hz: 4000 }, { hz: 8500 },
        { hz: 12000 }, { hz: 10500 }, { hz: 7500 }, { hz: 10000 }, { hz: 7000 }
    ],

    /* Curated verified YouTube videos (clean non-medical titles,
     * featuredOrder drives editorial priority without exposing private metrics).
     */
    youtubeVideos: [
        /* 10-Hour Black Screen Sessions */
        { id: "lZ7olOaNHhc", hz: 8000,  color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 1,  lang: "es", date: "2026-01-18", titleEn: "8000 Hz Notched White Noise · 10 Hours", titleEs: "Ruido Blanco Filtro Notch 8000 Hz · 10 Horas" },
        { id: "ZziF0ihoY_g", hz: 8500,  color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 2,  lang: "en", date: "2026-03-09", titleEn: "8500 Hz Notched Noise · 10 Hours Black Screen", titleEs: "Filtro Notch 8500 Hz · 10 Horas Pantalla Negra" },
        { id: "RPOyA6ziE_Y", hz: 4000,  color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 3,  lang: "es", date: "2026-02-03", titleEn: "4000 Hz Notched White Noise · 10 Hours Black Screen", titleEs: "Ruido Blanco Notch 4000 Hz · 10 Horas Pantalla Negra" },
        { id: "2FladBc7R0c", hz: 6500,  color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 4,  lang: "es", date: "2026-03-01", titleEn: "6500 Hz Notched White Noise · 10 Hours Black Screen", titleEs: "Ruido Blanco Notch 6500 Hz · 10 Horas Pantalla Negra" },
        { id: "fNKg_tEBnUY", hz: 6000,  color: "pink",  format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 5,  lang: "es", date: "2026-07-06", titleEn: "6000 Hz Notch + Pink Noise & Rain · 10 Hours", titleEs: "Filtro Notch 6000 Hz + Ruido Rosa y Lluvia · 10 Horas" },
        { id: "rcpUInB2x3Y", hz: null,  color: "brown", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 6,  lang: "es", date: "2026-02-14", titleEn: "Deep Brown Noise · 10 Hours Black Screen", titleEs: "Ruido Marrón Profundo · 10 Horas Pantalla Negra" },
        { id: "bQTjYX_GamE", hz: 12000, color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 7,  lang: "es", date: "2026-02-07", titleEn: "12000 Hz Notched White Noise · 10 Hours Black Screen", titleEs: "Ruido Blanco Notch 12000 Hz · 10 Horas Pantalla Negra" },
        { id: "uuEtt3uucTE", hz: 12000, color: "brown", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 8,  lang: "es", date: "2026-03-10", titleEn: "12000 Hz Notch + Brown Noise · 10 Hours Black Screen", titleEs: "Filtro Notch 12000 Hz + Ruido Marrón · 10 Horas" },
        { id: "jK03Vm2J4QY", hz: 4000,  color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 9,  lang: "es", date: "2026-01-18", titleEn: "4000 Hz Notched White Noise Session · 10 Hours", titleEs: "Ruido Blanco Notch 4000 Hz · Sesión 10 Horas" },
        { id: "KEoY4pMAK-E", hz: 10500, color: "white", format: "10h", dur: "10 h", durSec: 36000, featuredOrder: 10, lang: "es", date: "2026-03-15", titleEn: "10500 Hz Notched Noise · 10 Hours Black Screen", titleEs: "Filtro Notch 10500 Hz · 10 Horas Pantalla Negra" },

        /* New 1-Hour Sessions */
        { id: "1asSXZk6JPQ", hz: 9000,  color: "pink", format: "1h", dur: "1 h", durSec: 3600, featuredOrder: 11, lang: "en", date: "2026-12-11", titleEn: "9000 Hz Notch Pink Noise · 1 Hour Neon Aura", titleEs: "Ruido Rosa Notch 9000 Hz · 1 Hora Neon Aura" },
        { id: "SOAJwP0FIAo", hz: 11000, color: "pink", format: "1h", dur: "1 h", durSec: 3600, featuredOrder: 12, lang: "en", date: "2026-12-15", titleEn: "11000 Hz Notch Pink Noise · 1 Hour Sound Masking", titleEs: "Ruido Rosa Notch 11000 Hz · 1 Hora Enmascaramiento" },
        { id: "DTFEZjMFfsI", hz: 7500,  color: "pink", format: "1h", dur: "1 h", durSec: 3600, featuredOrder: 13, lang: "en", date: "2026-12-22", titleEn: "7500 Hz Notch Pink Noise · 1 Hour Deep Night Stars", titleEs: "Ruido Rosa Notch 7500 Hz · 1 Hora Noche Estrellada" },
        { id: "Ple__jhyKzU", hz: 8500,  color: "pink", format: "1h", dur: "1 h", durSec: 3600, featuredOrder: 14, lang: "en", date: "2026-12-18", titleEn: "8500 Hz Notch Pink Noise · 1 Hour Rain Visuals", titleEs: "Ruido Rosa Notch 8500 Hz · 1 Hora Lluvia Visual" },

        /* Quick Headphone Tests & Shorts */
        { id: "BSvp4hj1L98", hz: 6500, color: "white",  format: "short", dur: "16 s", durSec: 16, featuredOrder: 15, lang: "es", date: "2026-03-02", titleEn: "6500 Hz Notched White Noise · Short Test", titleEs: "Ruido Blanco con Filtro Notch 6500 Hz · Short" },
        { id: "H8tX8RUlTas", hz: 5500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 16, lang: "es", date: "2026-11-26", titleEn: "5500 Hz Notch Filter · 30s Headphone Test", titleEs: "Filtro Notch 5500 Hz · Prueba 30s con Auriculares" },
        { id: "9y2WX_kkeLU", hz: 7500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 17, lang: "es", date: "2026-11-19", titleEn: "7500 Hz Notch Filter · 30s Headphone Test", titleEs: "Filtro Notch 7500 Hz · Prueba 30s con Auriculares" },
        { id: "j7LPrtCqquM", hz: 4000, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 18, lang: "es", date: "2026-11-12", titleEn: "4000 Hz Notch Filter · 30s Headphone Check", titleEs: "Filtro Notch 4000 Hz · Prueba Auditiva 30s" },
        { id: "yC6vhgbjeUM", hz: 6000, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 19, lang: "en", date: "2026-11-17", titleEn: "6000 Hz Notch Filter · 30s Sound Test", titleEs: "Filtro Notch 6000 Hz · Prueba 30s" },
        { id: "sCQK6XzP1KA", hz: 6000, color: "pink",   format: "short", dur: "31 s", durSec: 31, featuredOrder: 20, lang: "en", date: "2026-10-13", titleEn: "6000 Hz Color Noise Comparison (Pink, Silver, Blue, Green)", titleEs: "Comparativa 6000 Hz (Rosa, Plateado, Azul y Verde)" },
        { id: "SPdknR6GSGA", hz: null, color: "violet", format: "short", dur: "16 s", durSec: 16, featuredOrder: 21, lang: "es", date: "2026-03-02", titleEn: "Violet & Blue Noise · High-Frequency Masking", titleEs: "Ruido Violeta y Azul · Alta Frecuencia" },
        { id: "-er2fZB1B9g", hz: 6000, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 22, lang: "es", date: "2026-11-17", titleEn: "6000 Hz Notch Filter · Sound Sample", titleEs: "Filtro Notch 6000 Hz · Muestra Sonora" },
        { id: "9oqoW98270Q", hz: 7500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 23, lang: "es", date: "2026-12-03", titleEn: "7500 Hz Notch Filter · 30s Short Test", titleEs: "Filtro Notch 7500 Hz · Short Prueba 30s" },
        { id: "WkVXmXQ8Yl4", hz: null, color: "blue",   format: "short", dur: "12 s", durSec: 12, featuredOrder: 24, lang: "en", date: "2026-12-14", titleEn: "How Notch Filtering Works (4 kHz – 12 kHz)", titleEs: "Cómo Funciona el Filtro Notch (4 kHz – 12 kHz)" },
        { id: "sky2Tr8UWf8", hz: 7500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 25, lang: "en", date: "2026-11-19", titleEn: "7500 Hz Notch Filter · Quick Preview", titleEs: "Filtro Notch 7500 Hz · Vista Rápida" },
        { id: "tdB5NW5gaSc", hz: 6000, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 26, lang: "en", date: "2026-11-27", titleEn: "6000 Hz Notch Filter · 30s Headphone Test", titleEs: "Filtro Notch 6000 Hz · Prueba 30s con Auriculares" },
        { id: "Efiec1JI2Os", hz: 8500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 27, lang: "es", date: "2026-12-08", titleEn: "8500 Hz Notch Filter · 30s Short Test", titleEs: "Filtro Notch 8500 Hz · Short Prueba 30s" },
        { id: "kxT0frAFOZc", hz: 7500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 28, lang: "en", date: "2026-12-03", titleEn: "7500 Hz Notch Filter · 30s Headphone Short", titleEs: "Filtro Notch 7500 Hz · Short 30s" },
        { id: "uoKyBWBy5UI", hz: 8500, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 29, lang: "en", date: "2026-12-08", titleEn: "8500 Hz Notch Filter · 30s Headphone Short", titleEs: "Filtro Notch 8500 Hz · Short 30s" },
        { id: "v_4JGK8HwaY", hz: 8000, color: "white",  format: "short", dur: "31 s", durSec: 31, featuredOrder: 30, lang: "en", date: "2026-12-10", titleEn: "8000 Hz Notch + White Noise · 30s Test", titleEs: "Filtro Notch 8000 Hz + Ruido Blanco · 30s" }
    ]
};
