"""
Enhanced Configuration for Professional Career Guidance API v3.0
Author: AI Assistant - Professional API Configuration
Version: v3.0.0-professional-enhanced
"""

import os
from dotenv import load_dotenv

load_dotenv()


class ProfessionalConfig:
    """Enhanced configuration for Professional Career Guidance API"""

    # API Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'professional-career-api-v3-secret-key-change-in-production'

    # ENHANCED: Updated API key configuration
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY') or 'AIzaSyAeOS5XYMxJpMUlCvM7VuFjHl6keC0VITM'

    # API Metadata
    API_VERSION = 'v3.0.0-professional-enhanced'
    API_TITLE = 'Professional Career Guidance API'
    API_DESCRIPTION = 'Comprehensive career guidance system with structured output and professional recommendations'
    API_BASE_PATH = '/api/v3'

    # Request Configuration
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB max request size
    REQUEST_TIMEOUT = 60  # seconds (increased for complex processing)

    # ENHANCED: AI Model Configuration
    AI_MODEL_NAME = 'gemini-1.5-flash'  # Correct model name
    AI_TEMPERATURE = 0.7
    AI_MAX_TOKENS = 3000  # Increased for comprehensive responses
    AI_TOP_P = 0.9

    # Rate Limiting Configuration
    RATE_LIMIT_DEFAULT = "100 per hour"
    RATE_LIMIT_CAREER_GUIDANCE = "20 per hour"
    RATE_LIMIT_BURST = "5 per minute"

    # Logging Configuration
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = 'logs/professional-career-api.log'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

    # CORS Configuration
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
    CORS_METHODS = ['GET', 'POST', 'OPTIONS', 'PUT', 'DELETE']
    CORS_HEADERS = ['Content-Type', 'Accept', 'Authorization', 'X-API-Key']

    # Security Headers
    SECURITY_HEADERS = {
        'X-XSS-Protection': '0',
        'Cache-Control': 'no-cache, no-store, must-revalidate, max-age=0',
        'Pragma': 'no-cache',
        'Expires': '0',
        'X-Content-Type-Options': 'nosniff',
        'X-Frame-Options': 'SAMEORIGIN',
        'Referrer-Policy': 'strict-origin-when-cross-origin',
        'Content-Security-Policy': "default-src 'self'; script-src 'self' 'unsafe-inline'"
    }

    # Career Path Configuration
    SUPPORTED_CAREER_PATHS = [
        'python_developer',
        'data_scientist',
        'frontend_developer',
        'backend_developer',
        'devops_engineer',
        'product_manager',
        'cybersecurity_specialist',
        'software_engineer'
    ]

    # Skill Categories
    SKILL_CATEGORIES = [
        'technical',
        'soft_skills',
        'domain_specific',
        'tools_platforms',
        'certifications'
    ]

    # Proficiency Levels
    PROFICIENCY_LEVELS = [
        'beginner',
        'intermediate',
        'advanced',
        'expert',
        'mastery'
    ]

    # Resource Types
    RESOURCE_TYPES = [
        'book',
        'course',
        'documentation',
        'tutorial',
        'practice',
        'community',
        'certification',
        'project'
    ]

    # Priority Levels
    PRIORITY_LEVELS = [
        'critical',
        'important',
        'beneficial'
    ]

    # Market Demand Levels
    MARKET_DEMAND_LEVELS = [
        'high',
        'medium',
        'low'
    ]

    @staticmethod
    def init_app(app):
        """Initialize app with professional configuration"""
        app.config.update({
            'SECRET_KEY': ProfessionalConfig.SECRET_KEY,
            'MAX_CONTENT_LENGTH': ProfessionalConfig.MAX_CONTENT_LENGTH,
            'JSON_SORT_KEYS': False,
            'JSONIFY_PRETTYPRINT_REGULAR': True,
            'APPLICATION_ROOT': ProfessionalConfig.API_BASE_PATH
        })


class DevelopmentConfig(ProfessionalConfig):
    """Development environment configuration"""
    DEBUG = True
    TESTING = False
    LOG_LEVEL = 'DEBUG'


class TestingConfig(ProfessionalConfig):
    """Testing environment configuration"""
    DEBUG = True
    TESTING = True
    WTF_CSRF_ENABLED = False
    RATE_LIMIT_DEFAULT = "1000 per hour"  # Relaxed for testing


class ProductionConfig(ProfessionalConfig):
    """Production environment configuration"""
    DEBUG = False
    TESTING = False

    # Production security settings
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '').split(',') if os.environ.get('CORS_ORIGINS') else [
        'https://yourdomain.com']

    @classmethod
    def init_app(cls, app):
        ProfessionalConfig.init_app(app)

        # Production-specific initialization
        import logging
        from logging.handlers import RotatingFileHandler

        if not app.debug:
            # Ensure logs directory exists
            os.makedirs('logs', exist_ok=True)

            file_handler = RotatingFileHandler(
                cls.LOG_FILE, maxBytes=10240000, backupCount=10
            )

            file_handler.setFormatter(logging.Formatter(cls.LOG_FORMAT))
            file_handler.setLevel(logging.INFO)
            app.logger.addHandler(file_handler)
            app.logger.setLevel(logging.INFO)
            app.logger.info('Professional Career Guidance API startup - Production Mode')


# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}