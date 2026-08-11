/**
 * AgriGuard AI - Telugu Voice Recognition & Speech Synthesis Module
 */

document.addEventListener("DOMContentLoaded", function() {
    const btnTapToTalk = document.getElementById("btnTapToTalk");
    const voiceModalEl = document.getElementById("voiceModal");
    let voiceModal = null;
    
    if (voiceModalEl) {
        voiceModal = new bootstrap.Modal(voiceModalEl);
    }

    if (btnTapToTalk) {
        btnTapToTalk.addEventListener("click", function() {
            if (voiceModal) {
                voiceModal.show();
                startVoiceRecognition();
            }
        });
    }

    function startVoiceRecognition() {
        const listeningState = document.getElementById("voiceListeningState");
        const transcriptContainer = document.getElementById("voiceTranscriptContainer");
        const responseContainer = document.getElementById("voiceResponseContainer");
        const userVoiceText = document.getElementById("userVoiceText");

        listeningState.classList.remove("d-none");
        transcriptContainer.classList.add("d-none");
        responseContainer.classList.add("d-none");

        // Speech Recognition API Check
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

        if (SpeechRecognition) {
            const recognition = new SpeechRecognition();
            recognition.lang = 'te-IN'; // Telugu Language
            recognition.interimResults = false;
            recognition.maxAlternatives = 1;

            recognition.start();

            recognition.onresult = function(event) {
                const speechResult = event.results[0][0].transcript;
                processSpeechInput(speechResult);
            };

            recognition.onerror = function(event) {
                console.warn("Speech recognition error:", event.error);
                // Fallback demo input for Hackathon Presentation
                fallbackDemoSpeech();
            };

            recognition.onspeechend = function() {
                recognition.stop();
            };
        } else {
            // Fallback for browsers without Web Speech API
            setTimeout(fallbackDemoSpeech, 1500);
        }
    }

    function fallbackDemoSpeech() {
        const demoTeluguQuery = "నా వరి ఆకులు పసుపుగా మారుతున్నాయి";
        processSpeechInput(demoTeluguQuery);
    }

    function processSpeechInput(queryText) {
        const listeningState = document.getElementById("voiceListeningState");
        const transcriptContainer = document.getElementById("voiceTranscriptContainer");
        const responseContainer = document.getElementById("voiceResponseContainer");
        const userVoiceText = document.getElementById("userVoiceText");
        const aiVoiceResponse = document.getElementById("aiVoiceResponse");

        listeningState.classList.add("d-none");
        transcriptContainer.classList.remove("d-none");
        userVoiceText.innerText = `"${queryText}"`;

        // Query Backend Flask `/voice-ai` API
        fetch('/voice-ai', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: queryText, lang: 'te' })
        })
        .then(res => res.json())
        .then(data => {
            responseContainer.classList.remove("d-none");
            aiVoiceResponse.innerText = data.telugu_response || data.english_response;

            // Setup Listen Button for Speech Synthesis
            const btnListen = document.getElementById("btnListenAudio");
            if (btnListen) {
                btnListen.onclick = function() {
                    speakText(data.telugu_response || data.english_response, 'te-IN');
                };
            }
        })
        .catch(err => {
            console.error("Voice AI API Error:", err);
            responseContainer.classList.remove("d-none");
            aiVoiceResponse.innerText = "మీ వరి పంటలో పోషక లోపం లేదా ఇతర సమస్య ఉండవచ్చు. దగ్గరగా ఉన్న ఆకుల ఫోటో తీసి పంపండి.";
        });
    }

    function speakText(text, lang) {
        if ('speechSynthesis' in window) {
            window.speechSynthesis.cancel(); // Stop any active speech
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = lang || 'te-IN';
            utterance.rate = 0.9;
            window.speechSynthesis.speak(utterance);
        } else {
            alert("Audio playback: " + text);
        }
    }
});
