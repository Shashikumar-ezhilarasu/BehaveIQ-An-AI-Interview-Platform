"""
Predefined Question Bank for AI-Powered HR Interviews
Contains technical and behavioral questions for 5 engineering roles.
Each question includes expected answer points for AI evaluation.
"""
from typing import Dict, List
from enum import Enum


class QuestionType(str, Enum):
    """Question type enumeration."""
    TECHNICAL = "TECHNICAL"
    BEHAVIORAL = "BEHAVIORAL"


class Role(str, Enum):
    """Available interview roles."""
    BACKEND_ENGINEER = "backend_engineer"
    FRONTEND_ENGINEER = "frontend_engineer"
    FULLSTACK_ENGINEER = "fullstack_engineer"
    DATA_SCIENTIST = "data_scientist"
    ML_ENGINEER = "ml_engineer"


# Question Bank Structure
QUESTION_BANK: Dict[str, List[Dict]] = {
    
    # ==================== BACKEND ENGINEER ====================
    "backend_engineer": [
        # Technical Questions (10)
        {
            "question_id": 1,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the difference between REST and GraphQL APIs. When would you choose one over the other?",
            "expected_points": [
                "REST uses multiple endpoints, GraphQL uses single endpoint",
                "GraphQL allows clients to request specific fields",
                "REST is simpler for CRUD operations",
                "GraphQL reduces over-fetching and under-fetching",
                "REST is better for caching, GraphQL for complex data requirements"
            ]
        },
        {
            "question_id": 2,
            "type": QuestionType.TECHNICAL,
            "question": "How would you design a scalable microservices architecture for an e-commerce platform?",
            "expected_points": [
                "Separate services for user, product, order, payment",
                "Use message queues for async communication",
                "Implement API gateway for routing",
                "Use service discovery and load balancing",
                "Database per service pattern",
                "Implement circuit breakers for fault tolerance"
            ]
        },
        {
            "question_id": 3,
            "type": QuestionType.TECHNICAL,
            "question": "What is database indexing and how does it improve query performance?",
            "expected_points": [
                "Index is a data structure that improves search speed",
                "B-tree or hash-based structures",
                "Reduces full table scans",
                "Trade-off: faster reads, slower writes",
                "Choose indexed columns based on query patterns"
            ]
        },
        {
            "question_id": 4,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the CAP theorem and its implications for distributed systems.",
            "expected_points": [
                "CAP: Consistency, Availability, Partition tolerance",
                "Can only guarantee 2 out of 3",
                "Network partitions are inevitable",
                "Choose CP (consistency) or AP (availability)",
                "Examples: MongoDB (CP), Cassandra (AP)"
            ]
        },
        {
            "question_id": 5,
            "type": QuestionType.TECHNICAL,
            "question": "How do you handle authentication and authorization in a backend API?",
            "expected_points": [
                "Use JWT or OAuth2 tokens",
                "Separate authentication (who you are) from authorization (what you can do)",
                "Implement role-based access control (RBAC)",
                "Secure token storage and transmission",
                "Token expiration and refresh mechanisms"
            ]
        },
        {
            "question_id": 6,
            "type": QuestionType.TECHNICAL,
            "question": "What strategies would you use to optimize database queries in a high-traffic application?",
            "expected_points": [
                "Use proper indexing",
                "Query optimization and EXPLAIN analysis",
                "Connection pooling",
                "Caching frequently accessed data (Redis)",
                "Database replication for read scaling",
                "Denormalization where appropriate"
            ]
        },
        {
            "question_id": 7,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the concept of eventual consistency and where it's applicable.",
            "expected_points": [
                "Data becomes consistent over time, not immediately",
                "Used in distributed systems for availability",
                "Acceptable for non-critical data (likes, views)",
                "Not suitable for financial transactions",
                "Examples: social media feeds, recommendation systems"
            ]
        },
        {
            "question_id": 8,
            "type": QuestionType.TECHNICAL,
            "question": "How would you implement rate limiting in an API to prevent abuse?",
            "expected_points": [
                "Token bucket or sliding window algorithm",
                "Use Redis for distributed rate limiting",
                "Return 429 Too Many Requests status",
                "Different limits for different user tiers",
                "Include rate limit headers in response"
            ]
        },
        {
            "question_id": 9,
            "type": QuestionType.TECHNICAL,
            "question": "What is the N+1 query problem and how do you solve it?",
            "expected_points": [
                "Occurs when fetching related data in loops",
                "Results in excessive database queries",
                "Solution: use eager loading or JOIN queries",
                "ORM-specific solutions (select_related, prefetch_related)",
                "Can cause severe performance issues"
            ]
        },
        {
            "question_id": 10,
            "type": QuestionType.TECHNICAL,
            "question": "Describe your approach to handling errors and logging in production systems.",
            "expected_points": [
                "Structured logging with levels (DEBUG, INFO, ERROR)",
                "Centralized logging system (ELK, Datadog)",
                "Error tracking tools (Sentry)",
                "Include context: user_id, request_id, timestamp",
                "Alert on critical errors",
                "Never log sensitive data (passwords, tokens)"
            ]
        },
        
        # Behavioral Questions (5)
        {
            "question_id": 11,
            "type": QuestionType.BEHAVIORAL,
            "question": "Tell me about a time when you had to debug a critical production issue under pressure.",
            "expected_points": [
                "Clear problem description",
                "Systematic debugging approach",
                "Communication with stakeholders",
                "Root cause analysis",
                "Preventive measures implemented",
                "Lessons learned"
            ]
        },
        {
            "question_id": 12,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe a situation where you had to make a trade-off between code quality and delivery speed.",
            "expected_points": [
                "Context and constraints",
                "Options considered",
                "Decision rationale",
                "Communication with team/management",
                "Technical debt management",
                "Outcome and learnings"
            ]
        },
        {
            "question_id": 13,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you stay updated with new technologies and best practices in backend development?",
            "expected_points": [
                "Reading technical blogs and documentation",
                "Following industry leaders",
                "Participating in communities",
                "Hands-on experimentation",
                "Attending conferences or webinars",
                "Contributing to open source"
            ]
        },
        {
            "question_id": 14,
            "type": QuestionType.BEHAVIORAL,
            "question": "Tell me about a time when you disagreed with a technical decision made by your team.",
            "expected_points": [
                "Clear explanation of disagreement",
                "Evidence-based arguments",
                "Respectful communication",
                "Willingness to compromise",
                "Team alignment",
                "Final outcome"
            ]
        },
        {
            "question_id": 15,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe your experience mentoring junior developers or conducting code reviews.",
            "expected_points": [
                "Constructive feedback approach",
                "Teaching methodology",
                "Patience and empathy",
                "Knowledge sharing practices",
                "Impact on team growth",
                "Personal growth from mentoring"
            ]
        }
    ],
    
    # ==================== FRONTEND ENGINEER ====================
    "frontend_engineer": [
        # Technical Questions (10)
        {
            "question_id": 1,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the Virtual DOM and how React uses it to optimize rendering.",
            "expected_points": [
                "Virtual DOM is in-memory representation of real DOM",
                "React compares virtual DOM trees (diffing)",
                "Only updates changed elements in real DOM",
                "Batches multiple updates for efficiency",
                "Reconciliation algorithm"
            ]
        },
        {
            "question_id": 2,
            "type": QuestionType.TECHNICAL,
            "question": "What are the key differences between CSS Grid and Flexbox? When would you use each?",
            "expected_points": [
                "Grid is 2D (rows and columns), Flexbox is 1D",
                "Grid for overall page layout",
                "Flexbox for component-level layouts",
                "Grid has explicit placement, Flexbox is content-based",
                "Can be used together"
            ]
        },
        {
            "question_id": 3,
            "type": QuestionType.TECHNICAL,
            "question": "How do you optimize the performance of a React application?",
            "expected_points": [
                "Code splitting and lazy loading",
                "Memoization (React.memo, useMemo, useCallback)",
                "Virtualization for long lists",
                "Optimize bundle size",
                "Use production builds",
                "Avoid unnecessary re-renders"
            ]
        },
        {
            "question_id": 4,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the concept of state management in modern frontend applications.",
            "expected_points": [
                "Local vs global state",
                "State management libraries (Redux, Zustand, Context)",
                "Unidirectional data flow",
                "Immutability principles",
                "When to lift state up",
                "Server state vs client state"
            ]
        },
        {
            "question_id": 5,
            "type": QuestionType.TECHNICAL,
            "question": "What is Cross-Site Scripting (XSS) and how do you prevent it in frontend applications?",
            "expected_points": [
                "XSS allows injection of malicious scripts",
                "Sanitize user input",
                "Use framework protections (React escapes by default)",
                "Content Security Policy (CSP)",
                "Avoid dangerouslySetInnerHTML",
                "Validate and encode output"
            ]
        },
        {
            "question_id": 6,
            "type": QuestionType.TECHNICAL,
            "question": "How would you implement responsive design for a complex web application?",
            "expected_points": [
                "Mobile-first approach",
                "CSS media queries",
                "Flexible grid systems",
                "Responsive images and assets",
                "Touch-friendly interactions",
                "Testing on multiple devices"
            ]
        },
        {
            "question_id": 7,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the difference between client-side and server-side rendering. What are the trade-offs?",
            "expected_points": [
                "CSR: rendering in browser, SSR: rendering on server",
                "SSR better for SEO and initial load",
                "CSR better for interactivity after load",
                "SSR increases server load",
                "Hybrid approaches (Next.js)",
                "Consider use case requirements"
            ]
        },
        {
            "question_id": 8,
            "type": QuestionType.TECHNICAL,
            "question": "What are Web Vitals and why are they important?",
            "expected_points": [
                "Core Web Vitals: LCP, FID, CLS",
                "LCP: Largest Contentful Paint (loading)",
                "FID: First Input Delay (interactivity)",
                "CLS: Cumulative Layout Shift (visual stability)",
                "Impact on SEO and user experience",
                "Tools for measurement (Lighthouse)"
            ]
        },
        {
            "question_id": 9,
            "type": QuestionType.TECHNICAL,
            "question": "How do you handle asynchronous operations in JavaScript?",
            "expected_points": [
                "Callbacks, Promises, async/await",
                "Promise chaining",
                "Error handling with try/catch",
                "Promise.all for parallel operations",
                "Avoid callback hell",
                "Understanding event loop"
            ]
        },
        {
            "question_id": 10,
            "type": QuestionType.TECHNICAL,
            "question": "What is accessibility (a11y) and how do you ensure your applications are accessible?",
            "expected_points": [
                "WCAG guidelines",
                "Semantic HTML",
                "ARIA attributes when needed",
                "Keyboard navigation",
                "Screen reader compatibility",
                "Color contrast and text sizing",
                "Testing with accessibility tools"
            ]
        },
        
        # Behavioral Questions (5)
        {
            "question_id": 11,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe a challenging UI/UX problem you solved and your approach.",
            "expected_points": [
                "Problem definition",
                "User research or feedback",
                "Design iterations",
                "Technical implementation",
                "Collaboration with designers",
                "Measurable impact"
            ]
        },
        {
            "question_id": 12,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you balance pixel-perfect design implementation with browser compatibility?",
            "expected_points": [
                "Communication with designers",
                "Progressive enhancement",
                "Graceful degradation",
                "Testing strategy",
                "Trade-off decisions",
                "Documentation of limitations"
            ]
        },
        {
            "question_id": 13,
            "type": QuestionType.BEHAVIORAL,
            "question": "Tell me about a time when you improved the performance of a frontend application.",
            "expected_points": [
                "Performance metrics before",
                "Profiling and analysis",
                "Specific optimizations applied",
                "Measurable improvements",
                "User impact",
                "Lessons learned"
            ]
        },
        {
            "question_id": 14,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you approach learning a new frontend framework or library?",
            "expected_points": [
                "Official documentation",
                "Hands-on projects",
                "Understanding core concepts",
                "Community resources",
                "Comparing with known frameworks",
                "Practical application"
            ]
        },
        {
            "question_id": 15,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe your experience working with designers and product managers.",
            "expected_points": [
                "Communication practices",
                "Feedback loops",
                "Technical constraints discussion",
                "Collaborative problem-solving",
                "Iterative development",
                "Successful outcomes"
            ]
        }
    ],
    
    # ==================== FULLSTACK ENGINEER ====================
    "fullstack_engineer": [
        # Technical Questions (10)
        {
            "question_id": 1,
            "type": QuestionType.TECHNICAL,
            "question": "How would you design and implement a real-time notification system for a web application?",
            "expected_points": [
                "WebSockets or Server-Sent Events",
                "Backend message queue (Redis Pub/Sub)",
                "Database schema for notifications",
                "Frontend state management",
                "Scalability considerations",
                "Fallback mechanisms"
            ]
        },
        {
            "question_id": 2,
            "type": QuestionType.TECHNICAL,
            "question": "Explain how you would implement authentication across frontend and backend.",
            "expected_points": [
                "JWT token generation on backend",
                "Secure token storage (httpOnly cookies or secure storage)",
                "Token refresh mechanism",
                "Protected routes on frontend",
                "API middleware for verification",
                "Logout and session management"
            ]
        },
        {
            "question_id": 3,
            "type": QuestionType.TECHNICAL,
            "question": "What is CORS and how do you handle it in a fullstack application?",
            "expected_points": [
                "Cross-Origin Resource Sharing security mechanism",
                "Browser same-origin policy",
                "Configure CORS headers on backend",
                "Preflight requests",
                "Credentials and cookies handling",
                "Security implications"
            ]
        },
        {
            "question_id": 4,
            "type": QuestionType.TECHNICAL,
            "question": "How would you implement file upload functionality with progress tracking?",
            "expected_points": [
                "Multipart form data",
                "Backend file handling and validation",
                "Storage solution (S3, local, CDN)",
                "Frontend upload progress events",
                "Chunked uploads for large files",
                "Error handling and retry logic"
            ]
        },
        {
            "question_id": 5,
            "type": QuestionType.TECHNICAL,
            "question": "Describe your approach to API versioning and backward compatibility.",
            "expected_points": [
                "URL versioning (/v1/, /v2/)",
                "Header-based versioning",
                "Deprecation strategy",
                "Documentation for each version",
                "Migration path for clients",
                "Testing across versions"
            ]
        },
        {
            "question_id": 6,
            "type": QuestionType.TECHNICAL,
            "question": "How do you handle form validation on both frontend and backend?",
            "expected_points": [
                "Client-side validation for UX",
                "Server-side validation for security",
                "Shared validation schemas (Yup, Zod)",
                "Error message consistency",
                "Field-level and form-level validation",
                "Never trust client-side only"
            ]
        },
        {
            "question_id": 7,
            "type": QuestionType.TECHNICAL,
            "question": "What strategies would you use to optimize the full request-response cycle?",
            "expected_points": [
                "Frontend: code splitting, caching, compression",
                "Backend: database optimization, caching layer",
                "CDN for static assets",
                "HTTP/2 or HTTP/3",
                "Lazy loading and pagination",
                "Monitoring and profiling"
            ]
        },
        {
            "question_id": 8,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the concept of serverless architecture and when you would use it.",
            "expected_points": [
                "Functions as a Service (FaaS)",
                "Event-driven execution",
                "Auto-scaling and pay-per-use",
                "Good for: APIs, scheduled tasks, event processing",
                "Limitations: cold starts, execution time limits",
                "Examples: AWS Lambda, Vercel Functions"
            ]
        },
        {
            "question_id": 9,
            "type": QuestionType.TECHNICAL,
            "question": "How would you implement search functionality with autocomplete in a fullstack app?",
            "expected_points": [
                "Debouncing on frontend",
                "Backend search endpoint with indexing",
                "Database full-text search or Elasticsearch",
                "Caching popular searches",
                "Ranking and relevance",
                "Performance optimization"
            ]
        },
        {
            "question_id": 10,
            "type": QuestionType.TECHNICAL,
            "question": "What is your approach to testing in a fullstack application?",
            "expected_points": [
                "Unit tests for business logic",
                "Integration tests for APIs",
                "E2E tests for critical flows",
                "Frontend component testing",
                "Test coverage goals",
                "CI/CD integration"
            ]
        },
        
        # Behavioral Questions (5)
        {
            "question_id": 11,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe a project where you owned both frontend and backend development.",
            "expected_points": [
                "Project scope and requirements",
                "Architecture decisions",
                "Technology choices",
                "Challenges faced",
                "Integration approach",
                "Final outcome and learnings"
            ]
        },
        {
            "question_id": 12,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you prioritize between frontend and backend tasks when working on a feature?",
            "expected_points": [
                "Understanding dependencies",
                "API-first or UI-first approach",
                "Parallel development strategies",
                "Communication with team",
                "Risk assessment",
                "Iterative delivery"
            ]
        },
        {
            "question_id": 13,
            "type": QuestionType.BEHAVIORAL,
            "question": "Tell me about a time when you had to learn a new technology quickly for a project.",
            "expected_points": [
                "Context and urgency",
                "Learning strategy",
                "Resources used",
                "Application in project",
                "Challenges overcome",
                "Knowledge retention"
            ]
        },
        {
            "question_id": 14,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you handle technical debt in a fast-paced development environment?",
            "expected_points": [
                "Identifying technical debt",
                "Documentation and tracking",
                "Balancing with feature development",
                "Advocating for refactoring time",
                "Incremental improvements",
                "Long-term impact awareness"
            ]
        },
        {
            "question_id": 15,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe your experience with code reviews across frontend and backend code.",
            "expected_points": [
                "Review process and standards",
                "Context switching between domains",
                "Constructive feedback approach",
                "Learning from others' code",
                "Maintaining code quality",
                "Team collaboration"
            ]
        }
    ],
    
    # ==================== DATA SCIENTIST ====================
    "data_scientist": [
        # Technical Questions (10)
        {
            "question_id": 1,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the bias-variance tradeoff in machine learning models.",
            "expected_points": [
                "Bias: error from wrong assumptions",
                "Variance: error from sensitivity to training data",
                "High bias leads to underfitting",
                "High variance leads to overfitting",
                "Goal is to balance both",
                "Regularization techniques"
            ]
        },
        {
            "question_id": 2,
            "type": QuestionType.TECHNICAL,
            "question": "How would you handle missing data in a dataset?",
            "expected_points": [
                "Analyze missing data patterns (MCAR, MAR, MNAR)",
                "Deletion: listwise or pairwise",
                "Imputation: mean, median, mode, KNN",
                "Advanced: multiple imputation, model-based",
                "Consider impact on analysis",
                "Document decisions"
            ]
        },
        {
            "question_id": 3,
            "type": QuestionType.TECHNICAL,
            "question": "What is the difference between supervised and unsupervised learning? Give examples.",
            "expected_points": [
                "Supervised: labeled data, predict outcomes",
                "Unsupervised: unlabeled data, find patterns",
                "Supervised examples: classification, regression",
                "Unsupervised examples: clustering, dimensionality reduction",
                "Semi-supervised learning",
                "Use case considerations"
            ]
        },
        {
            "question_id": 4,
            "type": QuestionType.TECHNICAL,
            "question": "Explain how you would evaluate a classification model.",
            "expected_points": [
                "Accuracy, Precision, Recall, F1-score",
                "Confusion matrix",
                "ROC curve and AUC",
                "Cross-validation",
                "Class imbalance considerations",
                "Business metric alignment"
            ]
        },
        {
            "question_id": 5,
            "type": QuestionType.TECHNICAL,
            "question": "What is feature engineering and why is it important?",
            "expected_points": [
                "Creating new features from existing data",
                "Domain knowledge application",
                "Transformations: scaling, encoding, binning",
                "Feature interactions",
                "Dimensionality reduction",
                "Impact on model performance"
            ]
        },
        {
            "question_id": 6,
            "type": QuestionType.TECHNICAL,
            "question": "Describe the concept of overfitting and techniques to prevent it.",
            "expected_points": [
                "Model memorizes training data",
                "Poor generalization to new data",
                "Cross-validation for detection",
                "Regularization (L1, L2)",
                "Early stopping",
                "More training data",
                "Simpler models"
            ]
        },
        {
            "question_id": 7,
            "type": QuestionType.TECHNICAL,
            "question": "How would you approach a time series forecasting problem?",
            "expected_points": [
                "Understand temporal patterns",
                "Stationarity testing and transformation",
                "ARIMA, SARIMA models",
                "Prophet or modern deep learning",
                "Train-test split respecting time order",
                "Evaluation metrics (RMSE, MAE, MAPE)"
            ]
        },
        {
            "question_id": 8,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the concept of A/B testing and its statistical foundations.",
            "expected_points": [
                "Randomized controlled experiment",
                "Hypothesis testing",
                "Statistical significance (p-value)",
                "Sample size calculation",
                "Type I and Type II errors",
                "Practical significance vs statistical significance"
            ]
        },
        {
            "question_id": 9,
            "type": QuestionType.TECHNICAL,
            "question": "What is dimensionality reduction and when would you use it?",
            "expected_points": [
                "Reducing number of features",
                "PCA, t-SNE, UMAP",
                "Curse of dimensionality",
                "Visualization of high-dimensional data",
                "Noise reduction",
                "Computational efficiency"
            ]
        },
        {
            "question_id": 10,
            "type": QuestionType.TECHNICAL,
            "question": "How do you ensure reproducibility in data science projects?",
            "expected_points": [
                "Set random seeds",
                "Version control for code and data",
                "Document environment (requirements.txt, Docker)",
                "Clear documentation of methodology",
                "Automated pipelines",
                "Data versioning tools (DVC)"
            ]
        },
        
        # Behavioral Questions (5)
        {
            "question_id": 11,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe a data science project where your analysis led to actionable business insights.",
            "expected_points": [
                "Business problem definition",
                "Data exploration and analysis",
                "Insights discovered",
                "Communication to stakeholders",
                "Implementation and impact",
                "Measurable outcomes"
            ]
        },
        {
            "question_id": 12,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you communicate complex statistical concepts to non-technical stakeholders?",
            "expected_points": [
                "Avoid jargon",
                "Use visualizations",
                "Analogies and examples",
                "Focus on business impact",
                "Interactive presentations",
                "Patience and clarity"
            ]
        },
        {
            "question_id": 13,
            "type": QuestionType.BEHAVIORAL,
            "question": "Tell me about a time when your initial hypothesis was proven wrong by the data.",
            "expected_points": [
                "Initial hypothesis",
                "Data analysis process",
                "Unexpected findings",
                "Adaptation and new approach",
                "Final conclusions",
                "Lessons about bias and assumptions"
            ]
        },
        {
            "question_id": 14,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you stay current with developments in data science and machine learning?",
            "expected_points": [
                "Research papers and journals",
                "Online courses and certifications",
                "Kaggle competitions",
                "Community participation",
                "Conferences and meetups",
                "Practical experimentation"
            ]
        },
        {
            "question_id": 15,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe a situation where you had to work with messy or incomplete data.",
            "expected_points": [
                "Data quality assessment",
                "Cleaning strategies",
                "Trade-offs and decisions",
                "Impact on analysis",
                "Documentation of limitations",
                "Lessons learned"
            ]
        }
    ],
    
    # ==================== ML ENGINEER ====================
    "ml_engineer": [
        # Technical Questions (10)
        {
            "question_id": 1,
            "type": QuestionType.TECHNICAL,
            "question": "How would you deploy a machine learning model to production?",
            "expected_points": [
                "Model serialization (pickle, ONNX, TensorFlow SavedModel)",
                "API wrapper (Flask, FastAPI)",
                "Containerization (Docker)",
                "Orchestration (Kubernetes)",
                "Monitoring and logging",
                "CI/CD pipeline"
            ]
        },
        {
            "question_id": 2,
            "type": QuestionType.TECHNICAL,
            "question": "Explain the difference between batch inference and real-time inference.",
            "expected_points": [
                "Batch: process large datasets periodically",
                "Real-time: instant predictions per request",
                "Latency requirements differ",
                "Infrastructure considerations",
                "Cost implications",
                "Use case appropriateness"
            ]
        },
        {
            "question_id": 3,
            "type": QuestionType.TECHNICAL,
            "question": "What is model drift and how do you detect and handle it?",
            "expected_points": [
                "Data drift: input distribution changes",
                "Concept drift: relationship between features and target changes",
                "Monitoring prediction distributions",
                "Performance metrics tracking",
                "Automated retraining pipelines",
                "A/B testing new models"
            ]
        },
        {
            "question_id": 4,
            "type": QuestionType.TECHNICAL,
            "question": "How would you optimize a model for inference speed?",
            "expected_points": [
                "Model quantization",
                "Pruning unnecessary weights",
                "Knowledge distillation",
                "Hardware acceleration (GPU, TPU)",
                "Batch processing",
                "Model architecture simplification"
            ]
        },
        {
            "question_id": 5,
            "type": QuestionType.TECHNICAL,
            "question": "Describe your approach to feature store implementation.",
            "expected_points": [
                "Centralized feature repository",
                "Online and offline feature serving",
                "Feature versioning",
                "Consistency between training and serving",
                "Low-latency access",
                "Tools: Feast, Tecton, AWS Feature Store"
            ]
        },
        {
            "question_id": 6,
            "type": QuestionType.TECHNICAL,
            "question": "What is MLOps and what are its key components?",
            "expected_points": [
                "ML + DevOps practices",
                "Experiment tracking (MLflow, Weights & Biases)",
                "Model versioning and registry",
                "Automated training pipelines",
                "Monitoring and alerting",
                "Reproducibility and governance"
            ]
        },
        {
            "question_id": 7,
            "type": QuestionType.TECHNICAL,
            "question": "How do you handle class imbalance in training data?",
            "expected_points": [
                "Resampling: oversampling minority, undersampling majority",
                "SMOTE (Synthetic Minority Over-sampling)",
                "Class weights in loss function",
                "Ensemble methods",
                "Evaluation metrics: precision, recall, F1",
                "Collect more minority class data"
            ]
        },
        {
            "question_id": 8,
            "type": QuestionType.TECHNICAL,
            "question": "Explain transfer learning and when you would use it.",
            "expected_points": [
                "Using pre-trained models",
                "Fine-tuning on specific task",
                "Useful with limited data",
                "Common in computer vision and NLP",
                "Examples: BERT, ResNet, GPT",
                "Freezing vs unfreezing layers"
            ]
        },
        {
            "question_id": 9,
            "type": QuestionType.TECHNICAL,
            "question": "How would you design a recommendation system for an e-commerce platform?",
            "expected_points": [
                "Collaborative filtering",
                "Content-based filtering",
                "Hybrid approaches",
                "Cold start problem solutions",
                "Real-time vs batch recommendations",
                "Evaluation metrics (precision@k, NDCG)",
                "Scalability considerations"
            ]
        },
        {
            "question_id": 10,
            "type": QuestionType.TECHNICAL,
            "question": "What strategies do you use for hyperparameter tuning?",
            "expected_points": [
                "Grid search",
                "Random search",
                "Bayesian optimization",
                "Automated tools (Optuna, Ray Tune)",
                "Cross-validation",
                "Computational budget considerations"
            ]
        },
        
        # Behavioral Questions (5)
        {
            "question_id": 11,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe a challenging ML model deployment you worked on.",
            "expected_points": [
                "Technical challenges",
                "Infrastructure decisions",
                "Performance optimization",
                "Monitoring setup",
                "Team collaboration",
                "Outcome and learnings"
            ]
        },
        {
            "question_id": 12,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you balance model accuracy with inference latency in production?",
            "expected_points": [
                "Business requirements analysis",
                "Benchmarking different models",
                "Optimization techniques applied",
                "Trade-off decisions",
                "Stakeholder communication",
                "Monitoring and iteration"
            ]
        },
        {
            "question_id": 13,
            "type": QuestionType.BEHAVIORAL,
            "question": "Tell me about a time when a model performed well in development but poorly in production.",
            "expected_points": [
                "Problem identification",
                "Root cause analysis",
                "Data distribution differences",
                "Debugging approach",
                "Solution implemented",
                "Preventive measures"
            ]
        },
        {
            "question_id": 14,
            "type": QuestionType.BEHAVIORAL,
            "question": "How do you collaborate with data scientists to productionize their models?",
            "expected_points": [
                "Communication practices",
                "Understanding model requirements",
                "Code refactoring for production",
                "Setting up pipelines",
                "Knowledge transfer",
                "Feedback loops"
            ]
        },
        {
            "question_id": 15,
            "type": QuestionType.BEHAVIORAL,
            "question": "Describe your experience with building ML infrastructure and tooling.",
            "expected_points": [
                "Infrastructure components built",
                "Technology choices",
                "Scalability considerations",
                "Team adoption",
                "Maintenance and support",
                "Impact on productivity"
            ]
        }
    ]
}


def get_questions_for_role(role: str) -> List[Dict]:
    """
    Retrieve all questions for a specific role.
    
    Args:
        role: Role identifier (e.g., 'backend_engineer')
        
    Returns:
        List of question dictionaries
        
    Raises:
        ValueError: If role is not found
    """
    if role not in QUESTION_BANK:
        raise ValueError(f"Role '{role}' not found in question bank. Available roles: {list(QUESTION_BANK.keys())}")
    
    return QUESTION_BANK[role]


def get_technical_questions(role: str) -> List[Dict]:
    """Get only technical questions for a role."""
    questions = get_questions_for_role(role)
    return [q for q in questions if q["type"] == QuestionType.TECHNICAL]


def get_behavioral_questions(role: str) -> List[Dict]:
    """Get only behavioral questions for a role."""
    questions = get_questions_for_role(role)
    return [q for q in questions if q["type"] == QuestionType.BEHAVIORAL]


def get_available_roles() -> List[str]:
    """Get list of all available roles."""
    return list(QUESTION_BANK.keys())
