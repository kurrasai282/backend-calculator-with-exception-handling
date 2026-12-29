"""App 2: subtraction service. Route wiring stays thin; logic lives in company_utils."""

from company_utils.calculator import subtract

from apps.common_api import build_app

app = build_app("Subtraction API", "-", subtract)
