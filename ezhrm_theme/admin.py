"""
Admin registration for the ezhrm_theme app
"""

from django.contrib import admin

from ezhrm_theme.models import CompanyTheme, EzColorTheme

# Register your ezhrm_theme models here.
admin.site.register(EzColorTheme)
admin.site.register(CompanyTheme)
