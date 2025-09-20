# Create the HTML file for the Controllable Summarizer
html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Controllable Summarizer - Domain-Specific Text Processing</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <div class="container">
        <!-- Header Section -->
        <header class="header">
            <div class="header-content">
                <h1 class="title">
                    <i class="fas fa-brain"></i>
                    Controllable Summarizer
                </h1>
                <p class="subtitle">Domain-Specific Text Processing with AI-Powered Control</p>
                <div class="sdg-badges">
                    <span class="sdg-badge sdg-3" title="SDG 3: Good Health and Well-being">
                        <i class="fas fa-heartbeat"></i> SDG 3
                    </span>
                    <span class="sdg-badge sdg-16" title="SDG 16: Peace, Justice, and Strong Institutions">
                        <i class="fas fa-balance-scale"></i> SDG 16
                    </span>
                </div>
            </div>
        </header>

        <main class="main-content">
            <!-- Domain Selection -->
            <section class="section">
                <div class="section-header">
                    <h2><i class="fas fa-cog"></i> Domain Configuration</h2>
                    <p>Select your domain for optimized summarization</p>
                </div>
                <div class="domain-selector">
                    <div class="domain-option active" data-domain="healthcare">
                        <i class="fas fa-user-md"></i>
                        <h3>Healthcare</h3>
                        <p>Medical reports, research papers, patient summaries</p>
                    </div>
                    <div class="domain-option" data-domain="legal">
                        <i class="fas fa-gavel"></i>
                        <h3>Legal</h3>
                        <p>Contracts, case studies, regulatory documents</p>
                    </div>
                    <div class="domain-option" data-domain="technical">
                        <i class="fas fa-microchip"></i>
                        <h3>Technical</h3>
                        <p>Research papers, technical documentation, specifications</p>
                    </div>
                    <div class="domain-option" data-domain="business">
                        <i class="fas fa-chart-line"></i>
                        <h3>Business</h3>
                        <p>Reports, proposals, market analysis</p>
                    </div>
                </div>
            </section>

            <!-- Input Section -->
            <section class="section">
                <div class="section-header">
                    <h2><i class="fas fa-file-alt"></i> Input Text</h2>
                    <p>Paste or type your text for summarization</p>
                </div>
                <div class="input-container">
                    <textarea id="inputText" class="input-text" 
                              placeholder="Enter your text here for summarization..." 
                              rows="10"></textarea>
                    <div class="input-stats">
                        <span id="charCount">0 characters</span>
                        <span id="wordCount">0 words</span>
                    </div>
                </div>
            </section>

            <!-- Control Specifications -->
            <section class="section">
                <div class="section-header">
                    <h2><i class="fas fa-sliders-h"></i> Control Specifications</h2>
                    <p>Define constraints for your summary</p>
                </div>
                <div class="controls-grid">
                    <div class="control-group">
                        <label for="summaryLength">Summary Length</label>
                        <div class="length-controls">
                            <input type="range" id="lengthSlider" min="50" max="500" value="150">
                            <input type="number" id="summaryLength" min="50" max="500" value="150">
                            <span>words</span>
                        </div>
                    </div>
                    
                    <div class="control-group">
                        <label for="keyTerms">Key Terms (Required)</label>
                        <input type="text" id="keyTerms" placeholder="term1, term2, term3..." 
                               class="control-input">
                        <small>Comma-separated terms that must appear in the summary</small>
                    </div>

                    <div class="control-group">
                        <label for="toneStyle">Tone & Style</label>
                        <select id="toneStyle" class="control-select">
                            <option value="professional">Professional</option>
                            <option value="academic">Academic</option>
                            <option value="casual">Casual</option>
                            <option value="technical">Technical</option>
                            <option value="formal">Formal</option>
                        </select>
                    </div>

                    <div class="control-group">
                        <label for="focusAreas">Focus Areas</label>
                        <input type="text" id="focusAreas" placeholder="methodology, results, conclusions..." 
                               class="control-input">
                        <small>Areas to emphasize in the summary</small>
                    </div>
                </div>

                <div class="advanced-controls">
                    <details class="advanced-toggle">
                        <summary><i class="fas fa-chevron-right"></i> Advanced Options</summary>
                        <div class="advanced-options">
                            <div class="control-group">
                                <label class="checkbox-label">
                                    <input type="checkbox" id="preserveQuotes">
                                    <span class="checkmark"></span>
                                    Preserve important quotes
                                </label>
                            </div>
                            <div class="control-group">
                                <label class="checkbox-label">
                                    <input type="checkbox" id="includeStats">
                                    <span class="checkmark"></span>
                                    Include statistical data
                                </label>
                            </div>
                            <div class="control-group">
                                <label for="excludeTerms">Exclude Terms</label>
                                <input type="text" id="excludeTerms" placeholder="term1, term2..." 
                                       class="control-input">
                            </div>
                        </div>
                    </details>
                </div>
            </section>

            <!-- Action Buttons -->
            <section class="action-section">
                <button id="summarizeBtn" class="btn btn-primary">
                    <i class="fas fa-magic"></i>
                    Generate Summary
                </button>
                <button id="validateBtn" class="btn btn-secondary">
                    <i class="fas fa-check-circle"></i>
                    Validate Constraints
                </button>
                <button id="clearBtn" class="btn btn-outline">
                    <i class="fas fa-trash-alt"></i>
                    Clear All
                </button>
            </section>

            <!-- Results Section -->
            <section class="section results-section" id="resultsSection" style="display: none;">
                <div class="section-header">
                    <h2><i class="fas fa-clipboard-list"></i> Generated Summary</h2>
                    <div class="result-actions">
                        <button id="copyBtn" class="btn btn-small btn-outline">
                            <i class="fas fa-copy"></i> Copy
                        </button>
                        <button id="exportBtn" class="btn btn-small btn-outline">
                            <i class="fas fa-download"></i> Export
                        </button>
                    </div>
                </div>
                
                <div class="results-container">
                    <div class="summary-output">
                        <div id="summaryResult" class="summary-text"></div>
                        <div class="summary-stats">
                            <span id="summaryWordCount">0 words</span>
                            <span id="summaryCharCount">0 characters</span>
                            <span id="readingTime">0 min read</span>
                        </div>
                    </div>

                    <!-- Constraint Validation -->
                    <div class="validation-panel">
                        <h3><i class="fas fa-shield-alt"></i> Constraint Validation</h3>
                        <div id="validationResults" class="validation-results"></div>
                    </div>

                    <!-- Explainability Mapping -->
                    <div class="explainability-panel">
                        <h3><i class="fas fa-search"></i> Explainability Mapping</h3>
                        <p class="panel-description">Click on highlighted sections to see source mapping</p>
                        <div id="explainabilityMap" class="explainability-content"></div>
                    </div>

                    <!-- Tone Analysis -->
                    <div class="tone-analysis-panel">
                        <h3><i class="fas fa-chart-pie"></i> Tone Analysis</h3>
                        <div id="toneAnalysisResult" class="tone-analysis-content">
                            <div class="loading-spinner">
                                <i class="fas fa-spinner fa-spin"></i>
                                <span>Analyzing tone...</span>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <!-- Progress Indicator -->
            <div id="progressIndicator" class="progress-indicator" style="display: none;">
                <div class="progress-bar">
                    <div class="progress-fill"></div>
                </div>
                <div class="progress-text">Processing your request...</div>
            </div>
        </main>

        <!-- Footer -->
        <footer class="footer">
            <div class="footer-content">
                <p>&copy; 2025 Controllable Summarizer. Built for SDG 3 & 16 Impact.</p>
                <div class="footer-links">
                    <a href="#"><i class="fas fa-question-circle"></i> Help</a>
                    <a href="#"><i class="fas fa-cog"></i> Settings</a>
                    <a href="#"><i class="fas fa-info-circle"></i> About</a>
                </div>
            </div>
        </footer>
    </div>

    <!-- Modal for detailed results -->
    <div id="detailModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3 id="modalTitle">Detailed Analysis</h3>
                <span class="close">&times;</span>
            </div>
            <div id="modalBody" class="modal-body"></div>
        </div>
    </div>

    <script src="script.js"></script>
</body>
</html>'''

# Write HTML file
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ index.html created successfully")