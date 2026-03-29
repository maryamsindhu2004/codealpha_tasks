document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatMessages = document.getElementById('chat-messages');

    // API Endpoint (Change to your actual backend URL if different)
    const API_URL = 'http://127.0.0.1:5000/ask';

    function addMessage(text, isUser = false) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message');
        messageDiv.classList.add(isUser ? 'user-message' : 'bot-message');
        messageDiv.textContent = text;
        chatMessages.appendChild(messageDiv);
        
        // Scroll to bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return messageDiv;
    }

    async function handleChat(e) {
        e.preventDefault();
        const question = userInput.value.trim();
        if (!question) return;

        // Clear input
        userInput.value = '';

        // Add user message
        addMessage(question, true);

        // Add typing indicator
        const typingIndicator = document.createElement('div');
        typingIndicator.classList.add('message', 'bot-message');
        typingIndicator.id = 'typing';
        typingIndicator.innerHTML = '<span class="typing-dot">.</span><span class="typing-dot">.</span><span class="typing-dot">.</span>';
        chatMessages.appendChild(typingIndicator);
        chatMessages.scrollTop = chatMessages.scrollHeight;

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            
            // Remove typing indicator
            const typing = document.getElementById('typing');
            if (typing) typing.remove();

            // Add bot response with a slight delay for realism
            setTimeout(() => {
                addMessage(data.response, false);
            }, 500);

        } catch (error) {
            console.error('Error fetching chat response:', error);
            const typing = document.getElementById('typing');
            if (typing) typing.remove();
            addMessage("I'm having trouble connecting to the server. Please make sure the backend is running.", false);
        }
    }

    chatForm.addEventListener('submit', handleChat);
});

// Style for typing indicator (added dynamically for clean CSS file)
const style = document.createElement('style');
style.innerHTML = `
    .typing-dot {
        display: inline-block;
        animation: typingAnimation 1.4s infinite;
        opacity: 0;
    }
    .typing-dot:nth-child(2) { animation-delay: 0.2s; }
    .typing-dot:nth-child(3) { animation-delay: 0.4s; }

    @keyframes typingAnimation {
        0% { opacity: 0; }
        50% { opacity: 1; }
        100% { opacity: 0; }
    }
`;
document.head.appendChild(style);
