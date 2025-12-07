# Gunicorn Configuration for Production
# استخدام: gunicorn -c gunicorn_config.py index:app

import multiprocessing

# عدد العمال
workers = multiprocessing.cpu_count() * 2 + 1

# نوع العامل
worker_class = "sync"

# الـ timeout
timeout = 120

# Bind address
bind = "0.0.0.0:5000"

# Access log
accesslog = "access.log"

# Error log
errorlog = "error.log"

# Log level
loglevel = "info"
