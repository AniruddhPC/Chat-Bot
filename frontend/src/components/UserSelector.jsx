import React from 'react';
import './UserSelector.css';

const UserSelector = ({ users, selectedUser, onUserSelect, loading }) => {
    return (
        <div className="user-selector">
            <label className="section-label">Select Customer</label>
            <select
                className="user-dropdown"
                value={selectedUser?.id || ''}
                onChange={(e) => {
                    const userId = e.target.value;
                    if (userId === '') {
                        onUserSelect(null);
                    } else {
                        const user = users.find(u => u.id === userId);
                        onUserSelect(user);
                    }
                }}
                disabled={loading}
            >
                <option value="">Guest (Manual Preferences)</option>
                {users.map(user => (
                    <option key={user.id} value={user.id}>
                        {user.name} ({user.order_count} orders)
                    </option>
                ))}
            </select>

            {selectedUser && (
                <div className="user-info">
                    <div className="user-info-row">
                        <span className="info-label">Top Categories:</span>
                        <span className="info-value">
                            {selectedUser.top_categories?.join(', ') || 'N/A'}
                        </span>
                    </div>
                    <div className="user-info-row">
                        <span className="info-label">Avg. Order:</span>
                        <span className="info-value">
                            ₹{selectedUser.avg_order_value?.toLocaleString() || 'N/A'}
                        </span>
                    </div>
                </div>
            )}

            {!selectedUser && (
                <p className="user-hint">
                    Select a customer to auto-load their preferences, or use manual settings below.
                </p>
            )}
        </div>
    );
};

export default UserSelector;
