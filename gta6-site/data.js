/* ===== EDIT THIS PART TO UPDATE FACTS ===== */
window.SITE = {
  checked: "2026-11-22",
  consoleRelease: "2026-11-19",
  editions: { std: 79.99, ult: 99.99 },          // USD, as reported by stores/press
  trailers: ["QdBZY2fkU-0", "VQRLujxTm3c", "tJbzMqJGH4k", "rz1B4B2yBZY", "_yl5ELcmugI"],
  trailerNames: ["Trailer 1", "Trailer 2", "An Extended Look", "Launch Trailer", "Out Now"],     // official Rockstar YouTube video IDs
  news: [                                         // newest first. i = index into T[lang].newsItems (translated); otherwise en/hi text
    { date: "2027-01-01", link: "/gta-6-ces-2027-take-two-keynote-january-7", en: "Strauss Zelnick, the head of Take-Two, speaks at the CES tech show on 7 January. Many players hope for news about GTA 6 Online or a PC version. Neither has been announced.", hi: "Take-Two ke boss Strauss Zelnick 7 January ko CES tech show mein baat karenge. Bohat se players GTA 6 Online ya PC version ki khabar ki umeed kar rahe hain. Abhi dono ka koi elaan nahi hua." },
    { date: "2026-12-29", link: "/gta-6-sales-record", en: "The analytics firm Alinea estimates that GTA 6 has sold about 65 million copies. Take-Two has not confirmed this number.", hi: "Analytics firm Alinea ke andaze se GTA 6 ki taqreeban 65 million copies bik chuki hain. Take-Two ne yeh number confirm nahi kiya." },
    { date: "2026-12-24", link: "/gta-6-vodka-pc-port-discontinued", en: "VODKA, a fan project that ran the Xbox version of GTA 6 on Windows PCs, has ended. Its developer gave no reason.", hi: "VODKA naam ka fan project, jo GTA 6 ka Xbox version PC par chalata tha, band ho gaya. Developer ne wajah nahi batayi." },
    { date: "2026-12-17", link: "/gta-6-sales-record", en: "The market research firm Circana calls GTA 6 the biggest game launch in US history, counted in dollars.", hi: "Market research firm Circana ke mutabiq GTA 6 America ki tareekh ka sab se bara game launch hai, dollars ke hisaab se." },
    { date: "2026-12-10", link: "/gta-6-game-awards-2026", en: "GTA 6 is Game of the Year at The Game Awards. It won 8 of its 9 nominations.", hi: "GTA 6 The Game Awards mein Game of the Year ban gaya. 9 nominations mein se 8 jeete." },
    { date: "2026-12-08", link: "/gta-6-update-1-003-001-patch-notes", en: "Update 1.003.001 is out. It repairs three missions that could stop your story.", hi: "Update 1.003.001 aa gaya. Yeh teen missions theek karta hai jin par story atak sakti thi." },
    { date: "2026-11-30", link: "/gta-6-update-1-003-000-patch-notes", en: "Update 1.003.000 brings 117 fixes, for example for blocked missions and a frozen clock.", hi: "Update 1.003.000 mein 117 fixes hain, jaise atke hue missions aur ruki hui ghari." },
    { date: "2026-11-26", link: "/gta-6-pc-port-shut-down", en: "Take-Two had 'Leonida', an unofficial GTA 6 PC port, taken down: GitHub removed 3,007 repositories on 24 November. There is still no playable or official PC version, so avoid any 'GTA 6 PC' downloads.", hi: "Take-Two ne ghair-official GTA 6 PC port 'Leonida' band karwa diya: 24 November ko GitHub se 3,007 repositories hata di gayin. Official PC version abhi nahi hai, 'GTA 6 PC' downloads se bachein." },
    { date: "2026-11-26", link: "/gta-6-point-of-no-return-tourist-trap", en: "Heads-up for Chapter 1 players: Tourist Trap ('Take Up Mattia's Offer') is the point of no return. Finish Shirley's side jobs and make a separate save first.", hi: "Chapter 1 players dhyan dein: Tourist Trap ('Take Up Mattia's Offer') point of no return hai. Pehle Shirley ke side jobs khatam karein aur alag save banayein." },
    { date: "2026-11-23", link: "/gta-6-first-patch-1-002-002", en: "The first patch, 1.002.002, repairs crashes, stuck weather and autosaves.", hi: "Pehla patch 1.002.002 crashes, atka hua mausam aur autosave theek karta hai." },
    { date: "2026-11-22", link: "/guides#cheats", en: "Players have found 61 cheats so far, but only 18 button codes are confirmed. All of them unlock after you finish set goals in the game.", hi: "Ab tak 61 cheats mile hain, lekin sirf 18 codes confirm hain. Sab cheats game mein goals poore karke unlock hote hain." },
    { date: "2026-11-21", link: "https://deadline.com/2026/11/gta6-first-day-sales-4-billion-1237230465/", en: "Take-Two estimates about $3.79 billion in day-one retail sales, with 32.5 million copies sold before launch. These are the company's own estimates, not audited revenue.", hi: "Take-Two ke andaze ke mutabiq pehle din lagbhag $3.79 billion ki sales hui, aur launch se pehle 32.5 million copies bik chuki thin. Ye company ke apne andaze hain." },
    { date: "2026-11-20", link: "https://notebookcheck.net/GTA-6-passes-2-36-billion-in-estimated-launch-day-sales.1455216.0.html", en: "Analytics firm Sensor Tower estimates about 24.6 million digital copies (around $2.36 billion) on day one, including pre-orders.", hi: "Sensor Tower ke andaze se pehle din lagbhag 24.6 million digital copies bikin (takreeban $2.36 billion), pre-orders samet." },
    { i: 0, date: "2026-11-19", link: "https://store.rockstargames.com/game/buy-gta-vi" },
    { date: "2026-11-19", link: "/walkthrough", en: "Our full walkthrough is live: every story mission in order, with a video for almost every mission.", hi: "Hamara full walkthrough live hai: story ke saare missions tarteeb se, takreeban har mission ki video ke saath." },
    { i: 1, date: "2026-11-01", link: "/pc" },
    { date: "2026-10-13", link: "", en: "GamesBeat reported, citing unnamed sources, that a PC version could arrive in the first three months of 2027. Rockstar has not confirmed this.", hi: "GamesBeat ki report (naam na batane wale sources) kehti hai PC version 2027 ke pehle teen mahino mein aa sakta hai. Rockstar ne confirm nahi kiya." }
  ],
  history: [                                      // past Rockstar console → PC gaps
    { game: "Grand Theft Auto IV", console: "2008-04-29", pc: "2008-12-02" },
    { game: "Grand Theft Auto V", console: "2013-09-17", pc: "2015-04-14" },
    { game: "Red Dead Redemption 2", console: "2018-10-26", pc: "2019-11-05" }
  ],
  fallbackRates: { USD:1, EUR:0.92, GBP:0.79, PKR:280, INR:88, CNY:7.1, AED:3.67, SAR:3.75, BDT:120, TRY:41, JPY:150, KRW:1400, BRL:5.4, MXN:18.5, CAD:1.38, AUD:1.52, RUB:80, IDR:16300, MYR:4.3, NGN:1500, EGP:48, ZAR:18, PHP:58, SGD:1.3, THB:34, VND:26000, QAR:3.64, KWD:0.31, OMR:0.385, BHD:0.376, NZD:1.7, HKD:7.8, TWD:31, CHF:0.85, SEK:10, NOK:10.5, PLN:3.9, ARS:1000, CLP:950, COP:4000 },
  popular: ["USD","EUR","GBP","INR","PKR","CNY","AED","SAR","BDT","IDR","BRL","MXN","TRY","JPY","RUB","NGN"]
};
/* ========================================== */

