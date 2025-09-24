// QuoteSlate Frontend JavaScript
class QuoteSlateApp {
    constructor() {
        this.apiBaseUrl = 'http://localhost:8003'; // Базовый URL API
        this.currentSection = 'quotes';
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.setupNavigation();
        this.loadInitialData();
    }

    loadInitialData() {
        // Загружаем авторов и теги для страницы цитат при инициализации
        this.loadAuthorsForSelection();
        this.loadTagsForSelection();
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('[data-section]').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const section = e.target.getAttribute('data-section');
                this.showSection(section);
            });
        });

        // Quotes section
        document.getElementById('getQuotesBtn').addEventListener('click', () => {
            this.getRandomQuotes();
        });

        document.getElementById('clearFiltersBtn').addEventListener('click', () => {
            this.clearFilters();
        });

        // Authors section
        document.getElementById('getAuthorsBtn').addEventListener('click', () => {
            this.getAuthors();
        });

        // Tags section
        document.getElementById('getTagsBtn').addEventListener('click', () => {
            this.getTags();
        });

        // Health section
        document.getElementById('checkHealthBtn').addEventListener('click', () => {
            this.checkHealth();
        });

        // Enter key support for filters
        ['countInput', 'minLengthInput', 'maxLengthInput'].forEach(id => {
            document.getElementById(id).addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.getRandomQuotes();
                }
            });
        });
    }

    setupNavigation() {
        // Set active navigation item
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
                e.target.classList.add('active');
            });
        });
    }

    showSection(sectionName) {
        // Hide all sections
        document.querySelectorAll('.section').forEach(section => {
            section.classList.add('d-none');
        });

        // Show selected section
        document.getElementById(`${sectionName}Section`).classList.remove('d-none');
        this.currentSection = sectionName;

        // Update navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
        });
        document.querySelector(`[data-section="${sectionName}"]`).classList.add('active');
    }

    showLoading() {
        document.getElementById('loadingSpinner').classList.remove('d-none');
    }

    hideLoading() {
        document.getElementById('loadingSpinner').classList.add('d-none');
    }

    showError(message) {
        const errorAlert = document.getElementById('errorAlert');
        const errorMessage = document.getElementById('errorMessage');
        errorMessage.textContent = message;
        errorAlert.classList.remove('d-none');
        
        // Auto hide after 5 seconds
        setTimeout(() => {
            errorAlert.classList.add('d-none');
        }, 5000);
    }

    showSuccess(message) {
        const successAlert = document.getElementById('successAlert');
        const successMessage = document.getElementById('successMessage');
        successMessage.textContent = message;
        successAlert.classList.remove('d-none');
        
        // Auto hide after 3 seconds
        setTimeout(() => {
            successAlert.classList.add('d-none');
        }, 3000);
    }

    hideAlerts() {
        document.getElementById('errorAlert').classList.add('d-none');
        document.getElementById('successAlert').classList.add('d-none');
    }

    async makeApiRequest(endpoint, options = {}) {
        try {
            this.hideAlerts();
            this.showLoading();

            const response = await fetch(`${this.apiBaseUrl}${endpoint}`, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            });

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({}));
                throw new Error(errorData.message || `HTTP ${response.status}: ${response.statusText}`);
            }

            const data = await response.json();
            this.hideLoading();
            return data;

        } catch (error) {
            this.hideLoading();
            this.showError(`Ошибка: ${error.message}`);
            throw error;
        }
    }

    // Quotes functionality
    async getRandomQuotes() {
        try {
            const params = new URLSearchParams();
            
            const count = document.getElementById('countInput').value;
            const minLength = document.getElementById('minLengthInput').value;
            const maxLength = document.getElementById('maxLengthInput').value;
            
            // Получаем выбранных авторов из чекбоксов
            const selectedAuthors = this.getSelectedAuthors();
            // Получаем выбранные теги из чекбоксов
            const selectedTags = this.getSelectedTags();

            if (count) params.append('count', count);
            if (minLength) params.append('minLength', minLength);
            if (maxLength) params.append('maxLength', maxLength);
            if (selectedAuthors.length > 0) params.append('authors', selectedAuthors.join(','));
            if (selectedTags.length > 0) params.append('tags', selectedTags.join(','));

            const quotes = await this.makeApiRequest(`/api/quotes/random?${params.toString()}`);
            this.displayQuotes(quotes);
            
            let message = `Получено ${quotes.length} цитат`;
            if (selectedAuthors.length > 0) message += ` (авторы: ${selectedAuthors.join(', ')})`;
            if (selectedTags.length > 0) message += ` (теги: ${selectedTags.join(', ')})`;
            this.showSuccess(message);

        } catch (error) {
            console.error('Error fetching quotes:', error);
        }
    }

    displayQuotes(quotes) {
        const resultsContainer = document.getElementById('quotesResults');
        
        if (quotes.length === 0) {
            resultsContainer.innerHTML = `
                <div class="col-12">
                    <div class="alert alert-info text-center">
                        <i class="bi bi-info-circle"></i>
                        Цитаты не найдены по заданным критериям
                    </div>
                </div>
            `;
            return;
        }

        resultsContainer.innerHTML = quotes.map(quote => `
            <div class="col-12 mb-4">
                <div class="quote-card-full-width fade-in">
                    <div class="quote-text-full">${this.escapeHtml(quote.quote)}</div>
                    <div class="quote-author-full">— ${this.escapeHtml(quote.author)}</div>
                    <div class="quote-meta-full">
                        <div class="quote-tags-full">
                            ${quote.tags.map(tag => `<span class="quote-tag-full">${this.escapeHtml(tag)}</span>`).join('')}
                        </div>
                    </div>
                </div>
            </div>
        `).join('');
    }

    clearFilters() {
        document.getElementById('countInput').value = '10';
        document.getElementById('minLengthInput').value = '10';
        document.getElementById('maxLengthInput').value = '';
        document.getElementById('quotesResults').innerHTML = '';
        
        // Очищаем выбор авторов и тегов
        this.clearAuthorSelection();
        this.clearTagSelection();
        
        this.hideAlerts();
    }

    // Authors functionality
    async getAuthors() {
        try {
            const authors = await this.makeApiRequest('/api/authors');
            // normalize backend dict {name: count} -> array of objects
            const authorsArr = Array.isArray(authors)
                ? authors
                : Object.entries(authors).map(([name, count]) => ({ name, quote_count: count }));

            this.displayAuthors(authorsArr);
            this.showSuccess(`Загружено ${authorsArr.length} авторов`);

        } catch (error) {
            console.error('Error fetching authors:', error);
        }
    }

    displayAuthors(authors) {
        const resultsContainer = document.getElementById('authorsResults');
        
        if (!authors || authors.length === 0) {
            resultsContainer.innerHTML = `
                <div class="col-12">
                    <div class="alert alert-info text-center">
                        <i class="bi bi-info-circle"></i>
                        Авторы не найдены
                    </div>
                </div>
            `;
            return;
        }

        const normalized = authors.map(a => typeof a === 'string' ? ({ name: a, quote_count: 0 }) : a);
        
        // Сортируем авторов по количеству цитат (убывание)
        normalized.sort((a, b) => (b.quote_count ?? 0) - (a.quote_count ?? 0));

        // Создаем список с выбором
        resultsContainer.innerHTML = `
            <div class="col-12">
                <div class="card">
                    <div class="card-header">
                        <h6 class="mb-0">
                            <i class="bi bi-list-ul me-2"></i>
                            Список авторов (${normalized.length})
                        </h6>
                    </div>
                    <div class="card-body">
                        <div class="row">
                            <div class="col-md-8">
                                <div class="list-group list-group-flush">
                                    ${normalized.map((author, index) => `
                                        <div class="list-group-item d-flex justify-content-between align-items-center">
                                            <div class="author-item">
                                                <input type="checkbox" 
                                                       class="form-check-input me-2" 
                                                       id="author${index}" 
                                                       value="${this.escapeHtml(author.name)}"
                                                       onchange="app.toggleAuthorSelection()">
                                                <label for="author${index}" class="form-check-label">
                                                    <i class="bi bi-person-circle me-2"></i>
                                                    <strong>${this.escapeHtml(author.name)}</strong>
                                                </label>
                                            </div>
                                            <div class="author-stats">
                                                <span class="badge bg-primary">${author.quote_count ?? 0} цитат</span>
                                            </div>
                                        </div>
                                    `).join('')}
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="sticky-top" style="top: 1rem;">
                                    <h6><i class="bi bi-gear me-2"></i>Действия</h6>
                                    <div class="d-grid gap-2">
                                        <button class="btn btn-primary" 
                                                id="showSelectedAuthorsBtn" 
                                                onclick="app.showSelectedAuthors()"
                                                disabled>
                                            <i class="bi bi-search me-1"></i>
                                            Показать выбранных авторов
                                        </button>
                                        <button class="btn btn-outline-secondary" 
                                                onclick="app.selectAllAuthors()">
                                            <i class="bi bi-check-all me-1"></i>
                                            Выбрать всех
                                        </button>
                                        <button class="btn btn-outline-secondary" 
                                                onclick="app.clearAuthorSelection()">
                                            <i class="bi bi-x-circle me-1"></i>
                                            Очистить выбор
                                        </button>
                                    </div>
                                    <div class="mt-3">
                                        <small class="text-muted">
                                            <i class="bi bi-info-circle me-1"></i>
                                            Выберите авторов для фильтрации цитат
                                        </small>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    // Tags functionality
    async getTags() {
        try {
            const tags = await this.makeApiRequest('/api/tags');
            // normalize array<string> -> array<{name, quote_count|null}>
            const tagsArr = Array.isArray(tags)
                ? tags.map(t => (typeof t === 'string' ? ({ name: t, quote_count: null }) : t))
                : Object.entries(tags).map(([name, count]) => ({ name, quote_count: count }));

            this.displayTags(tagsArr);
            this.showSuccess(`Загружено ${tagsArr.length} тегов`);

        } catch (error) {
            console.error('Error fetching tags:', error);
        }
    }

    displayTags(tags) {
        const resultsContainer = document.getElementById('tagsResults');
        
        if (!tags || tags.length === 0) {
            resultsContainer.innerHTML = `
                <div class="col-12">
                    <div class="alert alert-info text-center">
                        <i class="bi bi-info-circle"></i>
                        Теги не найдены
                    </div>
                </div>
            `;
            return;
        }

        // Сортируем теги по алфавиту
        tags.sort((a, b) => a.name.localeCompare(b.name));

        // Создаем список с выбором
        resultsContainer.innerHTML = `
            <div class="col-12">
                <div class="card">
                    <div class="card-header">
                        <h6 class="mb-0">
                            <i class="bi bi-tags me-2"></i>
                            Список тегов (${tags.length})
                        </h6>
                    </div>
                    <div class="card-body">
                        <div class="row">
                            <div class="col-md-8">
                                <div class="list-group list-group-flush">
                                    ${tags.map((tag, index) => `
                                        <div class="list-group-item d-flex justify-content-between align-items-center">
                                            <div class="tag-item">
                                                <input type="checkbox" 
                                                       class="form-check-input me-2" 
                                                       id="tag${index}" 
                                                       value="${this.escapeHtml(tag.name)}"
                                                       onchange="app.toggleTagSelection()">
                                                <label for="tag${index}" class="form-check-label">
                                                    <i class="bi bi-hash me-2"></i>
                                                    <strong>${this.escapeHtml(tag.name)}</strong>
                                                </label>
                                            </div>
                                            <div class="tag-stats">
                                                <span class="badge bg-success">${tag.quote_count ?? 0} цитат</span>
                                            </div>
                                        </div>
                                    `).join('')}
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="sticky-top" style="top: 1rem;">
                                    <h6><i class="bi bi-gear me-2"></i>Действия</h6>
                                    <div class="d-grid gap-2">
                                        <button class="btn btn-success" 
                                                id="showSelectedTagsBtn" 
                                                onclick="app.showSelectedTags()"
                                                disabled>
                                            <i class="bi bi-search me-1"></i>
                                            Показать выбранные теги
                                        </button>
                                        <button class="btn btn-outline-secondary" 
                                                onclick="app.selectAllTags()">
                                            <i class="bi bi-check-all me-1"></i>
                                            Выбрать все
                                        </button>
                                        <button class="btn btn-outline-secondary" 
                                                onclick="app.clearTagSelection()">
                                            <i class="bi bi-x-circle me-1"></i>
                                            Очистить выбор
                                        </button>
                                    </div>
                                    <div class="mt-3">
                                        <small class="text-muted">
                                            <i class="bi bi-info-circle me-1"></i>
                                            Выберите теги для фильтрации цитат
                                        </small>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    filterByTag(tagName) {
        // Switch to quotes section and set tag filter
        this.showSection('quotes');
        document.getElementById('tagsInput').value = tagName;
        this.getRandomQuotes();
    }

    // Tag selection functions
    toggleTagSelection() {
        const selectedTags = this.getSelectedTags();
        const showBtn = document.getElementById('showSelectedTagsBtn');
        
        if (selectedTags.length > 0) {
            showBtn.disabled = false;
            showBtn.textContent = `Показать выбранные теги (${selectedTags.length})`;
        } else {
            showBtn.disabled = true;
            showBtn.textContent = 'Показать выбранные теги';
        }
    }

    getSelectedTags() {
        const checkboxes = document.querySelectorAll('input[type="checkbox"][id^="tagSelect"]:checked');
        return Array.from(checkboxes).map(cb => cb.value);
    }

    showSelectedTags() {
        const selectedTags = this.getSelectedTags();
        if (selectedTags.length === 0) return;
        
        // Switch to quotes section and set tag filter
        this.showSection('quotes');
        document.getElementById('tagsInput').value = selectedTags.join(', ');
        this.getRandomQuotes();
    }

    selectAllTags() {
        const checkboxes = document.querySelectorAll('input[type="checkbox"][id^="tagSelect"]');
        checkboxes.forEach(cb => cb.checked = true);
        this.toggleTagSelection();
    }

    clearTagSelection() {
        const checkboxes = document.querySelectorAll('input[type="checkbox"][id^="tagSelect"]');
        checkboxes.forEach(cb => cb.checked = false);
        this.toggleTagSelection();
    }

    filterByAuthor(authorName) {
        // Switch to quotes section and set author filter
        this.showSection('quotes');
        document.getElementById('authorsInput').value = authorName;
        this.getRandomQuotes();
    }

    // Author selection functions
    toggleAuthorSelection() {
        const selectedAuthors = this.getSelectedAuthors();
        const showBtn = document.getElementById('showSelectedAuthorsBtn');
        
        if (selectedAuthors.length > 0) {
            showBtn.disabled = false;
            showBtn.textContent = `Показать выбранных авторов (${selectedAuthors.length})`;
        } else {
            showBtn.disabled = true;
            showBtn.textContent = 'Показать выбранных авторов';
        }
    }

    getSelectedAuthors() {
        const checkboxes = document.querySelectorAll('input[type="checkbox"][id^="authorSelect"]:checked');
        return Array.from(checkboxes).map(cb => cb.value);
    }

    showSelectedAuthors() {
        const selectedAuthors = this.getSelectedAuthors();
        if (selectedAuthors.length === 0) return;
        
        // Switch to quotes section and set author filter
        this.showSection('quotes');
        document.getElementById('authorsInput').value = selectedAuthors.join(', ');
        this.getRandomQuotes();
    }

    selectAllAuthors() {
        const checkboxes = document.querySelectorAll('input[type="checkbox"][id^="authorSelect"]');
        checkboxes.forEach(cb => cb.checked = true);
        this.toggleAuthorSelection();
    }

    clearAuthorSelection() {
        const checkboxes = document.querySelectorAll('input[type="checkbox"][id^="authorSelect"]');
        checkboxes.forEach(cb => cb.checked = false);
        this.toggleAuthorSelection();
    }

    // Health functionality
    async checkHealth() {
        try {
            const health = await this.makeApiRequest('/health');
            this.displayHealth(health);
            this.showSuccess('Статус API проверен');

        } catch (error) {
            console.error('Error checking health:', error);
        }
    }

    displayHealth(health) {
        const resultsContainer = document.getElementById('healthResults');
        
        const statusClass = health.status === 'healthy' ? 'status-healthy' : 'status-unhealthy';
        const statusIcon = health.status === 'healthy' ? 'bi-check-circle-fill' : 'bi-x-circle-fill';
        
        resultsContainer.innerHTML = `
            <div class="col-12">
                <div class="health-card fade-in">
                    <div class="health-status ${statusClass}">
                        <i class="bi ${statusIcon}"></i>
                    </div>
                    <h4>Статус: ${this.escapeHtml(health.status)}</h4>
                    <div class="health-info">
                        <p><strong>Версия:</strong> ${this.escapeHtml(health.version)}</p>
                        <p><strong>Окружение:</strong> ${this.escapeHtml(health.environment)}</p>
                        <p><strong>Время проверки:</strong> ${new Date().toLocaleString('ru-RU')}</p>
                    </div>
                </div>
            </div>
        `;
    }

    // Utility functions
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // Load authors for selection list on main page
    async loadAuthorsForSelection() {
        try {
            const authors = await this.makeApiRequest('/api/authors');
            const authorsArr = Array.isArray(authors)
                ? authors
                : Object.entries(authors).map(([name, count]) => ({ name, quote_count: count }));

            this.displayAuthorsForSelection(authorsArr);
        } catch (error) {
            console.error('Error loading authors for selection:', error);
            document.getElementById('authorsList').innerHTML = `
                <div class="text-center text-danger">
                    <i class="bi bi-exclamation-triangle"></i> Ошибка загрузки авторов
                </div>
            `;
        }
    }

    displayAuthorsForSelection(authors) {
        const resultsContainer = document.getElementById('authorsList');
        
        if (!authors || authors.length === 0) {
            resultsContainer.innerHTML = `
                <div class="text-center text-muted p-3">
                    <i class="bi bi-info-circle"></i> Авторы не найдены
                </div>
            `;
            return;
        }

        const normalized = authors.map(a => typeof a === 'string' ? ({ name: a, quote_count: 0 }) : a);
        normalized.sort((a, b) => (b.quote_count ?? 0) - (a.quote_count ?? 0));

        resultsContainer.innerHTML = `
            <div class="list-group list-group-flush">
                ${normalized.map((author, index) => `
                    <div class="list-group-item d-flex justify-content-between align-items-center">
                        <div class="author-item">
                            <input type="checkbox" 
                                   class="form-check-input me-2" 
                                   id="authorSelect${index}" 
                                   value="${this.escapeHtml(author.name)}"
                                   onchange="app.toggleAuthorSelection()">
                            <label for="authorSelect${index}" class="form-check-label">
                                <i class="bi bi-person-circle me-2"></i>
                                <strong>${this.escapeHtml(author.name)}</strong>
                            </label>
                        </div>
                        <div class="author-stats">
                            <span class="badge bg-primary">${author.quote_count ?? 0} цитат</span>
                        </div>
                    </div>
                `).join('')}
            </div>
        `;
    }

    // Load tags for selection list on main page
    async loadTagsForSelection() {
        try {
            const tags = await this.makeApiRequest('/api/tags');
            const tagsArr = Array.isArray(tags)
                ? tags.map(t => (typeof t === 'string' ? ({ name: t, quote_count: null }) : t))
                : Object.entries(tags).map(([name, count]) => ({ name, quote_count: count }));

            this.displayTagsForSelection(tagsArr);
        } catch (error) {
            console.error('Error loading tags for selection:', error);
            document.getElementById('tagsList').innerHTML = `
                <div class="text-center text-danger">
                    <i class="bi bi-exclamation-triangle"></i> Ошибка загрузки тегов
                </div>
            `;
        }
    }

    displayTagsForSelection(tags) {
        const resultsContainer = document.getElementById('tagsList');
        
        if (!tags || tags.length === 0) {
            resultsContainer.innerHTML = `
                <div class="text-center text-muted p-3">
                    <i class="bi bi-info-circle"></i> Теги не найдены
                </div>
            `;
            return;
        }

        tags.sort((a, b) => a.name.localeCompare(b.name));

        resultsContainer.innerHTML = `
            <div class="list-group list-group-flush">
                ${tags.map((tag, index) => `
                    <div class="list-group-item d-flex justify-content-between align-items-center">
                        <div class="tag-item">
                            <input type="checkbox" 
                                   class="form-check-input me-2" 
                                   id="tagSelect${index}" 
                                   value="${this.escapeHtml(tag.name)}"
                                   onchange="app.toggleTagSelection()">
                            <label for="tagSelect${index}" class="form-check-label">
                                <i class="bi bi-hash me-2"></i>
                                <strong>${this.escapeHtml(tag.name)}</strong>
                            </label>
                        </div>
                        <div class="tag-stats">
                            <span class="badge bg-success">${tag.quote_count ?? 0} цитат</span>
                        </div>
                    </div>
                `).join('')}
            </div>
        `;
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.app = new QuoteSlateApp();
});

// Add some utility functions for global access
window.QuoteSlateUtils = {
    formatDate: (date) => {
        return new Date(date).toLocaleString('ru-RU');
    },
    
    truncateText: (text, maxLength = 100) => {
        if (text.length <= maxLength) return text;
        return text.substring(0, maxLength) + '...';
    },
    
    copyToClipboard: async (text) => {
        try {
            await navigator.clipboard.writeText(text);
            return true;
        } catch (err) {
            console.error('Failed to copy text: ', err);
            return false;
        }
    }
};
