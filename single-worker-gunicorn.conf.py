# FIXED: Single Worker Gunicorn Configuration for Rate Limiting
# This configuration ensures rate limiting works properly

import os

# ============= CRITICAL FIX: SINGLE WORKER CONFIGURATION =============
# Rate limiting with memory storage ONLY works with 1 worker
# Multiple workers = separate memory = rate limiting doesn't work

workers = 1  # CRITICAL: Must be 1 for memory-based rate limiting
worker_class = "sync"
worker_connections = 1000

# ============= SERVER CONFIGURATION =============
bind = f"0.0.0.0:{os.environ.get('PORT', 5000)}"
backlog = 2048

# ============= TIMEOUT CONFIGURATION =============
# Extended timeouts for AI generation
timeout = 120  # 2 minutes for AI requests
graceful_timeout = 150  # Grace period
keepalive = 5

# ============= WORKER LIFECYCLE =============
# More frequent restarts to prevent memory issues
max_requests = 500  # Restart after 500 requests
max_requests_jitter = 100  # Add some randomness

# ============= LOGGING =============
accesslog = "logs/gunicorn-access.log"
errorlog = "logs/gunicorn-error.log"
loglevel = "info"

# Detailed access log format
access_log_format = '%(h)s %(t)s "%(r)s" %(s)s %(b)s %(D)s'

# ============= PROCESS SETTINGS =============
proc_name = "career-guidance-ai-debugged"
preload_app = True  # Faster startup

# ============= SECURITY =============
limit_request_line = 4096
limit_request_fields = 100
limit_request_field_size = 8192

# ============= ENVIRONMENT-SPECIFIC SETTINGS =============
if os.environ.get('FLASK_ENV') == 'production':
    # Production: Still single worker for rate limiting
    workers = 1  # MUST remain 1 for rate limiting
    timeout = 90
    max_requests = 300
    loglevel = "warning"

elif os.environ.get('FLASK_ENV') == 'development':
    # Development: Single worker with reload
    workers = 1  # MUST remain 1 for rate limiting
    reload = True
    timeout = 120


# ============= STARTUP MESSAGE =============
def when_ready(server):
    """Called when server is ready"""
    server.log.info("🔧 Debugged Career Guidance AI server ready")
    server.log.info(f"⚠️  Single worker mode: Rate limiting WILL WORK")
    server.log.info(f"🛡️  Security: Headers + validation active")


def pre_fork(server, worker):
    """Called before worker creation"""
    server.log.info("🔧 Creating single worker for rate limiting compatibility")

# ============= IMPORTANT NOTES =============
# WHY SINGLE WORKER?
# - Flask-Limiter with memory storage needs single worker
# - Each worker has separate memory space
# - Rate limiting only works within single worker's memory
# - For multiple workers, need Redis: storage_uri="redis://localhost:6379"
#
# PERFORMANCE IMPACT:
# - Single worker handles requests sequentially
# - Still fast for AI API (5-15 second responses)
# - Suitable for development and small-scale production
# - For high-traffic production, upgrade to Redis storage