window.PAGES = [
  { id:"home",     href:"/",    icon:"🏙️", nav:"navHome",     desc:null,       pos:[50,50] },
  { id:"games",    href:"games",    icon:"🎮", nav:"navGames",    desc:"dGames",   pos:[44,40] },
  { id:"movies",   href:"movies",   icon:"🎬", nav:"navMovies",   desc:"dMovies",  pos:[72,56] },
  { id:"guides",   href:"guides",   icon:"🌴", nav:"navGuides",   desc:"dGuides",  pos:[38,30] },
  { id:"urdu",     href:"urdu",     icon:"🇵🇰", nav:"navUrdu",     desc:"dUrdu",    pos:[60,62] },
  { id:"articles", href:"articles", icon:"📝", nav:"navArticles", desc:"dArticles",pos:[56,26] },
  { id:"walk",     href:"walkthrough",icon:"📖", nav:"navWalk",    desc:"dWalk",    pos:[66,74] },
  { id:"story",    href:"story",    icon:"🗺️", nav:"navStory",    desc:"dStory",   pos:[30,48] },
  { id:"map",      href:"map",      icon:"📍", nav:"navMap",      desc:"dMap",     pos:[64,40] },
  { id:"price",    href:"price",    icon:"💵", nav:"navPrice",    desc:"dPrice",   pos:[78,28] },
  { id:"countries",href:"countries",icon:"🌍", nav:"navCountries",desc:"dCountries",pos:[86,46] },
  { id:"pc",       href:"pc",       icon:"🖥️", nav:"navPc",       desc:"dPc",      pos:[24,24] },
  { id:"trailers", href:"trailers", icon:"🎬", nav:"navTrailers", desc:"dTrailers",pos:[82,66] },
  { id:"community",href:"community",icon:"💬", nav:"navCommunity",desc:"dCommunity",pos:[42,62] },
  { id:"faq",      href:"faq",      icon:"🛡️", nav:"navFaq",      desc:"dFaq",     pos:[20,72] },
  { id:"news",     href:"news",     icon:"📰", nav:"navNews",     desc:"dNews",    pos:[50,16] },
  { id:"about",    href:"about",    icon:"ℹ️", nav:"navAbout",    desc:"dAbout",   pos:[52,86] }
];

