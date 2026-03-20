// ---------------- IMAGE PREVIEW ----------------
function previewImage() {
    const fileInput = document.querySelector("input[name='image']");
    const preview = document.getElementById("preview");

    const file = fileInput.files[0];

    if (file) {
        const reader = new FileReader();

        reader.onload = function (e) {
            preview.src = e.target.result;
            preview.style.display = "block";
        };

        reader.readAsDataURL(file);
    }
}

// ---------------- IMAGE OPTION TOGGLE ----------------
function toggleImageUpload() {
    const uploadOption = document.getElementById("withImage");
    const fileInput = document.querySelector("input[name='image']");
    const preview = document.getElementById("preview");

    if (uploadOption.checked) {
        fileInput.style.display = "block";
    } else {
        fileInput.value = "";
        fileInput.style.display = "none";
        preview.style.display = "none";
    }
}

// Run on page load
window.onload = function () {
    toggleImageUpload();
};

// ---------------- CHATBOT ----------------
async function sendMessage() {
    let input = document.getElementById("chatInput");
    let chatBox = document.getElementById("chatBox");

    let message = input.value.trim();

    if (message === "") return;

    // Show user message
    chatBox.innerHTML += `<p><b>You:</b> ${message}</p>`;

    // Send to Flask backend
    let response = await fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    });

    let data = await response.json();

    // Show bot reply
    chatBox.innerHTML += `<p><b>Bot:</b> ${data.reply}</p>`;

    // Auto scroll
    chatBox.scrollTop = chatBox.scrollHeight;

    input.value = "";
}