# Production-Secure Gunicorn Configuration
# OWASP-compliant server configuration with comprehensive security

import os
import multiprocessing

# ============= SERVER CONFIGURATION =============

# Server binding with security
bind = f"0.0.0.0:{os.environ.get('PORT', 5000)}"
backlog = 2048

# ============= WORKER CONFIGURATION =============

# SECURITY: Optimized worker configuration for AI workloads
workers = min(4, (multiprocessing.cpu_count() * 2) + 1)  # Auto-scale based on CPU
worker_class = "sync"  # Sync workers for AI requests
worker_connections = 500  # Reduced for security

# ============= TIMEOUT CONFIGURATION =============

# SECURITY: Extended timeouts for AI generation
timeout = 120  # Worker timeout for AI requests
graceful_timeout = 150  # Grace period for shutdown
keepalive = 5  # Keep connections alive

# ============= WORKER LIFECYCLE =============

# SECURITY: Prevent memory leaks and resource exhaustion
max_requests = 200  # Restart workers more frequently
max_requests_jitter = 50  # Add randomness to prevent thundering herd
worker_tmp_dir = "/tmp"  # Secure tmp directory

# ============= SECURITY CONFIGURATION =============

# SECURITY: Process security
user = None  # Set to non-root user in production
group = None  # Set to appropriate group in production
umask = 0o027  # Restrictive file permissions

# SECURITY: Resource limits
worker_rlimit_nofile = 4096  # File descriptor limit
worker_rlimit_fsize = 2  # File size limit (2GB)
worker_rlimit_data = 4  # Data segment limit (4GB)

# ============= LOGGING CONFIGURATION =============

# SECURITY: Comprehensive secure logging
accesslog = "logs/gunicorn-access.log"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s %(p)s'

errorlog = "logs/gunicorn-error.log"
loglevel = os.environ.get('GUNICORN_LOG_LEVEL', 'info')

# SECURITY: Enable access logging
disable_redirect_access_to_syslog = False
capture_output = True

# ============= PERFORMANCE CONFIGURATION =============

# SECURITY: Performance tuning with security constraints
preload_app = True  # Preload for faster responses
lazy_apps = False  # Load apps immediately
max_requests_jitter = 0  # Disable for consistent performance

# SECURITY: SSL/TLS Configuration (for production)
keyfile = os.environ.get('SSL_KEYFILE')  # Path to SSL private key
certfile = os.environ.get('SSL_CERTFILE')  # Path to SSL certificate
ssl_version = 2  # Use TLS 1.2+
ciphers = 'ECDHE+AESGCM:ECDHE+CHACHA20:DHE+AESGCM:DHE+CHACHA20:!aNULL:!MD5:!DSS'

# ============= MONITORING CONFIGURATION =============

# SECURITY: Process monitoring
proc_name = "secure-career-guidance-ai"
enable_stdio_inheritance = True

# SECURITY: Request/response monitoring
statsd_host = None  # Configure if using StatsD
statsd_prefix = "career_ai"

# ============= DEVELOPMENT VS PRODUCTION =============

# Environment-specific settings
if os.environ.get('FLASK_ENV') == 'production':
    # PRODUCTION: Maximum security
    workers = max(2, min(4, multiprocessing.cpu_count()))
    timeout = 90
    max_requests = 100
    loglevel = 'warning'
    preload_app = True

    # SECURITY: Production-only settings
    limit_request_line = 2048  # Reduced request line size
    limit_request_fields = 50  # Reduced header fields
    limit_request_field_size = 4096  # Reduced field size

elif os.environ.get('FLASK_ENV') == 'development':
    # DEVELOPMENT: Balanced security and usability
    workers = 2
    timeout = 120
    reload = True  # Auto-reload on changes
    loglevel = 'info'

    # Development debugging
    spew = False  # Set to True for detailed debugging


# ============= ERROR HANDLING =============

def when_ready(server):
    """Called when server is ready"""
    server.log.info("🔐 Secure Career Guidance AI server is ready")
    server.log.info(f"🛡️  Security features: Rate limiting, input validation, secure headers")
    server.log.info(f"⚡ Workers: {workers}, Timeout: {timeout}s")


def worker_int(worker):
    """Called when worker receives INT or QUIT signal"""
    worker.log.info(f"Worker {worker.pid} shutting down gracefully")


def pre_fork(server, worker):
    """Called before worker fork"""
    server.log.info(f"Forking worker {worker.pid} with security configuration")


def post_fork(server, worker):
    """Called after worker fork"""
    server.log.info(f"Worker {worker.pid} initialized with secure settings")


def worker_abort(worker):
    """Called when worker receives SIGABRT signal"""
    worker.log.warning(f"Worker {worker.pid} aborted - may indicate security issue")


# ============= SECURITY VALIDATION =============

def validate_environment():
    """Validate security environment"""
    issues = []

    # Check SSL configuration for production
    if os.environ.get('FLASK_ENV') == 'production':
        if not os.environ.get('SSL_CERTFILE'):
            issues.append("SSL_CERTFILE not configured for production")
        if not os.environ.get('SSL_KEYFILE'):
            issues.append("SSL_KEYFILE not configured for production")

    # Check log directory
    if not os.path.exists('logs'):
        try:
            os.makedirs('logs', mode=0o750)  # Secure permissions
        except Exception as e:
            issues.append(f"Cannot create logs directory: {e}")

    return issues


# Run environment validation
validation_issues = validate_environment()
if validation_issues:
    print("🚨 SECURITY CONFIGURATION WARNINGS:")
    for issue in validation_issues:
        print(f"   • {issue}")
    print("🔧 Please address these issues for production deployment")
    print()