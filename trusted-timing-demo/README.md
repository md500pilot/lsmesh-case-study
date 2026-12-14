# LS Mesh trusted timing demonstration

A receiver can enforce a freshness window only if it has a trustworthy time reference. LS Mesh explores how hardware can help establish confidence in that reference.

This executable example uses synthetic identifiers and a fixed clock. It shows how a receiver might distinguish an enrolled node, an identity mismatch, stale or future data, and a revoked node.

Run with Python 3.

```text
python demo.py
```

The demonstration models decision outcomes. It uses plain strings and a simulated clock, with no cryptographic authentication, radio protocol, hardware measurement, or real fingerprint data. Its results apply to the simulation.

## Licensing and collaboration

Patent pending. Open for licensing, integration and joint development. For questions or to discuss licensing, integration, or joint development, [contact James Matsumoto, Kairoshield](https://github.com/md500pilot) by email at [james@kairoshield.com](mailto:james@kairoshield.com).
