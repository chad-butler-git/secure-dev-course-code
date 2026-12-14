// OWASP Top 10:2025 A05 Injection
// fixed version, shown on screen.
// Snippet, not a complete program.

private static final Set<String> SORTABLE =
        Set.of("created_at", "total", "status");

String sortColumn = SORTABLE.contains(requested)
        ? requested
        : "created_at";
