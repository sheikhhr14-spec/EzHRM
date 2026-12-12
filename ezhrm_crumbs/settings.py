from ezhrm.settings import TEMPLATES

TEMPLATES[0]["OPTIONS"]["context_processors"].append(
    "ezhrm_crumbs.context_processors.breadcrumbs",
)
