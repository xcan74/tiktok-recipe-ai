/**
 * RezeptFaden - TikTok Recipe AI Frontend Logic
 * State management, API integration, servings scaling, interactive cook mode & timers.
 */

// Global Application State
const state = {
  currentRecipe: null,
  baseServings: 4,
  currentServings: 4,
  apiKey: localStorage.getItem("gemini_api_key") || "",
  selectedFile: null,
  
  // Cooking Mode State
  cookMode: {
    active: false,
    currentStepIndex: 0,
    timerInterval: null,
    timerSecondsRemaining: 0,
    timerTotalSeconds: 0,
    timerRunning: false
  }
};

let globalAudioContext = null;

function initAudioContext() {
  if (!globalAudioContext) {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (AudioCtx) {
      globalAudioContext = new AudioCtx();
    }
  }
  if (globalAudioContext && globalAudioContext.state === 'suspended') {
    globalAudioContext.resume();
  }
}

// XSS Sanitizer Helper
function escapeHTML(str) {
  if (!str && str !== 0) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

// DOM Elements
const elements = {
  // Navigation & Settings
  btnSettings: document.getElementById("btnSettings"),
  apiKeyStatusDot: document.getElementById("apiKeyStatusDot"),
  settingsModal: document.getElementById("settingsModal"),
  btnCloseSettings: document.getElementById("btnCloseSettings"),
  apiKeyInput: document.getElementById("apiKeyInput"),
  btnToggleKeyVis: document.getElementById("btnToggleKeyVis"),
  btnTestKey: document.getElementById("btnTestKey"),
  btnSaveKey: document.getElementById("btnSaveKey"),
  keyValidationResult: document.getElementById("keyValidationResult"),

  // Input Tabs
  tabLink: document.getElementById("tabLink"),
  tabUpload: document.getElementById("tabUpload"),
  panelLink: document.getElementById("panelLink"),
  panelUpload: document.getElementById("panelUpload"),

  // Link Panel
  tiktokUrlInput: document.getElementById("tiktokUrlInput"),
  btnPaste: document.getElementById("btnPaste"),
  btnAnalyzeLink: document.getElementById("btnAnalyzeLink"),

  // Upload Panel
  dropZone: document.getElementById("dropZone"),
  videoFileInput: document.getElementById("videoFileInput"),
  selectedFileInfo: document.getElementById("selectedFileInfo"),
  selectedFileName: document.getElementById("selectedFileName"),
  btnRemoveFile: document.getElementById("btnRemoveFile"),
  videoCaptionInput: document.getElementById("videoCaptionInput"),
  btnAnalyzeVideo: document.getElementById("btnAnalyzeVideo"),

  // Presets
  presetsList: document.getElementById("presetsList"),

  // Loading Section
  loadingSection: document.getElementById("loadingSection"),
  loadingTitle: document.getElementById("loadingTitle"),
  loadingSubtitle: document.getElementById("loadingSubtitle"),

  // Recipe Section
  recipeSection: document.getElementById("recipeSection"),
  recipeCreator: document.getElementById("recipeCreator"),
  recipeDifficulty: document.getElementById("recipeDifficulty"),
  recipeTags: document.getElementById("recipeTags"),
  recipeTitle: document.getElementById("recipeTitle"),
  recipeDescription: document.getElementById("recipeDescription"),
  statPrepTime: document.getElementById("statPrepTime"),
  statCookTime: document.getElementById("statCookTime"),
  statTotalTime: document.getElementById("statTotalTime"),
  statCalories: document.getElementById("statCalories"),
  
  // Highlights
  highlightsList: document.getElementById("highlightsList"),

  // Ingredients & Scaler
  servingsDisplay: document.getElementById("servingsDisplay"),
  btnDecServings: document.getElementById("btnDecServings"),
  btnIncServings: document.getElementById("btnIncServings"),
  ingredientsList: document.getElementById("ingredientsList"),

  // Nutrition
  nutriCalories: document.getElementById("nutriCalories"),
  nutriProtein: document.getElementById("nutriProtein"),
  nutriCarbs: document.getElementById("nutriCarbs"),
  nutriFat: document.getElementById("nutriFat"),

  // Steps Timeline
  stepCountBadge: document.getElementById("stepCountBadge"),
  stepsTimeline: document.getElementById("stepsTimeline"),

  // Alternatives & Pitfalls
  alternativesGrid: document.getElementById("alternativesGrid"),
  pitfallsList: document.getElementById("pitfallsList"),

  // Actions
  btnStartCookMode: document.getElementById("btnStartCookMode"),
  btnCopyIngredients: document.getElementById("btnCopyIngredients"),
  btnPrintRecipe: document.getElementById("btnPrintRecipe"),

  // Cook Mode Modal
  cookModeModal: document.getElementById("cookModeModal"),
  cookModalTitle: document.getElementById("cookModalTitle"),
  btnCloseCookMode: document.getElementById("btnCloseCookMode"),
  cookProgressBar: document.getElementById("cookProgressBar"),
  cookStepIndicator: document.getElementById("cookStepIndicator"),
  cookStepCategory: document.getElementById("cookStepCategory"),
  cookStepHeading: document.getElementById("cookStepHeading"),
  cookStepInstruction: document.getElementById("cookStepInstruction"),
  cookVisualCue: document.getElementById("cookVisualCue"),
  cookChefTip: document.getElementById("cookChefTip"),
  cookTimerWidget: document.getElementById("cookTimerWidget"),
  timerDigits: document.getElementById("timerDigits"),
  btnTimerStart: document.getElementById("btnTimerStart"),
  btnTimerReset: document.getElementById("btnTimerReset"),
  btnPrevStep: document.getElementById("btnPrevStep"),
  btnNextStep: document.getElementById("btnNextStep"),

  // Toast
  toast: document.getElementById("toastNotification"),
  toastMessage: document.getElementById("toastMessage")
};

// ==========================================================================
// Initialization
// ==========================================================================
document.addEventListener("DOMContentLoaded", () => {
  initApiStatus();
  loadPresets();
  setupEventListeners();
});

async function initApiStatus() {
  try {
    const res = await fetch("/api/health");
    if (res.ok) {
      const data = await res.json();
      if (data.hasApiKey) {
        elements.apiKeyStatusDot.className = "status-dot dot-active";
        if (!elements.apiKeyInput.value) {
          elements.apiKeyInput.placeholder = `Aktiv: ${data.maskedApiKey || 'Konfiguriert'}`;
        }
        return;
      }
    }
  } catch (e) {
    console.error("Health check error:", e);
  }

  if (state.apiKey) {
    elements.apiKeyStatusDot.className = "status-dot dot-active";
    elements.apiKeyInput.value = state.apiKey;
  } else {
    elements.apiKeyStatusDot.className = "status-dot dot-inactive";
  }
}

// ==========================================================================
// Toast Notifications
// ==========================================================================
let toastTimeout = null;
function showToast(message, icon = "ℹ️") {
  elements.toastMessage.textContent = message;
  const iconEl = elements.toast.querySelector(".toast-icon");
  if (iconEl) iconEl.textContent = icon;
  
  elements.toast.classList.remove("hidden");
  if (toastTimeout) clearTimeout(toastTimeout);
  toastTimeout = setTimeout(() => {
    elements.toast.classList.add("hidden");
  }, 4000);
}

// ==========================================================================
// Web Audio API Chime / Beep (No external mp3 file required)
// ==========================================================================
function playTimerChime() {
  try {
    if (!globalAudioContext) return;
    if (globalAudioContext.state === 'suspended') globalAudioContext.resume();
    
    const notes = [587.33, 880.00, 1174.66]; // D5, A5, D6
    notes.forEach((freq, index) => {
      const osc = globalAudioContext.createOscillator();
      const gain = globalAudioContext.createGain();
      
      osc.type = "sine";
      osc.frequency.setValueAtTime(freq, globalAudioContext.currentTime + index * 0.15);
      
      gain.gain.setValueAtTime(0.3, globalAudioContext.currentTime + index * 0.15);
      gain.gain.exponentialRampToValueAtTime(0.0001, globalAudioContext.currentTime + index * 0.15 + 0.8);
      
      osc.connect(gain);
      gain.connect(globalAudioContext.destination);
      
      osc.start(globalAudioContext.currentTime + index * 0.15);
      osc.stop(globalAudioContext.currentTime + index * 0.15 + 0.8);
    });
  } catch (e) {
    console.log("Audio play error:", e);
  }
}

// ==========================================================================
// Event Listeners Setup
// ==========================================================================
function setupEventListeners() {
  // Tabs
  elements.tabLink.addEventListener("click", () => switchTab("link"));
  elements.tabUpload.addEventListener("click", () => switchTab("upload"));

  // Paste button
  elements.btnPaste.addEventListener("click", async () => {
    try {
      const text = await navigator.clipboard.readText();
      if (text) {
        elements.tiktokUrlInput.value = text.trim();
        showToast("Link eingefügt!", "📋");
      }
    } catch (err) {
      showToast("Zwischenablage konnte nicht gelesen werden", "⚠️");
    }
  });

  // Link Analysis Action
  elements.btnAnalyzeLink.addEventListener("click", handleAnalyzeLink);
  elements.tiktokUrlInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") handleAnalyzeLink();
  });

  // File Upload Handlers
  elements.dropZone.addEventListener("click", () => elements.videoFileInput.click());
  elements.videoFileInput.addEventListener("change", handleFileSelected);
  elements.btnRemoveFile.addEventListener("click", (e) => {
    e.stopPropagation();
    resetFileInput();
  });

  // Drag & Drop
  elements.dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    elements.dropZone.classList.add("drag-over");
  });
  elements.dropZone.addEventListener("dragleave", () => {
    elements.dropZone.classList.remove("drag-over");
  });
  elements.dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    elements.dropZone.classList.remove("drag-over");
    if (e.dataTransfer.files.length > 0) {
      elements.videoFileInput.files = e.dataTransfer.files;
      handleFileSelected();
    }
  });

  // Video Analysis Action
  elements.btnAnalyzeVideo.addEventListener("click", handleAnalyzeVideo);

  // Servings Scaler
  elements.btnDecServings.addEventListener("click", () => changeServings(-1));
  elements.btnIncServings.addEventListener("click", () => changeServings(1));

  // Recipe Actions
  elements.btnCopyIngredients.addEventListener("click", copyIngredientsToClipboard);
  elements.btnPrintRecipe.addEventListener("click", () => window.print());
  
  elements.btnStartCookMode.addEventListener("click", () => {
    initAudioContext();
    startCookMode();
  });

  // Cook Mode Actions
  elements.btnCloseCookMode.addEventListener("click", closeCookMode);
  elements.btnPrevStep.addEventListener("click", () => navigateCookStep(-1));
  elements.btnNextStep.addEventListener("click", () => navigateCookStep(1));
  
  elements.btnTimerStart.addEventListener("click", () => {
    initAudioContext();
    toggleTimer();
  });
  elements.btnTimerReset.addEventListener("click", resetTimer);

  // Keyboard navigation for cook mode
  document.addEventListener("keydown", (e) => {
    if (!state.cookMode.active) return;
    if (e.key === "Escape") closeCookMode();
    if (e.key === "ArrowRight") navigateCookStep(1);
    if (e.key === "ArrowLeft") navigateCookStep(-1);
    if (e.key === " ") {
      e.preventDefault();
      toggleTimer();
    }
  });

  // Settings Modal
  elements.btnSettings.addEventListener("click", openSettings);
  elements.btnCloseSettings.addEventListener("click", closeSettings);
  elements.btnToggleKeyVis.addEventListener("click", toggleApiKeyVisibility);
  elements.btnTestKey.addEventListener("click", testApiKey);
  elements.btnSaveKey.addEventListener("click", saveApiKey);
}