window.LANGS = [
  { code:"en", name:"English" },
  { code:"hi", name:"Urdu/Hindi" },
  { code:"zh", name:"中文" },
  { code:"es", name:"Español" },
  { code:"ar", name:"العربية", rtl:true },
  { code:"pt", name:"Português" },
  { code:"id", name:"Bahasa Indonesia" },
  { code:"fr", name:"Français" },
  { code:"ru", name:"Русский" },
  { code:"de", name:"Deutsch" },
  { code:"ja", name:"日本語" }
];

window.T = {
en:{
 navGames:"Games",dGames:"Release dates, free games and guides beyond GTA 6.",navUrdu:"Roman Urdu",dUrdu:"Guides aur movie news asaan Roman Urdu mein.",navMovies:"Movies",dMovies:"Box office, release dates and post-credits guides.",hKicker:"GAMES · MOVIES · 2026",hH1a:"Games & Movies",hH1b:"Explained",hLead:"Trending game and movie news, guides and explainers – fact-checked, in English and Roman Urdu. Home of the biggest GTA 6 hub.",hCta1:"Latest articles",hCta2:"GTA 6 hub",hChip1:"🎮 Games",hChip2:"🎬 Movies",hChip3:"Independent site",navHome:"Home",navPrice:"Price",navPc:"PC Status",navTrailers:"Trailers",navFaq:"FAQ & Scams",navNews:"News",navAbout:"About",navCountries:"Countries",navCommunity:"Community",dCommunity:"Posts, screenshots and live chat.",navArticles:"Articles",dArticles:"Fact-checked GTA 6 news and explainers.",navGuides:"GTA 6",dGuides:"Money, cheats and beginner tips.",navMap:"Map",dMap:"Leonida map and 100% tracker.",navStory:"Story",navWalk:"Walkthrough",dWalk:"All story missions in order.",dStory:"Characters and the Leonida map.",dCountries:"GTA 6 price in 55+ countries.",gPlay:"🎮 PLAY",gHow:"← → / A D or swipe to switch lanes. Dodge traffic, grab the 💵. W = nitro.",gCrash:"CRASHED!",gReady:"NEON RUN",gScore:"Score",gBest:"Best",gCash:"Cash",gAgain:"▶ Play again",gBack:"Back to site",mGame:"Mission: Neon Run",ctyH:"GTA 6 Price in Every Country",ctyLead:"Pick your country and see the GTA 6 price in your own money, with live exchange rates.",
 loading:"LOADING",menu:"Menu",unofficial:"Unofficial fan site",
 tips:["Tip: real giveaways never ask for your password. Ever.","Tip: buy games only from official stores – no shady links, bestie.","Tip: prices move with exchange rates. Check the Price page.","Tip: press ← → or A / D to drive the car. W = nitro."],
 mArea:"AREA DISCOVERED",mPrice:"PRICE CHECKED",mTrailer:"TRAILER WATCHED",mFaq:"BIG BRAIN MOVE",mLang:"POLYGLOT",mBoost:"NITRO",
 footer1:"GamerBhai is an independent games and movies website. It is not made, approved or sponsored by Rockstar Games, Take-Two Interactive or any studio or publisher it writes about. Grand Theft Auto, GTA and all other names are trademarks of their owners. The 3D city and car are original artwork, not from the game.",
 footer2:"Always buy games from official stores (PlayStation Store, Microsoft Store, Rockstar Store).",
 driveHint:"Drive the car:",
 kicker:"FAN GUIDE · 2026",h1a:"GTA 6",h1b:"Your Guide",
 lead:"Price in every currency, PC status, official trailers and scam alerts. All the tea, no cap.",
 ctaPrice:"Check price",ctaTrailers:"▶ Watch trailers",chipConsole:"PS5 / Xbox: out now",chipPc:"PC: not announced",
 statusTitle:"Is GTA 6 out?",consoles:"PS5 & Xbox Series X|S",outYes:"Out now – it's giving",released:"Console release date",
 pc:"PC (Steam / Epic)",pcNo:"Not announced yet",mobile:"Mobile / PS4 / Xbox One",mobileNo:"Nope",daysSince:"Days since console launch",
 exploreTitle:"Explore the city",dPrice:"Price in your money, any currency.",dPc:"When is it coming to PC?",dTrailers:"Official trailers, in one place.",
 dFaq:"Answers + scam alerts so you don't get finessed.",dNews:"What's new, short and simple.",dAbout:"Who we are + privacy.",go:"GO →",
 latestTitle:"Latest news",seeAll:"All news →",
 priceH:"GTA 6 Price",priceLead:"GTA 6 price in any currency on Earth. Live rates, auto-detected for you.",
 edition:"Edition",std:"Standard",ult:"Ultimate",custom:"Custom",amountUsd:"Amount in USD",yourCurrency:"Your currency",detected:"Detected",
 popular:"Popular currencies",ratesLive:"Live exchange rates – updated",ratesOffline:"Offline approximate rates (live rates didn't load).",
 priceNote:"Approximate. Real store prices change by country, tax and store. Prices are as reported.",
 pcH:"PC Status",pcLead:"Is GTA 6 coming to PC? Here's the real scene.",pcStatusT:"Official PC version",pcStatusV:"Not announced",
 rumourT:"Rumour",rumourV:"Early 2027, say some reports. Rockstar has not confirmed it.",
 historyT:"How long Rockstar made PC players wait before",colGame:"Game",colConsole:"Consoles",colPc:"PC",colGap:"Wait",months:"months",
 waitT:"What to do meanwhile",wait:["Play your own PS5 or Xbox copy on a PC with Remote Play.", "Never download a “GTA 6 PC” file. There is no official one, so it can harm your PC.", "Save some money for the PC version.", "Come back here. We update this page when Rockstar says something new."],
 trH:"Trailers",trLead:"Official GTA 6 trailers from Rockstar's YouTube channel.",trNote:"Videos play from Rockstar Games' official YouTube channel. YouTube may not load in some countries.",play:"Play",
 faqH:"GTA 6 FAQ and Scam Alerts",faqLead:"Straight answers about GTA 6, and how to spot the fakes.",
 faq:[["Can I play GTA 6 on PC?","Not yet. Rockstar has not announced a PC version. GTA IV, Red Dead Redemption 2 and GTA V came to PC 7 to 19 months after the consoles."],["Is GTA 6 on mobile, PS4 or Xbox One?","No. It only runs on PS5 and Xbox Series X|S. Every “GTA 6 APK” and every “PS4 version” is a fake."],["Is there a free download?","No. The game costs $79.99, and you buy it in the official stores or in a shop. Security firms found malware and ad apps behind “free” downloads."],["How big is the download?","About 210 GB on PS5. PlayStation tells players to clear 212 GB. A “GTA 6” file of a few megabytes is never the game."],["Can I win GTA 6 for free?","Only in a real giveaway by a shop or brand you know. It never asks for a fee, card details or your password."]],
 scamH:"⚠ Scam alerts – don't get finessed",
 scams:["“GTA 6 APK” or “GTA 6 for PC”: fake. The game does not exist for phones or PC.","Free code generators: fake. You fill in surveys, they earn money, and no code comes.","“Early access” or “beta keys” for money: fake. The game is already out.","A page that wants your Google or PlayStation password to “verify” you: a trap.","Payment only by bank transfer or crypto: stay away. That money is very hard to get back."],
 newsH:"News",newsLead:"The latest, short and simple.",newsItems:["GTA 6 launched on PS5 and Xbox Series X|S.","No PC version announced. Reports point to early 2027 – not confirmed."],
 aboutH:"About",aboutP1:"GamerBhai explains the games and movies everyone is talking about 🎮🎬 – in plain English and Roman Urdu. We started as a GTA 6 guide (it is still our biggest section: walkthrough, cheats, money, prices in your currency) and now also cover other trending games and big movie releases: box office, release dates, runtimes and post-credits scenes.",
 aboutP2:"How we write: every article lists its sources at the bottom, we say clearly when something is a rumour or an estimate, and we update or correct pages when facts change. We are an independent site – not Rockstar Games, Marvel, Disney or any studio – and we never sell games or ask for passwords. If a site promises free GTA 6 or free movie downloads, it is a scam.",
 privacyH:"Privacy",privacyP:"No sign-up, no email, no tracking you around. Your language, cash and level live in your own browser. If you play Neon Run, your racer name and scores are saved on our leaderboard server (that's how the world top 10 works). Videos and trailers play from YouTube, which may use cookies. Live exchange rates come from open.er-api.com. If we add ads later, the ad partner may use cookies too. Ads & affiliate links: to keep GamerBhai free we may show ads from Google AdSense and include affiliate links (clearly marked). Google and its partners may use cookies to show ads based on your visits to this and other sites; you can opt out at adssettings.google.com. Learn more: policies.google.com/technologies/ads. Contact: contact@gamerbhai.com. Full details: gamerbhai.com/privacy."
}
};
