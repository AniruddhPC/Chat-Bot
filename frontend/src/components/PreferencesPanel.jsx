import React from 'react';
import './PreferencesPanel.css';

const CATEGORIES = ['Electronics', 'Wearables', 'Audio', 'Accessories', 'Home', 'Sports', 'Phones', 'Laptops', 'Cameras', 'Kitchen', 'Fashion', 'Beauty', 'Books', 'Gaming'];
const USAGE_TYPES = ['Fitness', 'Daily Use', 'Casual', 'Gaming', 'Professional', 'Travel', 'Work', 'Entertainment', 'Outdoor', 'Study', 'Health'];

const PreferencesPanel = ({ preferences, onPreferencesChange, disabled }) => {
    const toggleCategory = (category) => {
        if (disabled) return;
        const current = preferences.categories || [];
        const updated = current.includes(category)
            ? current.filter(c => c !== category)
            : [...current, category];
        onPreferencesChange({ ...preferences, categories: updated });
    };

    const toggleUsage = (usage) => {
        if (disabled) return;
        const current = preferences.usageTypes || [];
        const updated = current.includes(usage)
            ? current.filter(u => u !== usage)
            : [...current, usage];
        onPreferencesChange({ ...preferences, usageTypes: updated });
    };

    const handleBudgetChange = (field, value) => {
        if (disabled) return;
        const numValue = parseInt(value) || 0;
        onPreferencesChange({ ...preferences, [field]: numValue });
    };

    const handleBrandChange = (e) => {
        if (disabled) return;
        onPreferencesChange({ ...preferences, brands: e.target.value });
    };

    const handleReset = () => {
        if (disabled) return;
        onPreferencesChange({
            categories: [],
            usageTypes: [],
            minBudget: 0,
            maxBudget: 200000,
            brands: ''
        });
    };

    return (
        <div className={`preferences-panel ${disabled ? 'disabled' : ''}`}>
            {disabled && (
                <div className="disabled-notice">
                    Preferences auto-loaded from purchase history
                </div>
            )}
            {/* Categories */}
            <div className="preference-section">
                <label className="section-label">Categories</label>
                <div className="chips-container">
                    {CATEGORIES.map(category => (
                        <button
                            key={category}
                            className={`chip ${preferences.categories?.includes(category) ? 'selected' : ''}`}
                            onClick={() => toggleCategory(category)}
                        >
                            {category}
                        </button>
                    ))}
                </div>
            </div>

            {/* Usage Types */}
            <div className="preference-section">
                <label className="section-label">Usage Type</label>
                <div className="chips-container">
                    {USAGE_TYPES.map(usage => (
                        <button
                            key={usage}
                            className={`chip ${preferences.usageTypes?.includes(usage) ? 'selected' : ''}`}
                            onClick={() => toggleUsage(usage)}
                        >
                            {usage}
                        </button>
                    ))}
                </div>
            </div>

            {/* Budget Range */}
            <div className="preference-section">
                <label className="section-label">Budget Range (₹)</label>
                <div className="budget-container">
                    <div className="budget-inputs">
                        <div className="budget-input-group">
                            <span className="budget-label">Min</span>
                            <input
                                type="number"
                                className="budget-input"
                                value={preferences.minBudget || 0}
                                onChange={(e) => handleBudgetChange('minBudget', e.target.value)}
                                min="0"
                                max={preferences.maxBudget || 200000}
                            />
                        </div>
                        <span className="budget-separator">—</span>
                        <div className="budget-input-group">
                            <span className="budget-label">Max</span>
                            <input
                                type="number"
                                className="budget-input"
                                value={preferences.maxBudget || 200000}
                                onChange={(e) => handleBudgetChange('maxBudget', e.target.value)}
                                min={preferences.minBudget || 0}
                                max="500000"
                            />
                        </div>
                    </div>
                    <input
                        type="range"
                        className="budget-slider"
                        min="0"
                        max="200000"
                        step="1000"
                        value={preferences.maxBudget || 200000}
                        onChange={(e) => handleBudgetChange('maxBudget', e.target.value)}
                    />
                </div>
            </div>

            {/* Brand Preference */}
            <div className="preference-section">
                <label className="section-label">Preferred Brands (optional)</label>
                <input
                    type="text"
                    className="input-field brand-input"
                    placeholder="e.g., Apple, Samsung..."
                    value={preferences.brands || ''}
                    onChange={handleBrandChange}
                />
            </div>

            {/* Actions */}
            <div className="preferences-actions">
                <button className="btn-reset" onClick={handleReset}>
                    Reset All
                </button>
            </div>
        </div>
    );
};

export default PreferencesPanel;