// ==========================================================================
// Tabs Logic
// ==========================================================================
function switchTab(tab) {
  if (tab === "link") {
    elements.tabLink.classList.add("active");
    elements.tabUpload.classList.remove("active");
    elements.panelLink.classList.add("active");
    elements.panelUpload.classList.remove("active");
  } else {
    elements.tabUpload.classList.add("active");
    elements.tabLink.classList.remove("active");
    elements.panelUpload.classList.add("active");
    elements.panelLink.classList.remove("active");
  }
}

// ==========================================================================
// File Input Handling
// ==========================================================================
function handleFileSelected() {
  const file = elements.videoFileInput.files[0];
  if (!file) return;

  state.selectedFile = file;
  elements.selectedFileName.textContent = `${file.name} (${(file.size / (1024 * 1024)).toFixed(1)} MB)`;
  elements.selectedFileInfo.classList.remove("hidden");
  elements.btnAnalyzeVideo.disabled = false;
  showToast(`Video ausgewählt: ${file.name}`, "🎥");
}

function resetFileInput() {
  state.selectedFile = null;
  elements.videoFileInput.value = "";
  elements.selectedFileInfo.classList.add("hidden");
  elements.btnAnalyzeVideo.disabled = true;
}

// ==========================================================================
// Presets Loading & Display
// ==========================================================================
async function loadPresets() {
  try {
    const res = await fetch("/api/presets");
    if (!res.ok) return;
    const presets = await res.json();

    elements.presetsList.innerHTML = "";
    presets.forEach(p => {
      const card = document.createElement("div");
      card.className = "preset-card";
      card.innerHTML = `
        <img src="${escapeHTML(p.thumbnail)}" alt="${escapeHTML(p.title)}" class="preset-thumb">
        <div class="preset-info">
          <h4 class="preset-title">${escapeHTML(p.title)}</h4>
          <div class="preset-meta">
            <span>⏱️ ${escapeHTML(p.totalTime)}</span>
            <span>⚡ ${escapeHTML(p.difficulty)}</span>
          </div>
        </div>
      `;
      card.addEventListener("click", () => loadPresetRecipe(p.id));
      elements.presetsList.appendChild(card);
    });
  } catch (err) {
    console.error("Fehler beim Laden der Presets:", err);
  }
}

