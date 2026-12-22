

from apps.common_api import build_app
from company_utils.calculator import add

app = build_app("Addition API", "+", add)
