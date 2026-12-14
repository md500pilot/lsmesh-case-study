"""Synthetic example of a receiver checking identity, freshness and revocation."""

WINDOW_SECONDS = 10


def evaluate(expected_token, presented_token, issued_at, now, revoked_tokens):
    if presented_token in revoked_tokens:
        return "revoked"
    if presented_token != expected_token:
        return "identity mismatch"
    if not 0 <= now - issued_at <= WINDOW_SECONDS:
        return "outside freshness window"
    return "accepted"


def main():
    enrolled = "synthetic-node-a"
    cases = [
        ("Enrolled node", enrolled, 95, set(), "accepted"),
        ("Different identity", "synthetic-node-b", 95, set(), "identity mismatch"),
        ("Stale token", enrolled, 89, set(), "outside freshness window"),
        ("Future timestamp", enrolled, 101, set(), "outside freshness window"),
        ("Revoked node", enrolled, 95, {enrolled}, "revoked"),
    ]
    for label, token, issued_at, revoked, expected in cases:
        result = evaluate(enrolled, token, issued_at, 100, revoked)
        if result != expected:
            raise AssertionError(f"{label}: expected {expected}, got {result}")
        print(f"{label}: {result}")


if __name__ == "__main__":
    main()
