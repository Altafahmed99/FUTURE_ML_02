// Configuration for Frontend-Backend Connection
const CONFIG = {
    // Development
    development: {
        apiUrl: 'http://127.0.0.1:8000'
    },
    
    // Production (update with your actual domain)
    production: {
        apiUrl: 'https://api.yourdomain.com'
    },
    
    // Get current environment (auto-detect or manually set)
    currentEnv: function() {
        if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
            return 'development';
        }
        return 'production';
    },
    
    // Get API URL
    getApiUrl: function() {
        return this[this.currentEnv()].apiUrl;
    }
};