async function loadPresetRecipe(presetId) {
  showLoading("Rezept wird geladen...", "Strukturierter roter Faden wird aufbereitet");
  try {
    const res = await fetch(`/api/preset/${presetId}`);
    if (!res.ok) throw new Error("Preset nicht gefunden");
    const recipe = await res.json();
    
    setTimeout(() => {
      hideLoading();
      displayRecipe(recipe);
      showToast(`Rezept '${recipe.title}' geladen!`, "✨");
    }, 600);
  } catch (err) {
    hideLoading();
    showToast(err.message, "❌");
  }
}

// ==========================================================================
// Link & Video Analysis
// ==========================================================================
async function handleAnalyzeLink() {
  const url = elements.tiktokUrlInput.value.trim();
  if (!url) {
    showToast("Bitte gib einen TikTok-Link ein.", "⚠️");
    elements.tiktokUrlInput.focus();
    return;
  }

  showLoading("Analysiere TikTok Video...", "Metadaten, Video-Frames & Audio werden extrahiert");
  
  // Simulate progress steps for smooth UX
  const timer1 = setTimeout(() => activateScanStep(2), 1200);
  const timer2 = setTimeout(() => activateScanStep(3), 2400);
  const timer3 = setTimeout(() => activateScanStep(4), 3600);

  try {
    const res = await fetch("/api/analyze-link", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        url: url
      })
    });

    clearTimeout(timer1);
    clearTimeout(timer2);
    clearTimeout(timer3);

    const data = await res.json();
    if (!res.ok || !data.success) {
      throw new Error(data.error || "Analyse fehlgeschlagen");
    }

    hideLoading();
    displayRecipe(data.recipe);
    
    if (data.needsApiKeyNotice) {
      showToast("Metadaten extrahiert! Trage einen API Key ein für 100% Video-Analyse.", "💡");
    } else {
      showToast("Rezept erfolgreich mit Rotem Faden erstellt!", "🎉");
    }
  } catch (err) {
    clearTimeout(timer1);
    clearTimeout(timer2);
    clearTimeout(timer3);
    hideLoading();
    showToast(`Fehler: ${err.message}`, "❌");
  }
}

