import React, { useState, useEffect } from 'react';
import clsx from 'clsx';
import styles from './ChatbotWrapper.module.css'; // We'll create this CSS module later

function ChatbotWrapper({ selectedText }) { // Accept selectedText as a prop
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    if (selectedText) {
      setInput(selectedText);
      setIsOpen(true); // Open chatbot if text is selected
    }
  }, [selectedText]);

  const toggleChatbot = () => {
    setIsOpen(!isOpen);
  };

  const handleInputChange = (event) => {
    setInput(event.target.value);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (!input.trim()) return;

    const userMessage = { text: input, sender: 'user' };
    setMessages((prevMessages) => [...prevMessages, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8000/api/v1/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: input, context: selectedText }), // Pass selectedText as context
      });
      const data = await response.json();
      const botMessage = { text: data.answer, sender: 'bot', sources: data.sources };
      setMessages((prevMessages) => [...prevMessages, botMessage]);
    } catch (error) {
      console.error('Chatbot API error:', error);
      setMessages((prevMessages) => [...prevMessages, { text: 'Sorry, something went wrong.', sender: 'bot' }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <>
      <button className={styles.chatbotToggleButton} onClick={toggleChatbot}>
        {isOpen ? 'Close Chat' : 'Ask AI'}
      </button>

      {isOpen && (
        <div className={styles.chatbotContainer}>
          <div className={styles.chatbotHeader}>
            <h3>AI Textbook Chatbot</h3>
            <button onClick={toggleChatbot}>&times;</button>
          </div>
          <div className={styles.chatbotMessages}>
            {messages.length === 0 && <p className={styles.welcomeMessage}>Ask me anything about the textbook!</p>}
            {messages.map((msg, index) => (
              <div key={index} className={clsx(styles.message, styles[msg.sender])}>
                <p>{msg.text}</p>
                {msg.sender === 'bot' && msg.sources && msg.sources.length > 0 && (
                  <div className={styles.sources}>
                    <strong>Sources:</strong> {msg.sources.join(', ')}
                  </div>
                )}
              </div>
            ))}
            {isLoading && <div className={styles.loadingMessage}>Thinking...</div>}
          </div>
          <form className={styles.chatbotInputForm} onSubmit={handleSubmit}>
            <input
              type="text"
              value={input}
              onChange={handleInputChange}
              placeholder="Type your question..."
              disabled={isLoading}
            />
            <button type="submit" disabled={isLoading}>Send</button>
          </form>
        </div>
      )}
    </>
  );
}

export default ChatbotWrapper;
