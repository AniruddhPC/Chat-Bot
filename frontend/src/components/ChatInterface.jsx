import React, { useState, useRef, useEffect } from 'react';
import ProductCard from './ProductCard';
import ComparisonModal from './ComparisonModal';
import './ChatInterface.css';

const ChatInterface = () => {
    const [messages, setMessages] = useState([
        { type: 'bot', text: "Hello! I'm your AI shopping assistant. Tell me what you're looking for and your budget." }
    ]);
    const [input, setInput] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const messagesEndRef = useRef(null);

    // Comparison State
    const [selectedProducts, setSelectedProducts] = useState([]);
    const [showComparison, setShowComparison] = useState(false);

    const toggleProductSelection = (product) => {
        if (selectedProducts.find(p => p.id === product.id)) {
            setSelectedProducts(prev => prev.filter(p => p.id !== product.id));
        } else {
            if (selectedProducts.length < 3) {
                setSelectedProducts(prev => [...prev, product]);
            }
        }
    };

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(scrollToBottom, [messages]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!input.trim()) return;

        const userMessage = input;
        setMessages(prev => [...prev, { type: 'user', text: userMessage }]);
        setInput('');
        setIsLoading(true);

        try {
            const response = await fetch('http://localhost:5000/api/recommend', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query: userMessage }),
            });

            const data = await response.json();

            setMessages(prev => [
                ...prev,
                { type: 'bot', text: data.response, products: data.products }
            ]);
        } catch (error) {
            console.error('Error:', error);
            setMessages(prev => [...prev, { type: 'bot', text: "Sorry, I'm having trouble connecting to the server. Please make sure the backend is running." }]);
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="chat-container glass-panel">
            <div className="chat-header">
                <h1>🛍️ AI Shopping Assistant</h1>
            </div>

            <div className="messages-area">
                {messages.map((msg, index) => (
                    <div key={index} className={`message ${msg.type}`}>
                        <div className="message-content">
                            {msg.text && <p>{msg.text}</p>}
                            {msg.products && (
                                <ProductList
                                    products={msg.products}
                                    selectedProducts={selectedProducts}
                                    onToggle={toggleProductSelection}
                                />
                            )}
                        </div>
                    </div>
                ))}
                {isLoading && (
                    <div className="message bot">
                        <div className="typing-indicator">
                            <span></span><span></span><span></span>
                        </div>
                    </div>
                )}
                <div ref={messagesEndRef} />
            </div>

            {/* Comparison Floating Button */}
            {selectedProducts.length > 0 && (
                <div className="comparison-fab-container">
                    <button className="btn btn-compare" onClick={() => setShowComparison(true)}>
                        Compare ({selectedProducts.length})
                    </button>
                    <button className="btn-clear" onClick={() => setSelectedProducts([])}>
                        &times;
                    </button>
                </div>
            )}

            {/* Comparison Modal */}
            {showComparison && (
                <ComparisonModal
                    products={selectedProducts}
                    onClose={() => setShowComparison(false)}
                />
            )}

            <form onSubmit={handleSubmit} className="input-area">
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Describe what you need..."
                    className="input-field"
                    disabled={isLoading}
                />
                <button type="submit" className="btn send-btn" disabled={isLoading}>
                    Send
                </button>
            </form>
        </div>
    );
};

const ProductList = ({ products, selectedProducts, onToggle }) => {
    const [visibleCount, setVisibleCount] = useState(9); // Show 9 initially (3 rows of 3)

    const visibleProducts = products.slice(0, visibleCount);
    const hasMore = visibleCount < products.length;

    const handleShowMore = () => {
        setVisibleCount(prev => prev + 9);
    };

    return (
        <div className="product-list-container">
            <div className="products-grid">
                {visibleProducts.map(product => (
                    <ProductCard
                        key={product.id}
                        product={product}
                        reasons={product.reasons}
                        isSelected={!!selectedProducts.find(p => p.id === product.id)}
                        onToggle={onToggle}
                        selectionDisabled={selectedProducts.length >= 3}
                    />
                ))}
            </div>
            {hasMore && (
                <div className="show-more-container">
                    <button className="btn btn-outline" onClick={handleShowMore}>
                        Show More
                    </button>
                </div>
            )}
        </div>
    );
};

export default ChatInterface;
