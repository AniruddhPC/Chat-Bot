import React from 'react';
import './ProductCard.css'; // We'll create this for specific component styles if needed, or just use inline/global

const ProductCard = ({ product, reasons, isSelected, onToggle, selectionDisabled }) => {
  return (
    <div className={`product-card glass-panel ${isSelected ? 'selected' : ''}`}>
      <div className="card-selection">
        <label className="checkbox-container">
          <input
            type="checkbox"
            checked={isSelected || false}
            onChange={() => onToggle(product)}
            disabled={!isSelected && selectionDisabled}
          />
          <span className="checkmark"></span>
          <span className="checkbox-label">Compare</span>
        </label>
      </div>
      {product.image && (
        <div className="product-image-container">
          <img src={product.image} alt={product.name} className="product-image" />
        </div>
      )}
      <div className="product-header">
        <h3 className="product-title">{product.name}</h3>
        <span className="product-price">
          {typeof product.price === 'number' ? `Rs. ${product.price}` : product.price}
        </span>
      </div>
      {/* Description removed as per request */}

      <div className="product-meta">
        {product.source && (
          <div className="product-source">
            <span className="label">Sold by:</span> {product.source}
          </div>
        )}
        {product.rating && (
          <div className="product-rating">
            <span className="stars">⭐ {product.rating}</span>
            {product.reviews && <span className="reviews">({product.reviews} reviews)</span>}
          </div>
        )}
      </div>

      <div className="product-reasons">
        <h4>Why we picked this:</h4>
        <ul>
          {reasons.map((reason, index) => (
            <li key={index}>✨ {reason}</li>
          ))}
        </ul>
      </div>

      <button
        className="btn buy-btn"
        onClick={() => window.open(product.link, '_blank')}
        disabled={!product.link}
        title={product.link ? "Click to buy" : "No link available"}
      >
        Buy Now
      </button>
    </div>
  );
};

export default ProductCard;
