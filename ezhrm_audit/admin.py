"""
admin.py
"""

from django.contrib import admin

from ezhrm_audit.models import AuditTag, EzAuditInfo, EzAuditLog

# Register your models here.

admin.site.register(AuditTag)
