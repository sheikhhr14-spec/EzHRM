"""
ezhrm_automations/filters.py
"""

from ezhrm.filters import EzFilterSet, django_filters
from ezhrm_automations.models import MailAutomation


class AutomationFilter(EzFilterSet):
    """
    AutomationFilter
    """

    search = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = MailAutomation
        fields = "__all__"
