import django_filters

from ezhrm.filters import EzFilterSet
from whatsapp.models import WhatsappCredientials


class CredentialsViewFilter(EzFilterSet):
    search = django_filters.CharFilter(
        field_name="meta_phone_number", lookup_expr="icontains"
    )

    class Meta:
        model = WhatsappCredientials
        fields = ["meta_phone_number", "search"]
