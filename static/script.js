const inputMessage = document.getElementById("inputMessage");
const sendBtn = document.getElementById("sendBtn");
const chatbox = document.getElementById("chatbox");

function appendMessage(text, sender) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message", sender);

    const textBubble = document.createElement("span");
    textBubble.classList.add("text-bubble");
    textBubble.textContent = text;
    msgDiv.appendChild(textBubble);

    chatbox.appendChild(msgDiv);
    chatbox.scrollTop = chatbox.scrollHeight;
}

window.addEventListener("DOMContentLoaded", () => {
    appendMessage("Hey there! I'm Bishal Bot. How can I help you today?", "bot");
});

async function sendMessage() {
    const message = inputMessage.value.trim();
    if (!message) return;

    appendMessage(message, "user");
    inputMessage.value = "";
    sendBtn.disabled = true;

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message }),
        });

        if (!response.ok) throw new Error("Network error");

        const data = await response.json();
        appendMessage(data.reply, "bot");

    } catch (error) {
        appendMessage("Oops! Can't reach the server right now.", "bot");
    } finally {
        sendBtn.disabled = false;
        inputMessage.focus();
    }
}

sendBtn.addEventListener("click", sendMessage);
inputMessage.addEventListener("keypress", function (e) {
    if (e.key === "Enter") sendMessage();
});