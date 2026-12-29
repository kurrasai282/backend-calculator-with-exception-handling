"""App 3: multiplication service. Route wiring stays thin; logic lives in company_utils."""

from company_utils.calculator import multiply

from apps.common_api import build_app

app = build_app("Multiplication API", "*", multiply)
