"""
ezhrm_mail/filters.py
"""

from django import forms

from ezhrm.filters import EzFilterSet, django_filters
from ezhrm_meet.models import GoogleMeeting


class GoogleMeetingFilter(EzFilterSet):
    """
    AutomationFilter
    """

    search = django_filters.CharFilter(field_name="title", lookup_expr="icontains")
    from_date = django_filters.DateFilter(
        field_name="start_time",
        lookup_expr="gte",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    to_date = django_filters.DateFilter(
        field_name="start_time",
        lookup_expr="lte",
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = GoogleMeeting
        fields = "__all__"
        exclude = ["attendees"]