async function handleAnalyzeVideo() {
  if (!state.selectedFile) {
    showToast("Bitte wähle zuerst ein Video aus.", "⚠️");
    return;
  }

  if (!state.apiKey) {
    openSettings();
    showToast("Für die Videoanalyse ist ein Gemini API Key erforderlich!", "🔑");
    return;
  }

  showLoading("Multimodale KI-Analyse läuft...", "Das Video wird hochgeladen und von Gemini analysiert");
  activateScanStep(1);

  const formData = new FormData();
  formData.append("video", state.selectedFile);
  formData.append("caption", elements.videoCaptionInput.value.trim());

  try {
    const res = await fetch("/api/analyze-video", {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    if (!res.ok || !data.success) {
      throw new Error(data.error || "Video-Analyse fehlgeschlagen");
    }

    hideLoading();
    displayRecipe(data.recipe);
    showToast("Video erfolgreich analysiert & Rezept generiert!", "🎉");
  } catch (err) {
    hideLoading();
    showToast(`Fehler: ${err.message}`, "❌");
  }
}

// ==========================================================================
// Loading Animation UI
// ==========================================================================
function showLoading(title, subtitle) {
  elements.loadingTitle.textContent = title;
  elements.loadingSubtitle.textContent = subtitle;
  elements.loadingSection.classList.remove("hidden");
  elements.recipeSection.classList.add("hidden");
  
  // Reset scan step indicators
  for (let i = 1; i <= 4; i++) {
    const el = document.getElementById(`scanStep${i}`);
    if (el) el.className = i === 1 ? "loading-step-item step-active" : "loading-step-item";
  }

  elements.loadingSection.scrollIntoView({ behavior: "smooth", block: "center" });
}

function activateScanStep(stepNum) {
  for (let i = 1; i <= 4; i++) {
    const el = document.getElementById(`scanStep${i}`);
    if (!el) continue;
    if (i < stepNum) {
      el.className = "loading-step-item step-done";
    } else if (i === stepNum) {
      el.className = "loading-step-item step-active";
    } else {
      el.className = "loading-step-item";
    }
  }
}

function hideLoading() {
  elements.loadingSection.classList.add("hidden");
}

// ==========================================================================
// Recipe Rendering
// ==========================================================================
function displayRecipe(recipe) {
  state.currentRecipe = recipe;
  state.baseServings = recipe.servings || 4;
  state.currentServings = state.baseServings;

  // Header & Meta
  elements.recipeCreator.innerHTML = `<span class="tiktok-badge-icon">🎵</span> ${escapeHTML(recipe.creator || "@tiktok_creator")}`;
  elements.recipeDifficulty.textContent = recipe.difficulty || "Einfach";
  elements.recipeTitle.textContent = recipe.title || "TikTok Rezept";
  elements.recipeDescription.textContent = recipe.description || "";
  
  elements.statPrepTime.textContent = recipe.prepTime || "10 Min.";
  elements.statCookTime.textContent = recipe.cookTime || "15 Min.";
  elements.statTotalTime.textContent = recipe.totalTime || "25 Min.";

  // Nutrition Stats
  if (recipe.nutrition) {
    elements.statCalories.textContent = recipe.nutrition.calories || "ca. 500 kcal";
    elements.nutriCalories.textContent = `🔥 ${recipe.nutrition.calories || '500 kcal'}`;
    elements.nutriProtein.textContent = `💪 ${recipe.nutrition.protein || '20g Protein'}`;
    elements.nutriCarbs.textContent = `🍞 ${recipe.nutrition.carbs || '50g Kohlenhydrate'}`;
    elements.nutriFat.textContent = `🥑 ${recipe.nutrition.fat || '15g Fett'}`;
  }

  // Tags
  elements.recipeTags.innerHTML = "";
  (recipe.tags || []).forEach(t => {
    const tagEl = document.createElement("span");
    tagEl.className = "recipe-tag";
    tagEl.textContent = t.startsWith("#") ? t : `#${t}`;
    elements.recipeTags.appendChild(tagEl);
  });

  // AI Highlights
  elements.highlightsList.innerHTML = "";
  if (recipe.tiktokAnalysisHighlights && recipe.tiktokAnalysisHighlights.length > 0) {
    recipe.tiktokAnalysisHighlights.forEach(h => {
      const li = document.createElement("li");
      li.textContent = h;
      elements.highlightsList.appendChild(li);
    });
    document.getElementById("aiHighlightsCard").classList.remove("hidden");
  } else {
    document.getElementById("aiHighlightsCard").classList.add("hidden");
  }

  // Render Ingredients with current scaling
  renderIngredients();

  // Render Chronological Steps (Roter Faden)
  renderSteps();

  // Render Alternatives
  renderAlternatives();

  // Render Pitfalls
  renderPitfalls();

  // Show Section
  elements.recipeSection.classList.remove("hidden");
  elements.recipeSection.scrollIntoView({ behavior: "smooth", block: "start" });
}

// ==========================================================================
// Servings Scaler & Ingredients Rendering
// ==========================================================================
function changeServings(delta) {
  if (!state.currentRecipe) return;
  const newServings = state.currentServings + delta;
  if (newServings < 1 || newServings > 20) return;
  
  state.currentServings = newServings;
  renderIngredients();
}

function renderIngredients() {
  if (!state.currentRecipe || !state.currentRecipe.ingredients) return;
  
  elements.servingsDisplay.textContent = `${state.currentServings} ${state.currentServings === 1 ? 'Portion' : 'Portionen'}`;
  
  const scaleRatio = state.currentServings / state.baseServings;
  elements.ingredientsList.innerHTML = "";

  // Group by category if available
  const categories = {};
  state.currentRecipe.ingredients.forEach(ing => {
    const cat = ing.category || "Zutaten";
    if (!categories[cat]) categories[cat] = [];
    categories[cat].push(ing);
  });

  for (const [catName, ings] of Object.entries(categories)) {
    const catHeader = document.createElement("div");
    catHeader.className = "ing-category-header";
    catHeader.textContent = catName;
    elements.ingredientsList.appendChild(catHeader);

    ings.forEach(ing => {
      const scaledAmount = ing.amount ? formatAmount(ing.amount * scaleRatio) : "";
      
      const item = document.createElement("div");
      item.className = "ing-item";
      item.innerHTML = `
        <div class="ing-checkbox"></div>
        <div class="ing-details">
          <span class="ing-amount">${escapeHTML(scaledAmount)} ${escapeHTML(ing.unit || "")}</span>
          <span class="ing-text"> ${escapeHTML(ing.name)}</span>
          ${ing.notes ? `<span class="ing-note">${escapeHTML(ing.notes)}</span>` : ""}
        </div>
      `;

      item.addEventListener("click", () => {
        item.classList.toggle("checked");
      });

      elements.ingredientsList.appendChild(item);
    });
  }
}

function formatAmount(val) {
  if (val === null || val === undefined || isNaN(val)) return "";
  // If whole number
  if (Math.abs(val - Math.round(val)) < 0.05) {
    return Math.round(val).toString();
  }
  // If common fraction
  const decimals = val - Math.floor(val);
  if (Math.abs(decimals - 0.5) < 0.05) {
    return Math.floor(val) === 0 ? "½" : `${Math.floor(val)} ½`;
  }
  if (Math.abs(decimals - 0.25) < 0.05) {
    return Math.floor(val) === 0 ? "¼" : `${Math.floor(val)} ¼`;
  }
  if (Math.abs(decimals - 0.75) < 0.05) {
    return Math.floor(val) === 0 ? "¾" : `${Math.floor(val)} ¾`;
  }
  return Number.isInteger(val) ? val.toString() : val.toFixed(1).replace(".", ",");
}

// ==========================================================================
// Chronological Steps Timeline Rendering
// ==========================================================================
function renderSteps() {
  if (!state.currentRecipe || !state.currentRecipe.steps) return;
  const steps = state.currentRecipe.steps;
  
  elements.stepCountBadge.textContent = `${steps.length} Schritte`;
  elements.stepsTimeline.innerHTML = "";

  steps.forEach((step, idx) => {
    const card = document.createElement("div");
    card.className = "step-item-card";
    
    card.innerHTML = `
      <div class="step-number-col">
        <div class="step-circle">${escapeHTML(step.stepNumber || (idx + 1))}</div>
        <div class="step-line"></div>
      </div>
      <div class="step-content-box">
        <div class="step-top">
          <span class="step-category-pill">${escapeHTML(step.category || 'Zubereitung')}</span>
          ${step.durationMinutes ? `<span class="step-time-badge">⏱️ ca. ${escapeHTML(step.durationMinutes)} Min.</span>` : ''}
        </div>
        <h3 class="step-title-text">${escapeHTML(step.title)}</h3>
        <p class="step-instruction-text">${escapeHTML(step.instruction)}</p>
        
        <div class="step-sub-box">
          ${step.visualCues ? `
            <div class="step-cue-item cue-visual">
              <span>👁️</span>
              <span><strong>Woran erkennt man es:</strong> ${escapeHTML(step.visualCues)}</span>
            </div>
          ` : ''}
          ${step.chefTips ? `
            <div class="step-cue-item cue-tip">
              <span>💡</span>
              <span><strong>Tipp:</strong> ${escapeHTML(step.chefTips)}</span>
            </div>
          ` : ''}
        </div>
      </div>
    `;

    elements.stepsTimeline.appendChild(card);
  });
}

// ==========================================================================
// Dietary Alternatives & Pitfalls Rendering
// ==========================================================================
function renderAlternatives() {
  if (!state.currentRecipe || !state.currentRecipe.dietaryAlternatives) return;
  const alts = state.currentRecipe.dietaryAlternatives;
  
  elements.alternativesGrid.innerHTML = "";

  const altConfigs = [
    { key: "vegan", label: "🌿 100% Vegan", icon: "🌱" },
    { key: "glutenFree", label: "🌾 Glutenfrei", icon: "🌾" },
    { key: "lactoseFree", label: "🥛 Laktosefrei", icon: "🥛" },
    { key: "lowCarb", label: "🥑 Low Carb", icon: "🥑" },
    { key: "pantry", label: "🥫 Vorratskammer-Ersatz", icon: "🥫" },
    { key: "lessSpicy", label: "🌶️ Mildere Variante", icon: "🌶️" }
  ];

  altConfigs.forEach(cfg => {
    if (alts[cfg.key]) {
      const card = document.createElement("div");
      card.className = "alt-card";
      card.innerHTML = `
        <div class="alt-card-header">
          <span class="alt-card-title">${escapeHTML(cfg.label)}</span>
        </div>
        <p class="alt-card-desc">${escapeHTML(alts[cfg.key])}</p>
      `;
      elements.alternativesGrid.appendChild(card);
    }
  });
}

function renderPitfalls() {
  if (!state.currentRecipe || !state.currentRecipe.chefPitfalls) return;
  const pitfalls = state.currentRecipe.chefPitfalls;
  
  elements.pitfallsList.innerHTML = "";
  pitfalls.forEach(p => {
    const li = document.createElement("li");
    li.className = "pitfall-item";
    li.textContent = p;
    elements.pitfallsList.appendChild(li);
  });
}

// ==========================================================================
// WhatsApp & Text Copy
// ==========================================================================
function copyIngredientsToClipboard() {
  if (!state.currentRecipe || !state.currentRecipe.ingredients) return;
  
  const scaleRatio = state.currentServings / state.baseServings;
  let text = `🛒 *Einkaufsliste: ${state.currentRecipe.title}*\n`;
  text += `👥 Für ${state.currentServings} Portionen:\n\n`;

  state.currentRecipe.ingredients.forEach(ing => {
    const amt = ing.amount ? formatAmount(ing.amount * scaleRatio) : "";
    text += `▫️ ${amt} ${ing.unit || ""} ${ing.name} ${ing.notes ? `(${ing.notes})` : ""}\n`;
  });

  text += `\n✨ Erstellt mit RezeptFaden TikTok AI`;

  navigator.clipboard.writeText(text).then(() => {
    showToast("Einkaufsliste in die Zwischenablage kopiert!", "📋");
  }).catch(() => {
    showToast("Kopieren fehlgeschlagen", "❌");
  });
}

// Screen Wake Lock Handler (Keeps screen awake while cooking)
let wakeLockSentinel = null;

async function requestWakeLock() {
  try {
    if ('wakeLock' in navigator) {
      wakeLockSentinel = await navigator.wakeLock.request('screen');
      wakeLockSentinel.addEventListener('release', () => {
        wakeLockSentinel = null;
      });
    }
  } catch (err) {
    console.log("Wake Lock konnte nicht aktiviert werden:", err);
  }
}

async function releaseWakeLock() {
  if (wakeLockSentinel !== null) {
    try {
      await wakeLockSentinel.release();
      wakeLockSentinel = null;
    } catch (err) {
      console.log("Wake Lock Release Fehler:", err);
    }
  }
}

// Re-activate Wake Lock on tab change
document.addEventListener('visibilitychange', async () => {
  if (document.visibilityState === 'visible' && state.cookMode.active) {
    if (wakeLockSentinel === null) {
      await requestWakeLock();
    }
  }
});

// ==========================================================================
// Fullscreen Cooking Mode Logic
// ==========================================================================
async function startCookMode() {
  if (!state.currentRecipe || !state.currentRecipe.steps || state.currentRecipe.steps.length === 0) {
    showToast("Keine Schritte für den Kochmodus vorhanden.", "⚠️");
    return;
  }

  state.cookMode.active = true;
  state.cookMode.currentStepIndex = 0;
  
  elements.cookModalTitle.textContent = state.currentRecipe.title;
  elements.cookModeModal.classList.remove("hidden");
  document.body.style.overflow = "hidden";

  // Display während des Kochens aktiv halten
  await requestWakeLock();

  updateCookStepView();
}

async function closeCookMode() {
  state.cookMode.active = false;
  resetTimer();
  await releaseWakeLock();
  elements.cookModeModal.classList.add("hidden");
  document.body.style.overflow = "auto";
}

function navigateCookStep(direction) {
  const steps = state.currentRecipe.steps;
  const newIndex = state.cookMode.currentStepIndex + direction;
  
  if (newIndex >= 0 && newIndex < steps.length) {
    state.cookMode.currentStepIndex = newIndex;
    resetTimer();
    updateCookStepView();
  } else if (newIndex >= steps.length) {
    // Finished all steps
    showToast("Guten Appetit! Alle Schritte erfolgreich abgeschlossen! 🥳", "🎉");
    playTimerChime();
    closeCookMode();
  }
}

function updateCookStepView() {
  const steps = state.currentRecipe.steps;
  const step = steps[state.cookMode.currentStepIndex];
  const total = steps.length;
  const cur = state.cookMode.currentStepIndex + 1;

  // Progress Bar
  const percent = Math.round((cur / total) * 100);
  elements.cookProgressBar.style.width = `${percent}%`;
  elements.cookStepIndicator.textContent = `Schritt ${cur} von ${total}`;

  // Content
  elements.cookStepCategory.textContent = step.category || "Zubereitung";
  elements.cookStepHeading.textContent = step.title;
  elements.cookStepInstruction.textContent = step.instruction;

  // Visual cues & Tips
  if (step.visualCues) {
    elements.cookVisualCue.textContent = step.visualCues;
    elements.cookVisualCue.parentElement.parentElement.style.display = "flex";
  } else {
    elements.cookVisualCue.parentElement.parentElement.style.display = "none";
  }

  if (step.chefTips) {
    elements.cookChefTip.textContent = step.chefTips;
    elements.cookChefTip.parentElement.parentElement.style.display = "flex";
  } else {
    elements.cookChefTip.parentElement.parentElement.style.display = "none";
  }

  // Timer setup
  if (step.timerSeconds && step.timerSeconds > 0) {
    state.cookMode.timerTotalSeconds = step.timerSeconds;
    state.cookMode.timerSecondsRemaining = step.timerSeconds;
    updateTimerDisplay();
    elements.cookTimerWidget.classList.remove("hidden");
  } else if (step.durationMinutes && step.durationMinutes > 0) {
    state.cookMode.timerTotalSeconds = step.durationMinutes * 60;
    state.cookMode.timerSecondsRemaining = step.durationMinutes * 60;
    updateTimerDisplay();
    elements.cookTimerWidget.classList.remove("hidden");
  } else {
    elements.cookTimerWidget.classList.add("hidden");
  }

  // Button States
  elements.btnPrevStep.disabled = state.cookMode.currentStepIndex === 0;
  if (cur === total) {
    elements.btnNextStep.innerHTML = "Fertigstellen 🏁";
  } else {
    elements.btnNextStep.innerHTML = "Nächster Schritt →";
  }
}

// ==========================================================================
// Timer Logic
// ==========================================================================
function updateTimerDisplay() {
  const m = Math.floor(state.cookMode.timerSecondsRemaining / 60);
  const s = state.cookMode.timerSecondsRemaining % 60;
  elements.timerDigits.textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

function toggleTimer() {
  if (state.cookMode.timerRunning) {
    // Pause
    clearInterval(state.cookMode.timerInterval);
    state.cookMode.timerRunning = false;
    elements.btnTimerStart.textContent = "▶ Fortsetzen";
    elements.btnTimerStart.className = "btn-timer-action btn-timer-start";
  } else {
    // Start
    if (state.cookMode.timerSecondsRemaining <= 0) {
      state.cookMode.timerSecondsRemaining = state.cookMode.timerTotalSeconds;
    }
    state.cookMode.timerRunning = true;
    elements.btnTimerStart.textContent = "⏸ Pause";
    elements.btnTimerStart.className = "btn-timer-action btn-warning";

    // [M2] Guard: Altes Intervall sicherheitshalber clearen
    clearInterval(state.cookMode.timerInterval);
    state.cookMode.timerInterval = setInterval(() => {
      state.cookMode.timerSecondsRemaining--;
      updateTimerDisplay();

      if (state.cookMode.timerSecondsRemaining <= 0) {
        clearInterval(state.cookMode.timerInterval);
        state.cookMode.timerRunning = false;
        elements.btnTimerStart.textContent = "▶ Start";
        playTimerChime();
        showToast("⏰ Timer abgelaufen!", "🔔");
      }
    }, 1000);
  }
}

function resetTimer() {
  clearInterval(state.cookMode.timerInterval);
  state.cookMode.timerRunning = false;
  state.cookMode.timerSecondsRemaining = state.cookMode.timerTotalSeconds;
  updateTimerDisplay();
  elements.btnTimerStart.textContent = "▶ Start";
  elements.btnTimerStart.className = "btn-timer-action btn-timer-start";
}

// ==========================================================================
// API Key Settings Modal
// ==========================================================================
function openSettings() {
  elements.apiKeyInput.value = state.apiKey;
  elements.keyValidationResult.className = "key-result-msg hidden";
  elements.settingsModal.classList.remove("hidden");
}

function closeSettings() {
  elements.settingsModal.classList.add("hidden");
}

function toggleApiKeyVisibility() {
  if (elements.apiKeyInput.type === "password") {
    elements.apiKeyInput.type = "text";
    elements.btnToggleKeyVis.textContent = "🙈";
  } else {
    elements.apiKeyInput.type = "password";
    elements.btnToggleKeyVis.textContent = "👁️";
  }
}

async function testApiKey() {
  const key = elements.apiKeyInput.value.trim();
  if (!key) {
    elements.keyValidationResult.className = "key-result-msg error";
    elements.keyValidationResult.textContent = "Bitte gib zuerst einen Key ein.";
    return;
  }

  elements.btnTestKey.disabled = true;
  elements.btnTestKey.textContent = "Prüfe...";

  try {
    const res = await fetch("/api/verify-key", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ apiKey: key })
    });
    const data = await res.json();

    if (res.ok && data.valid) {
      elements.keyValidationResult.className = "key-result-msg success";
      elements.keyValidationResult.textContent = "✅ Gültiger Gemini API Key!";
    } else {
      elements.keyValidationResult.className = "key-result-msg error";
      elements.keyValidationResult.textContent = `❌ ${data.message || 'Key ungültig'}`;
    }
  } catch (err) {
    elements.keyValidationResult.className = "key-result-msg error";
    elements.keyValidationResult.textContent = `❌ Verbindungstest fehlgeschlagen: ${err.message}`;
  } finally {
    elements.btnTestKey.disabled = false;
    elements.btnTestKey.textContent = "Key testen";
  }
}

function saveApiKey() {
  const key = elements.apiKeyInput.value.trim();
  state.apiKey = key;
  localStorage.setItem("gemini_api_key", key);
  initApiStatus();
  closeSettings();
  showToast("API Key erfolgreich gespeichert!", "💾");
}
