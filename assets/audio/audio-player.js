/**
 * Cap CE1D 2027 — Lecteur audio commun
 * MP3 prioritaire, SpeechSynthesis en repli.
 * Transcription déverrouillée après 2 lectures complètes.
 */
window.CE1DAudio = (() => {
  const SCRIPT_URL = document.currentScript?.src || new URL('assets/audio/audio-player.js', document.baseURI).href;
  const PLAYER_DIR_URL = new URL('./', SCRIPT_URL);
  const APP_BASE_URL = new URL('../../', PLAYER_DIR_URL);
  const MANIFEST_URL = new URL('audio-manifest.json', PLAYER_DIR_URL).href;
  const REQUIRED_PLAYS = 2;

  let manifestPromise = null;

  function escapeHtml(value) {
    return String(value ?? '').replace(/[&<>"']/g, char => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;'
    })[char]);
  }

  function loadManifest() {
    if (!manifestPromise) {
      manifestPromise = fetch(MANIFEST_URL, { cache: 'no-cache' })
        .then(response => {
          if (!response.ok) {
            throw new Error(`Manifeste audio inaccessible (${response.status})`);
          }
          return response.json();
        })
        .then(manifest => {
          if (!manifest || !manifest.assets || typeof manifest.assets !== 'object') {
            throw new Error('Structure du manifeste audio invalide');
          }
          return manifest;
        })
        .catch(error => {
          console.error('[CE1DAudio] Chargement du manifeste impossible :', error);
          manifestPromise = null;
          return null;
        });
    }
    return manifestPromise;
  }

  function render(options = {}) {
    const id = String(options.id || '').trim();
    const language = String(options.language || '').toLowerCase();
    const transcript = String(options.transcript || '').trim();
    const directFile = String(options.file || '').trim();

    if (!id || (!transcript && !directFile) || !['fr', 'nl'].includes(language)) {
      return '';
    }

    const title = language === 'fr'
      ? '🎧 Compréhension à l’écoute'
      : '🎧 Compréhension à l’audition';

    const defaultLabel = language === 'fr'
      ? 'Écoute le message.'
      : 'Écoute le message en néerlandais.';

    const transcriptLabel = language === 'fr'
      ? 'Afficher le script'
      : 'Afficher la transcription';

    const description = String(options.label || defaultLabel);

    return `
      <div class="audio-practice"
           data-ce1d-audio-card
           data-audio-id="${escapeHtml(id)}"
           data-language="${language}"
           data-audio-file="${escapeHtml(directFile)}"
           style="border:1px solid var(--line);border-radius:12px;padding:12px;margin:12px 0;background:var(--green2)">
        <strong>${title}</strong>
        <p>${escapeHtml(description)}</p>

        <audio controls hidden preload="none" controlsList="nodownload"
               data-ce1d-player
               style="width:100%;margin:8px 0"></audio>

        <button type="button" class="btn soft"
                data-ce1d-fallback hidden>
          🔊 Écouter avec la voix de l'appareil
        </button>

        <p class="muted" data-ce1d-status aria-live="polite">
          Préparation de l'enregistrement…
        </p>

        ${transcript ? `<button type="button" class="btn soft" data-ce1d-reveal disabled>${transcriptLabel} après 2 écoutes complètes</button><div data-ce1d-transcript hidden><strong>${language === 'fr' ? 'Script :' : 'Transcription :'}</strong><p>${escapeHtml(transcript)}</p></div><small class="muted">Réécoute illimitée. La transcription est disponible après deux écoutes complètes.</small>` : '<small class="muted">Réécoute illimitée.</small>'}
      </div>`;
  }

  function bind(root = document) {
    root.querySelectorAll('[data-ce1d-audio-card]').forEach(card => {
      if (card.dataset.ce1dBound === 'true') return;
      card.dataset.ce1dBound = 'true';
      initializeCard(card).catch(error => {
        console.error('[CE1DAudio] Erreur d’initialisation du lecteur :', error);
        const status = card.querySelector('[data-ce1d-status]');
        if (status) status.textContent = 'Erreur lors de l’initialisation audio. Réessaie ou utilise la lecture vocale.';
        const fallback = card.querySelector('[data-ce1d-fallback]');
        if (fallback) fallback.hidden = false;
      });
    });
  }

  async function initializeCard(card) {
    const id = card.dataset.audioId;
    const language = String(card.dataset.language || '').toLowerCase().split('-')[0];
    const directFile = String(card.dataset.audioFile || '').trim();
    const audio = card.querySelector('[data-ce1d-player]');
    const fallback = card.querySelector('[data-ce1d-fallback]');
    const reveal = card.querySelector('[data-ce1d-reveal]');
    const transcriptPanel = card.querySelector('[data-ce1d-transcript]');
    const status = card.querySelector('[data-ce1d-status]');

    if (!audio || !fallback) return;

    let completedPlays = 0;
    let speechActive = false;
    let audioAttemptActive = false;
    let audioAttemptValid = false;


    function updateCount() {
      if (!reveal) return;
      if (completedPlays >= REQUIRED_PLAYS) {
        reveal.disabled = false;
        status.textContent = 'Deux écoutes complètes effectuées. Transcription disponible.';
      } else {
        reveal.disabled = true;
        status.textContent = `Écoutes complètes : ${completedPlays}/${REQUIRED_PLAYS}.`;
      }
    }

    function registerCompletedPlay() {
      completedPlays += 1;
      updateCount();
    }

    function showFallback(message) {
      audio.hidden = true;
      fallback.hidden = !transcriptPanel;
      status.textContent = message;
    }

    function playSpeech() {
      const text = transcriptPanel?.querySelector('p')?.textContent?.trim() || '';
      if (!text || speechActive) return;

      if (!('speechSynthesis' in window) ||
          !('SpeechSynthesisUtterance' in window)) {
        status.textContent = 'Lecture audio indisponible sur cet appareil.';
        return;
      }

      window.speechSynthesis.cancel();

      const utterance = new SpeechSynthesisUtterance(text);
      utterance.lang = language === 'fr' ? 'fr-FR' : 'nl-NL';
      utterance.rate = language === 'fr' ? 0.92 : 0.88;

      const voices = window.speechSynthesis.getVoices();
      const preferredVoice = language === 'fr'
        ? voices.find(voice => /^fr-BE/i.test(voice.lang)) ||
          voices.find(voice => /^fr(-|_)/i.test(voice.lang))
        : voices.find(voice => /^nl(-|_)/i.test(voice.lang));

      if (preferredVoice) utterance.voice = preferredVoice;

      speechActive = true;
      fallback.disabled = true;
      fallback.textContent = '🔊 Lecture en cours…';
      status.textContent = 'Lecture vocale en cours…';

      utterance.onend = () => {
        speechActive = false;
        fallback.disabled = false;
        fallback.textContent = '🔊 Réécouter le message';
        registerCompletedPlay();
      };

      utterance.onerror = () => {
        speechActive = false;
        fallback.disabled = false;
        fallback.textContent = '🔊 Réessayer la lecture';
        status.textContent = 'La lecture vocale a échoué.';
      };

      window.speechSynthesis.speak(utterance);
    }

    audio.playbackRate = 1;

    audio.addEventListener('play', () => {
      if (audio.playbackRate !== 1) {
        audioAttemptValid = false;
        audio.playbackRate = 1;
      }
      if (!audioAttemptActive ||
          (!audioAttemptValid && audio.currentTime <= 1)) {
        audioAttemptActive = true;
        audioAttemptValid = audio.currentTime <= 1;
      }
    });

    audio.addEventListener('ratechange', () => {
      if (audio.playbackRate !== 1) {
        if (audioAttemptActive) audioAttemptValid = false;
        audio.playbackRate = 1;
      }
    });

    audio.addEventListener('seeking', () => {
      if (audioAttemptActive) audioAttemptValid = false;
    });

    audio.addEventListener('ended', () => {
      const complete = audioAttemptActive &&
        audioAttemptValid &&
        Number.isFinite(audio.duration) &&
        audio.currentTime >= audio.duration - 1;

      audioAttemptActive = false;
      audioAttemptValid = false;

      if (complete) {
        registerCompletedPlay();
      } else {
        status.textContent =
          'Écoute non comptabilisée. Recommence depuis le début sans avancer dans le message.';
      }
    });

    audio.addEventListener('error', () => {
      const code = audio.error?.code;
      console.error('[CE1DAudio] Échec du chargement MP3', {
        id, language, src: audio.currentSrc || audio.src, code
      });
      showFallback('Impossible de charger le MP3. Vérifie la connexion ou réessaie.');
    });

    fallback.addEventListener('click', playSpeech);

    if (reveal && transcriptPanel) reveal.addEventListener('click', () => {
      if (completedPlays < REQUIRED_PLAYS) return;
      transcriptPanel.hidden = !transcriptPanel.hidden;
      reveal.textContent = transcriptPanel.hidden
        ? (language === 'fr' ? 'Afficher le script' : 'Afficher la transcription')
        : 'Masquer la transcription';
    });

    let manifest = null;
    if (!directFile) {
      status.textContent = 'Chargement du manifeste audio…';
      manifest = await loadManifest();
    }
    const asset = manifest?.assets?.[id];
    const file = directFile || String(asset?.file || '').trim();

    if (asset && String(asset.language || '').toLowerCase().split('-')[0] !== language) {
      console.error(`[CE1DAudio] Langue incorrecte pour ${id}.`);
      showFallback('Configuration audio incorrecte. Lecture vocale disponible.');
      return;
    }

    if (!file) {
      showFallback(manifest
        ? 'Aucun MP3 référencé pour cet exercice. Lecture vocale disponible.'
        : 'Le manifeste audio est inaccessible. Lecture vocale disponible.');
      return;
    }

    const markReady = () => {
      audio.hidden = false;
      status.textContent = 'Enregistrement prêt.';
    };
    audio.addEventListener('loadedmetadata', markReady, { once: true });
    audio.addEventListener('canplay', markReady, { once: true });

    // Résout les chemins depuis l'URL effective de l'application,
    // y compris lorsque GitHub Pages sert l'app depuis un sous-chemin.
    audio.src = new URL(file, APP_BASE_URL).href;
    status.textContent = 'Chargement de l’enregistrement…';
    audio.load();
  }

  // Les questions sont injectées dynamiquement dans #activity.
  // L'observateur initialise aussi les lecteurs après chaque nouveau rendu.
  function observe() {
    const start = () => {
      if (!document.body || window.__ce1dAudioObserver) return;
      window.__ce1dAudioObserver = new MutationObserver(() => bind(document));
      window.__ce1dAudioObserver.observe(document.body, {
        childList: true,
        subtree: true
      });
      bind(document);
    };
    if (document.body) start();
    else document.addEventListener('DOMContentLoaded', start, { once: true });
  }

  observe();
  return { render, bind, loadManifest };
})();
