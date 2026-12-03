# free signals: https://194-242-56-10.sslip.io/m/gh
from django.contrib import admin

from apps.policy.models import Capability, PolicyDecision, Principal, RestrictedSymbol


admin.site.register([Capability, PolicyDecision, Principal, RestrictedSymbol])
