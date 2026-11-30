
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SamajhSetu - Understand Together</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    padding: 20px;
    font-family: Arial, sans-serif;
    background: #eef4ff;
    color: #172554;
}

.container {
    max-width: 750px;
    margin: 20px auto;
    padding: 25px;
    background: white;
    border-radius: 18px;
    box-shadow: 0 5px 25px #0001;
}

header { text-align: center; }

.logo {
    font-size: 42px;
}

h1 {
    color: #2563eb;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748b;
}

.section {
    margin-top: 22px;
}

label {
    display: block;
    font-weight: bold;
    margin-bottom: 8px;
}

select, textarea, input {
    width: 100%;
    padding: 13px;
    border: 1px solid #cbd5e1;
    border-radius: 9px;
    font-size: 16px;
    margin-bottom: 10px;
}

textarea {
    min-height: 110px;
    resize: vertical;
}

button {
    border: 0;
    border-radius: 9px;
    padding: 13px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
    margin: 5px 3px 5px 0;
}

.primary {
    background: #2563eb;
    color: white;
    width: 100%;
}

.secondary {
    background: #dbeafe;
    color: #1e40af;
}

button:hover { opacity: 0.88; }

.result {
    background: #eff6ff;
    padding: 16px;
    border-radius: 12px;
    margin-top: 12px;
    line-height: 1.7;
    white-space: pre-wrap;
}

.step {
    background: white;
    border-left: 4px solid #2563eb;
    padding: 10px;
    margin: 9px 0;
    border-radius: 5px;
}

.hidden { display: none; }

.note {
    font-size: 13px;
    color: #64748b;
    line-height: 1.5;
}

footer {
    text-align: center;
    margin-top: 25px;
    color: #64748b;
    font-size: 13px;
}

@media(max-width: 500px) {
    body { padding: 8px; }
    .container { padding: 17px; }
}
</style>
</head>

<body>
<div class="container">

<header>
    <div class="logo">🌉</div>
    <h1>SamajhSetu</h1>
    <p class="subtitle">AI That Makes Sure You Understand</p>
    <p>Understand important instructions in your own language.</p>
</header>

<div class="section">
    <label for="language">Choose your language</label>
    <select id="language" onchange="changeSpeechLanguage()">
        <option value="mr-IN">मराठी (Marathi)</option>
        <option value="hi-IN">हिंदी (Hindi)</option>
        <option value="en-IN">English</option>
    </select>
</div>

<div class="section">
    <label for="instruction">What instruction did you receive?</label>
    <textarea id="instruction"
    placeholder="Type an instruction here or use the microphone..."></textarea>

    <button class="secondary" onclick="startVoice()">
        🎙️ Speak Instruction
    </button>

    <button class="secondary" onclick="stopVoice()">
        Stop Listening
    </button>

    <p class="note" id="voiceStatus">
        You can type or speak your instruction.
    </p>

    <button class="primary" onclick="explainInstruction()">
        Explain in Simple Steps
    </button>
</div>

<div id="explanationArea" class="section hidden">
    <h3>📘 Your instruction in simple steps</h3>
    <div id="steps" class="result"></div>

    <button class="secondary" onclick="speakResult()">
        🔊 Listen to Explanation
    </button>

    <button class="secondary" onclick="makeChecklist()">
        ☑ Create My Checklist
    </button>
</div>

<div id="checklistArea" class="section hidden">
    <h3>☑ My Action Checklist</h3>
    <div id="checklist" class="result"></div>
</div>

<div id="understandArea" class="section hidden">
    <h3>💡 Understand Check</h3>
    <p>Tell us what you understood from the instruction.</p>

    <textarea id="understood"
    placeholder="Write or speak what you understood..."></textarea>

    <button class="secondary" onclick="startUnderstandingVoice()">
        🎙️ Speak Your Answer
    </button>

    <button class="primary" onclick="checkUnderstanding()">
        Check My Understanding
    </button>

    <div id="feedback" class="result hidden"></div>
</div>

<div class="section">
    <p class="note">
        Important: This prototype organizes the instruction you provide.
        It does not verify official, medical or legal instructions.
        Always confirm important details with the original source.
    </p>
</div>

<footer>
    SamajhSetu | Making instructions easier to understand
</footer>

</div>

<script>
let recognition = null;
let currentSteps = [];
let currentSpeechText = "";

function getLanguage() {
    return document.getElementById("language").value;
}

function changeSpeechLanguage() {
    document.getElementById("voiceStatus").innerText =
        "Language selected. You can now use the microphone.";
}

