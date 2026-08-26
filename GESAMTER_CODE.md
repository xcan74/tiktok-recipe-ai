# 🍳 RezeptFaden – Vollständige Code-Dokumentation (Digital Editorial Edition)

Dieses Dokument enthält den **kompletten Quellcode** des Projekts **RezeptFaden (TikTok Recipe AI)** im neuen **"Digital Editorial / Newspaper UI"** Stil inklusive aller Sicherheits- & Architektur-Optimierungen.

---

## 📑 Inhaltsverzeichnis

1. [Design-Philosophie & Architektur](#1-design-philosophie--architektur)
2. [Frontend: `public/index.html` (Newspaper Broadsheet Markup)](#2-publicindexhtml)
3. [Frontend: `public/style.css` (Editorial & Newspaper UI Stylesheet)](#3-publicstylecss)
4. [Frontend: `public/app.js` (Logik, XSS-Schutz, Wake Lock, Timer)](#4-publicappjs)
5. [Backend: `server/app.py` (Flask REST-Server mit Sicherheits-Guards)](#5-serverapppy)
6. [Backend: `server/gemini_analyzer.py` (Multimodale KI-Analyse)](#6-servergemini_analyzerpy)
7. [Backend: `server/tiktok_resolver.py` (Metadaten & Video-Extraktion)](#7-servertiktok_resolverpy)

---

## 1. Design-Philosophie & Architektur

- **Layout**: Strenges, asymmetrisches Raster mit durchgehenden, harten `1px solid #111` Spaltentrenn-Linien.
- **Formen**: Konsequent `border-radius: 0` – absolut keine abgerundeten Kanten.
- **Farben**: Warmes Zeitungspapier (`#f7f6f2`) mit dezentem Dot-Grid, tiefschwarze Druckfarbe (`#111111`) und Ziegelrot (`#cc3333`) als typografischer Akzent.
- **Typografie**:
  - Schlagzeilen: `Playfair Display` (massive Serifenschrift, enger Zeilenabstand).
  - Fließtext: `Lora` mit rotem **Drop Cap** (Initial) am Textanfang.
  - Daten, Timer & Labels: `Space Mono` (Schreibmaschinen-/Ticker-Schrift).
  - Navigation & Buttons: `Inter` (Großbuchstaben mit weitem Laufweiten-Tracking).

---

## 2. `public/index.html`

```html
<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>RezeptFaden – TikTok Videos in perfekte Rezepte verwandeln</title>
  <meta name="description" content="Verwandle hektische TikTok-Videos in glasklare Rezepte mit klarem roten Faden, genauen Mengenangaben, Alternativen und interaktivem Koch-Modus.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400;1,700&family=Lora:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Space+Mono:wght@400;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- Dot-Grid Background Pattern -->
  <div class="dot-grid-bg"></div>

  <!-- NEWSPAPER MASTHEAD -->
  <header class="masthead">
    <div class="masthead-inner">
      <div class="masthead-meta-left">
        <span class="masthead-date mono">Ausgabe Nr. 001</span>
      </div>
      <div class="masthead-center">
        <div class="masthead-rule"></div>
        <h1 class="masthead-title">Rezept<span class="accent">Faden</span></h1>
        <p class="masthead-subtitle mono">— TikTok Recipe Intelligence —</p>
        <div class="masthead-rule"></div>
      </div>
      <div class="masthead-meta-right">
        <button id="btnSettings" class="btn-settings" title="Gemini API Einstellungen">
          <span class="mono">API KEY</span>
          <span id="apiKeyStatusDot" class="status-dot dot-inactive"></span>
        </button>
      </div>
    </div>
  </header>

  <!-- SECTION NAV BAR -->
  <nav class="section-nav">
    <div class="section-nav-inner">
      <span class="nav-item">REZEPT-ANALYSE</span>
      <span class="nav-dot">■</span>
      <span class="nav-item">KOCH-MODUS</span>
      <span class="nav-dot">■</span>
      <span class="nav-item">ALTERNATIVEN</span>
      <span class="nav-dot">■</span>
      <span class="nav-item">PROFI-TIPPS</span>
    </div>
  </nav>

  <!-- MAIN CONTENT -->
  <main class="newspaper-main">

    <!-- HERO / LEDE SECTION -->
    <section class="lede-section">
      <div class="lede-grid">
        <div class="lede-headline-col">
          <p class="kicker mono"><span class="red-square"></span> MULTIMODALE VIDEO- & AUDIO-KI</p>
          <h2 class="lede-title">Schluss mit chaotischen TikTok-Rezepten. <em>Finde den roten Faden.</em></h2>
          <p class="lede-body editorial-text">Analysiere jedes TikTok-Kochvideo mit künstlicher Intelligenz. Die App extrahiert Bild für Bild, hört die gesprochenen Anweisungen, liest die Caption — und erstellt daraus ein kristallklares Rezept mit exakten Grammzahlen, chronologischen Schritten und smarten Alternativen für jede Ernährungsform.</p>
        </div>
        <div class="lede-sidebar">
          <div class="sidebar-box">
            <h3 class="sidebar-title sans-upper">So funktioniert's</h3>
            <div class="sidebar-steps">
              <div class="sidebar-step">
                <span class="step-num mono">01</span>
                <span class="step-desc">TikTok-Link einfügen oder Video hochladen</span>
              </div>
              <div class="sidebar-step">
                <span class="step-num mono">02</span>
                <span class="step-desc">KI analysiert Video, Audio & Caption</span>
              </div>
              <div class="sidebar-step">
                <span class="step-num mono">03</span>
                <span class="step-desc">Strukturiertes Rezept mit rotem Faden</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- INPUT SECTION -->
    <section class="input-section">
      <div class="input-section-header">
        <h3 class="section-headline sans-upper">Rezept-Analyse starten</h3>
        <div class="headline-rule"></div>
      </div>

      <div class="input-card">
        <!-- Tab Selector -->
        <div class="input-tabs">
          <button id="tabLink" class="tab-btn active">
            <span class="tab-icon mono">01</span> TikTok-Link
          </button>
          <button id="tabUpload" class="tab-btn">
            <span class="tab-icon mono">02</span> Video hochladen
          </button>
        </div>

        <!-- Tab: Link Input -->
        <div id="panelLink" class="tab-panel active">
          <div class="url-input-wrapper">
            <input 
              type="url" 
              id="tiktokUrlInput" 
              placeholder="https://www.tiktok.com/@creator/video/..." 
              autocomplete="off"
              class="text-input"
            >
            <button id="btnPaste" class="btn-ghost" title="Link aus Zwischenablage einfügen">
              EINFÜGEN
            </button>
            <button id="btnAnalyzeLink" class="btn-primary">
              REZEPT ERSTELLEN →
            </button>
          </div>
          <p class="input-hint mono">Unterstützt alle TikTok-Links inkl. Kurzlinks vm.tiktok.com/...</p>
        </div>

        <!-- Tab: Video Upload -->
        <div id="panelUpload" class="tab-panel">
          <div id="dropZone" class="drop-zone">
            <input type="file" id="videoFileInput" accept="video/mp4,video/quicktime,video/webm,video/mkv" class="file-input-hidden">
            <div class="drop-zone-content">
              <span class="drop-icon mono">▶</span>
              <h3 class="drop-title">Video hier hineinziehen oder klicken</h3>
              <p class="drop-subtitle mono">MP4, MOV, WebM — max. 100 MB</p>
              <div id="selectedFileInfo" class="selected-file-info hidden">
                <span class="file-name mono" id="selectedFileName">video.mp4</span>
                <button id="btnRemoveFile" class="btn-remove" title="Entfernen">✕</button>
              </div>
            </div>
          </div>
          <div class="upload-extra-fields">
            <input 
              type="text" 
              id="videoCaptionInput" 
              placeholder="Optionale Video-Beschreibung / Caption..."
              class="text-input"
            >
            <button id="btnAnalyzeVideo" class="btn-primary btn-full" disabled>
              VIDEO MIT KI ANALYSIEREN →
            </button>
          </div>
        </div>
      </div>

      <!-- Quick Demo Presets -->
      <div class="presets-section">
        <p class="presets-label mono"><span class="red-square"></span> ODER TESTE VIRALE TIKTOK-HITS:</p>
        <div id="presetsList" class="presets-grid"></div>
      </div>
    </section>

    <!-- LOADING / SCANNING STATE -->
    <section id="loadingSection" class="loading-section hidden">
      <div class="scanner-container">
        <div class="scanner-animation">
          <span class="scanner-icon">◉</span>
        </div>
        <h2 class="loading-title" id="loadingTitle">KI analysiert dein TikTok Video...</h2>
        <p class="loading-subtitle mono" id="loadingSubtitle">Video wird Bild für Bild und Tonspur verarbeitet</p>
        
        <div class="loading-steps-list">
          <div class="loading-step-item step-active" id="scanStep1">
            <span class="step-status-icon mono">01</span>
            <span class="step-status-text">Video-Frames & On-Screen Texte erkennen</span>
          </div>
          <div class="loading-step-item" id="scanStep2">
            <span class="step-status-icon mono">02</span>
            <span class="step-status-text">Audiospur & gesprochene Anweisungen transkribieren</span>
          </div>
          <div class="loading-step-item" id="scanStep3">
            <span class="step-status-icon mono">03</span>
            <span class="step-status-text">Mengenangaben & Proportionen standardisieren</span>
          </div>
          <div class="loading-step-item" id="scanStep4">
            <span class="step-status-icon mono">04</span>
            <span class="step-status-text">Strukturierten roten Faden & Alternativen erstellen</span>
          </div>
        </div>
      </div>
    </section>

    <!-- RECIPE OUTPUT VIEW -->
    <section id="recipeSection" class="recipe-section hidden">
      
      <!-- Recipe Masthead -->
      <div class="recipe-masthead">
        <div class="recipe-meta-top">
          <span class="recipe-creator-badge mono" id="recipeCreator">
            <span class="tiktok-badge-icon">♪</span> @creator
          </span>
          <span class="recipe-difficulty-badge mono" id="recipeDifficulty">Einfach</span>
          <div class="recipe-tags-list" id="recipeTags"></div>
        </div>

        <h1 class="recipe-main-title" id="recipeTitle">Rezept-Titel</h1>
        <p class="recipe-main-desc editorial-text" id="recipeDescription">Beschreibung...</p>

        <div class="recipe-stats-row">
          <div class="stat-item">
            <span class="stat-label mono">VORBEREIT.</span>
            <span class="stat-value" id="statPrepTime">10 Min.</span>
          </div>
          <div class="stat-item">
            <span class="stat-label mono">KOCHZEIT</span>
            <span class="stat-value" id="statCookTime">20 Min.</span>
          </div>
          <div class="stat-item">
            <span class="stat-label mono">GESAMT</span>
            <span class="stat-value" id="statTotalTime">30 Min.</span>
          </div>
          <div class="stat-item">
            <span class="stat-label mono">KALORIEN</span>
            <span class="stat-value" id="statCalories">520 kcal</span>
          </div>
        </div>

        <!-- Action Bar -->
        <div class="recipe-action-bar">
          <button id="btnStartCookMode" class="btn-primary btn-cook-mode">
            KOCH-MODUS STARTEN →
          </button>
          <button id="btnCopyIngredients" class="btn-ghost" title="Einkaufsliste kopieren">
            EINKAUFSLISTE KOPIEREN
          </button>
          <button id="btnPrintRecipe" class="btn-ghost" title="Drucken / PDF">
            PDF / DRUCKEN
          </button>
        </div>
      </div>

      <!-- AI Video Analysis Highlights -->
      <div class="highlights-card" id="aiHighlightsCard">
        <h3 class="card-title sans-upper"><span class="red-square"></span> Was die KI erkannt hat</h3>
        <ul class="highlights-list" id="highlightsList"></ul>
      </div>

      <!-- MAIN RECIPE GRID -->
      <div class="recipe-grid-layout">
        
        <!-- LEFT: Ingredients -->
        <div class="ingredients-column">
          <div class="ingredients-card">
            <div class="ingredients-header">
              <div>
                <h2 class="section-title">Zutaten</h2>
                <span class="section-subtitle mono">Klicke zum Abhaken</span>
              </div>
              <div class="servings-scaler">
                <button id="btnDecServings" class="btn-scaler" title="Portion verringern">−</button>
                <span class="servings-count mono" id="servingsDisplay">4 Portionen</span>
                <button id="btnIncServings" class="btn-scaler" title="Portion erhöhen">+</button>
              </div>
            </div>
            <div class="ingredients-list" id="ingredientsList"></div>
          </div>

          <!-- Nutrition -->
          <div class="nutrition-card">
            <h3 class="card-title-sm mono">NÄHRWERTE (PRO PORTION CA.)</h3>
            <div class="nutrition-pills" id="nutritionPills">
              <span class="nutri-pill" id="nutriCalories">520 kcal</span>
              <span class="nutri-pill" id="nutriProtein">24g Protein</span>
              <span class="nutri-pill" id="nutriCarbs">58g Kohlenhydrate</span>
              <span class="nutri-pill" id="nutriFat">18g Fett</span>
            </div>
          </div>
        </div>

        <!-- RIGHT: Steps -->
        <div class="steps-column">
          <div class="steps-card">
            <div class="steps-header">
              <h2 class="section-title">Der Rote Faden — Schritt für Schritt</h2>
              <span class="step-count-badge mono" id="stepCountBadge">7 Schritte</span>
            </div>
            <div class="steps-timeline" id="stepsTimeline"></div>
          </div>

          <!-- Alternatives -->
          <div class="alternatives-card">
            <h2 class="section-title"><span class="red-square"></span> Smarte Alternativen & Diäten</h2>
            <p class="section-subtitle">Zutat fehlt oder spezielle Ernährungsform? Die besten Anpassungen:</p>
            <div class="alternatives-grid" id="alternativesGrid"></div>
          </div>

          <!-- Pitfalls -->
          <div class="pitfalls-card">
            <h2 class="section-title"><span class="red-square"></span> Profi-Tipps & Fehlervermeidung</h2>
            <p class="section-subtitle">Was im hektischen TikTok-Video oft zu kurz kommt:</p>
            <ul class="pitfalls-list" id="pitfallsList"></ul>
          </div>
        </div>
      </div>

    </section>

  </main>

  <!-- SETTINGS MODAL -->
  <div id="settingsModal" class="modal-backdrop hidden">
    <div class="modal-box">
      <div class="modal-header">
        <h3 class="modal-title">Gemini API Konfiguration</h3>
        <button id="btnCloseSettings" class="btn-close-modal">✕</button>
      </div>
      <div class="modal-body">
        <p class="modal-desc">
          Für die <strong>Live-Videoanalyse</strong> von beliebigen neuen TikTok-Links & Videos nutzt diese App Google Gemini 2.5 / 3.7 Flash. 
          Dein Key wird sicher in deinem Browser gespeichert.
        </p>
        <div class="form-group">
          <label for="apiKeyInput" class="form-label mono">GEMINI API KEY:</label>
          <div class="key-input-wrapper">
            <input type="password" id="apiKeyInput" placeholder="AIzaSy..." class="text-input">
            <button id="btnToggleKeyVis" class="btn-ghost btn-sm">SHOW</button>
          </div>
          <small class="form-help mono">
            Kostenlosen Key erstellen auf <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Google AI Studio</a>.
          </small>
        </div>
        <div id="keyValidationResult" class="key-result-msg hidden"></div>
      </div>
      <div class="modal-footer">
        <button id="btnTestKey" class="btn-ghost">KEY TESTEN</button>
        <button id="btnSaveKey" class="btn-primary">SPEICHERN</button>
      </div>
    </div>
  </div>

  <!-- FULLSCREEN COOK MODE -->
  <div id="cookModeModal" class="cook-mode-overlay hidden">
    <div class="cook-mode-container">
      
      <div class="cook-top-bar">
        <div class="cook-recipe-info">
          <span class="cook-tag mono">KOCH-MODUS</span>
          <h2 class="cook-recipe-title" id="cookModalTitle">Rezeptname</h2>
        </div>
        <button id="btnCloseCookMode" class="btn-ghost btn-close-cook" title="Koch-Modus beenden">
          ✕ BEENDEN
        </button>
      </div>

      <div class="cook-progress-wrapper">
        <div class="cook-progress-bar" id="cookProgressBar"></div>
      </div>
      <div class="cook-step-indicator mono" id="cookStepIndicator">
        Schritt 1 von 6
      </div>

      <div class="cook-step-body">
        <div class="cook-step-category mono" id="cookStepCategory">Vorbereitung</div>
        <h1 class="cook-step-title" id="cookStepHeading">Schritt-Überschrift</h1>
        
        <div class="cook-instruction-box">
          <p class="cook-instruction-text" id="cookStepInstruction">Anleitung...</p>
        </div>

        <div class="cook-cues-grid">
          <div class="cue-card cue-visual">
            <span class="cue-icon mono">VISUELL</span>
            <div class="cue-content">
              <p class="cue-text" id="cookVisualCue">Bis goldbraun...</p>
            </div>
          </div>
          <div class="cue-card cue-tip">
            <span class="cue-icon mono">TIPP</span>
            <div class="cue-content">
              <p class="cue-text" id="cookChefTip">Hitze reduzieren...</p>
            </div>
          </div>
        </div>

        <div id="cookTimerWidget" class="cook-timer-widget hidden">
          <div class="timer-display">
            <span class="timer-digits mono" id="timerDigits">00:00</span>
            <span class="timer-sub mono">TIMER</span>
          </div>
          <div class="timer-controls">
            <button id="btnTimerStart" class="btn-primary btn-timer-start">▶ START</button>
            <button id="btnTimerReset" class="btn-ghost btn-timer-reset">↺ RESET</button>
          </div>
        </div>
      </div>

      <div class="cook-bottom-bar">
        <button id="btnPrevStep" class="btn-ghost btn-prev">
          ← VORHERIGER SCHRITT
        </button>
        <button id="btnNextStep" class="btn-primary btn-next">
          NÄCHSTER SCHRITT →
        </button>
      </div>
    </div>
  </div>

  <!-- Toast Notification -->
  <div id="toastNotification" class="toast hidden">
    <span class="toast-icon">■</span>
    <span class="toast-message mono" id="toastMessage">Nachricht</span>
  </div>

  <!-- Footer -->
  <footer class="app-footer">
    <div class="footer-rule"></div>
    <p class="mono">RezeptFaden — TikTok Recipe Intelligence • Entwickelt für Foodies & Hobbyköche</p>
  </footer>

  <script src="app.js"></script>
</body>
</html>
```
