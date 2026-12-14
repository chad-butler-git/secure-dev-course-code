# OWASP Top 10:2025 A01 Broken Access Control
# fixed version, shown on screen.
# Snippet, not a complete program.

router = APIRouter(
    prefix="/orders",
    dependencies=[Depends(current_user)],
)
