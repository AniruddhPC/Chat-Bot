import React from 'react';
import './ComparisonModal.css';

const ComparisonModal = ({ products, onClose }) => {
    if (!products || products.length === 0) return null;

    return (
        <div className="modal-overlay" onClick={onClose}>
            <div className="modal-content" onClick={e => e.stopPropagation()}>
                <div className="modal-header">
                    <h2>Compare Products</h2>
                    <button className="close-btn" onClick={onClose}>&times;</button>
                </div>

                <table className="comparison-table">
                    <tbody>
                        <tr>
                            <th>Product</th>
                            {products.map(p => (
                                <td key={p.id}>
                                    <div className="comp-product-header">
                                        {p.image && <img src={p.image} alt={p.name} className="comp-product-image" />}
                                        <span className="comp-product-name">{p.name}</span>
                                    </div>
                                </td>
                            ))}
                        </tr>
                        <tr>
                            <th>Price</th>
                            {products.map(p => (
                                <td key={p.id} className="comp-product-price">
                                    {typeof p.price === 'number' ? `Rs. ${p.price}` : p.price}
                                </td>
                            ))}
                        </tr>
                        <tr>
                            <th>Merchant</th>
                            {products.map(p => (
                                <td key={p.id}>{p.source || 'N/A'}</td>
                            ))}
                        </tr>
                        <tr>
                            <th>Rating</th>
                            {products.map(p => (
                                <td key={p.id}>
                                    {p.rating ? (
                                        <>
                                            ⭐ {p.rating}
                                            <br />
                                            <small className="reviews">({p.reviews} reviews)</small>
                                        </>
                                    ) : '-'}
                                </td>
                            ))}
                        </tr>
                        <tr>
                            <th>Link</th>
                            {products.map(p => (
                                <td key={p.id}>
                                    <a href={p.link} target="_blank" rel="noopener noreferrer" className="btn buy-btn" style={{ padding: '0.5rem' }}>
                                        Buy Now
                                    </a>
                                </td>
                            ))}
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default ComparisonModal;
