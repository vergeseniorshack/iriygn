# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tradingcodex_service.settings")
application = get_wsgi_application()
