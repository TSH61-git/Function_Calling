import React, { useState } from 'react';

function App() {
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState([]);

  const sendMessage = async () => {
    const newMessages = [...messages, { role: 'user', text: input }];
    setMessages(newMessages);
    
    const res = await fetch('http://localhost:8000/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: input })
    });
    const data = await res.json();
    
    setMessages([...newMessages, { role: 'bot', text: data.reply }]);
    setInput('');
  };

  return (
    <div style={{ padding: '20px', maxWidth: '500px', margin: 'auto' }}>
      <h2>ניהול משימות חכם 📝</h2>
      <div style={{ border: '1px solid #ccc', height: '300px', overflowY: 'scroll', marginBottom: '10px', padding: '10px' }}>
        {messages.map((m, i) => (
          <p key={i}><strong>{m.role === 'user' ? 'את/ה' : 'הסוכן'}:</strong> {m.text}</p>
        ))}
      </div>
      <input value={input} onChange={(e) => setInput(e.target.value)} style={{ width: '80%' }} />
      <button onClick={sendMessage}>שלח</button>
    </div>
  );
}

export default App;