function startVoice() {
    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        document.getElementById("voiceStatus").innerText =
            "Speech recognition is not supported in this browser. Please type instead.";
        return;
    }

    recognition = new SpeechRecognition();
    recognition.lang = getLanguage();
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onstart = function() {
        document.getElementById("voiceStatus").innerText =
            "Listening... Please speak clearly.";
    };

    recognition.onresult = function(event) {
        const spokenText = event.results[0][0].transcript;
        document.getElementById("instruction").value = spokenText;
        document.getElementById("voiceStatus").innerText =
            "Voice captured. Please check the text for mistakes.";
    };

    recognition.onerror = function() {
        document.getElementById("voiceStatus").innerText =
            "Could not capture voice. Please try again or type.";
    };

    recognition.onend = function() {
        if (document.getElementById("voiceStatus").innerText.includes("Listening")) {
            document.getElementById("voiceStatus").innerText =
                "Listening stopped.";
        }
    };

    recognition.start();
}

function stopVoice() {
    if (recognition) {
        recognition.stop();
        document.getElementById("voiceStatus").innerText =
            "Voice recording stopped.";
    }
}

function splitInstruction(text) {
    return text
        .split(/[.!?।\\n]+/)
        .map(part => part.trim())
        .filter(part => part.length > 0);
}

function explainInstruction() {
    const text = document.getElementById("instruction").value.trim();

    if (!text) {
        alert("Please enter or speak an instruction first.");
        return;
    }

    currentSteps = splitInstruction(text);

    if (currentSteps.length === 0) {
        alert("Please enter a readable instruction.");
        return;
    }

    const stepsBox = document.getElementById("steps");
    stepsBox.innerHTML = "";

    currentSteps.forEach((step, index) => {
        const item = document.createElement("div");
        item.className = "step";
        item.innerText = "Step " + (index + 1) + ": " + step;
        stepsBox.appendChild(item);
    });

    currentSpeechText = currentSteps.join(". ");

    document.getElementById("explanationArea").classList.remove("hidden");
    document.getElementById("understandArea").classList.remove("hidden");
    document.getElementById("checklistArea").classList.add("hidden");
    document.getElementById("feedback").classList.add("hidden");
}

function speakResult() {
    if (!("speechSynthesis" in window)) {
        alert("Text-to-speech is not supported in this browser.");
        return;
    }

    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(currentSpeechText);
    speech.lang = getLanguage();
    speech.rate = 0.9;

    window.speechSynthesis.speak(speech);
}

function makeChecklist() {
    const checklistBox = document.getElementById("checklist");
    checklistBox.innerHTML = "";

    currentSteps.forEach((step, index) => {
        const label = document.createElement("label");
        label.style.fontWeight = "normal";

        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.style.width = "auto";
        checkbox.style.marginRight = "10px";

        label.appendChild(checkbox);
        label.appendChild(
            document.createTextNode("Step " + (index + 1) + ": " + step)
        );

        checklistBox.appendChild(label);
    });

    document.getElementById("checklistArea").classList.remove("hidden");
}

function startUnderstandingVoice() {
    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Voice recognition is not supported. Please type your answer.");
        return;
    }

    const answerRecognition = new SpeechRecognition();
    answerRecognition.lang = getLanguage();
    answerRecognition.continuous = false;

    answerRecognition.onstart = function() {
        document.getElementById("feedback").innerText =
            "Listening to your answer...";
        document.getElementById("feedback").classList.remove("hidden");
    };

    answerRecognition.onresult = function(event) {
        document.getElementById("understood").value =
            event.results[0][0].transcript;
        document.getElementById("feedback").classList.add("hidden");
    };

    answerRecognition.onerror = function() {
        alert("Could not capture your answer. Please try again.");
    };

    answerRecognition.start();
}

function getKeywords(text) {
    const commonWords = [
        "the", "and", "for", "you", "are", "this", "that",
        "from", "with", "please", "your", "have", "करा",
        "आहे", "आणि", "मध्ये", "तुम्ही", "कृपया", "का",
        "है", "और", "को", "के", "की", "में", "से"
    ];

    return text.toLowerCase()
        .replace(/[.,!?।:;()]/g, " ")
        .split(/\s+/)
        .filter(word => word.length > 2 && !commonWords.includes(word));
}

function checkUnderstanding() {
    const answer = document.getElementById("understood").value.trim();
    const feedback = document.getElementById("feedback");

    if (!answer) {
        alert("Please tell us what you understood.");
        return;
    }

    const originalWords = new Set(getKeywords(currentSpeechText));
    const answerWords = new Set(getKeywords(answer));

    const matched = [...originalWords].filter(word =>
        answerWords.has(word)
    );

    const missing = [...originalWords].filter(word =>
        !answerWords.has(word)
    );

    feedback.classList.remove("hidden");

    if (missing.length === 0 && matched.length > 0) {
        feedback.innerText =
            "You repeated the main words found in the instruction. " +
            "Please still check every detail with the original source.";
    } else {
        feedback.innerText =
            "Some words from the original instruction were not found in your answer. " +
            "Please review the original instruction and try again. " +
            "\\nWords found: " + (matched.join(", ") || "None") +
            "\\nWords not found: " + (missing.join(", ") || "None");
    }

    feedback.innerText +=
        "\\n\\nThis is a basic word comparison, not an AI understanding score.";
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
