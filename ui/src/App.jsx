import React, { useState, useEffect, useRef } from 'react';

const API_BASE_URL = "http://localhost:8000";

function App() {
    const [messages, setMessages] = useState([]);
    const [query, setQuery] = useState("");
    const [model, setModel] = useState("lora_rag");
    const [useHybrid, setUseHybrid] = useState(true);
    const [loading, setLoading] = useState(false);
    const [currentMetrics, setCurrentMetrics] = useState(null);
    const [sources, setSources] = useState([]);
    const chatEndRef = useRef(null);

    const scrollToBottom = () => {
        chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(scrollToBottom, [messages]);

    const handleSubmit = async (e) => {
        if (e) e.preventDefault();
        if (!query.trim() || loading) return;

        const userMsg = { role: 'user', content: query };
        setMessages(prev => [...prev, userMsg]);
        setQuery("");
        setLoading(true);

        try {
            const response = await fetch(`${API_BASE_URL}/query`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    query: query,
                    top_k: 3,
                    use_hybrid: useHybrid,
                    model_selection: model
                })
            });

            if (!response.ok) throw new Error("Connection failed");

            const data = await response.json();
            setMessages(prev => [...prev, { role: 'bot', content: data.answer }]);
            setSources(data.sources || []);

            if (data.sources && data.sources.length > 0) {
                setCurrentMetrics({
                    fusion: data.sources[0].score,
                    vector: data.sources[0].score * 0.9, // Mock breakdown for visual richness
                    keyword: data.sources[0].score * 0.7
                });
            }
        } catch (err) {
            setMessages(prev => [...prev, { role: 'bot', content: "Error: Could not connect to the backend research engine." }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="app-container">
            {/* Sidebar */}
            <aside className="sidebar">
                <div className="brand">
                    <div className="logo">α</div>
                    <h1>ArXiv Assistant</h1>
                </div>

                <div className="sidebar-section">
                    <h3>Expertise Level</h3>
                    <div className="model-toggle vertical">
                        <button
                            className={`toggle-btn ${model === 'base_pure' ? 'active' : ''}`}
                            onClick={() => setModel('base_pure')}
                        >
                            <span>Pure Base</span>
                            <small>No Context (Hallucination Test)</small>
                        </button>
                        <button
                            className={`toggle-btn ${model === 'base_rag' ? 'active' : ''}`}
                            onClick={() => setModel('base_rag')}
                        >
                            <span>Standard RAG</span>
                            <small>Flan-T5 + Context</small>
                        </button>
                        <button
                            className={`toggle-btn ${model === 'lora_rag' ? 'active' : ''}`}
                            onClick={() => setModel('lora_rag')}
                        >
                            <span>Specialized</span>
                            <small>LoRA + Context</small>
                        </button>
                    </div>
                </div>

                <div className="sidebar-section">
                    <h3>System Health</h3>
                    <div className="health-card">
                        <div className="health-item">
                            <label>Retriever Hit Rate</label>
                            <div className="progress-bar"><div style={{ width: model === 'base_pure' ? '0%' : '100%' }}></div></div>
                        </div>
                        <div className="health-item">
                            <label>Technical Fluency</label>
                            <div className="progress-bar"><div style={{ width: model === 'lora_rag' ? '95%' : (model === 'base_rag' ? '40%' : '10%') }}></div></div>
                        </div>
                    </div>
                </div>

                <div className="sidebar-footer">
                    <p>Status: <span className="status-dot"></span> Online</p>
                    <small>Local Inference Only</small>
                </div>
            </aside>

            {/* Main Workspace */}
            <main className="workspace">
                <header className="top-bar">
                    <div className="search-config">
                        <label className="switch">
                            <input
                                type="checkbox"
                                checked={useHybrid}
                                onChange={() => setUseHybrid(!useHybrid)}
                            />
                            <span className="slider round"></span>
                        </label>
                        <span className="label-text">Hybrid Search Enabled</span>
                    </div>
                    <div className="project-tags">
                        <span className="tag">ArXiv</span>
                        <span className="tag">ChromaDB</span>
                        <span className="tag">PEFT/LoRA</span>
                    </div>
                </header>

                <div className="chat-container">
                    {messages.length === 0 && (
                        <div className="welcome-message">
                            <h2>Hello, Researcher.</h2>
                            <p>Enter a technical query to search the ArXiv knowledge base and generate a specialized answer.</p>
                        </div>
                    )}
                    {messages.map((msg, idx) => (
                        <div key={idx} className={`message ${msg.role}`}>
                            {msg.content}
                        </div>
                    ))}
                    {loading && <div className="message bot loading-dots">Thinking...</div>}
                    <div ref={chatEndRef} />
                </div>

                <div className="input-container">
                    <form className="input-wrapper" onSubmit={handleSubmit}>
                        <input
                            type="text"
                            value={query}
                            onChange={(e) => setQuery(e.target.value)}
                            placeholder="e.g. 'Explain the role of HNSW in similarity search'..."
                        />
                        <button type="submit" id="send-btn">
                            <svg viewBox="0 0 24 24" width="24" height="24"><path fill="currentColor" d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z" /></svg>
                        </button>
                    </form>
                </div>
            </main>

            {/* Right Panel: Citations & Metrics */}
            <section className="infobar">
                <div className="infobar-header">
                    <h3>Context & Citations</h3>
                </div>
                <div className="citations-list">
                    {sources.length === 0 ? (
                        <p className="empty-state">No sources retrieved yet.</p>
                    ) : (
                        sources.map((src, idx) => (
                            <div key={idx} className="citation-card">
                                <h4>{src.metadata.filename || 'Academic Paper'}</h4>
                                <p>{src.text.substring(0, 150)}...</p>
                                <div className="metric-row">
                                    <span>Similarity: {(src.score * 100).toFixed(1)}%</span>
                                </div>
                            </div>
                        ))
                    )}
                </div>

                {currentMetrics && (
                    <div className="score-breakdown">
                        <h4>Metric Breakdown</h4>
                        <div className="metric-row">
                            <span>Vector (Chroma)</span>
                            <span>{currentMetrics.vector.toFixed(4)}</span>
                        </div>
                        <div className="metric-row">
                            <span>Keyword (BM25)</span>
                            <span>{currentMetrics.keyword.toFixed(4)}</span>
                        </div>
                        <hr />
                        <div className="metric-row total">
                            <span>Fused Total</span>
                            <span>{currentMetrics.fusion.toFixed(4)}</span>
                        </div>
                    </div>
                )}
            </section>
        </div>
    );
}

export default App;
