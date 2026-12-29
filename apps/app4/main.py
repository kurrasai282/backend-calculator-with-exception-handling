"""App 4: division service. Route wiring stays thin; logic lives in company_utils."""

from company_utils.calculator import divide

from apps.common_api import build_app

app = build_app("Division API", "/", divide)
