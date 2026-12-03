# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from django.apps import AppConfig


class PolicyConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.policy"
    label = "policy"
    verbose_name = "Policy And Limits"
