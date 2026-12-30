# Installation and runtime prerequisites

## Offline pattern

The bundled DNSRecon result-line fixture is flattened using Python's standard library. It does not require DNSRecon, a target domain, network access, or resolver configuration:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional DNSRecon tool

The README refers to DNSRecon in historical fleet tooling but does not pin a version or dependency set. Use the official [DNSRecon repository](https://github.com/darkoperator/dnsrecon), select an exact release/commit, verify its supported Python version and dependency file, and install in a dedicated virtual environment. Record the revision and resolved packages before claiming reproducibility.

DNS enumeration can generate queries to authoritative and recursive DNS infrastructure. Restrict use to domains you own or are explicitly authorized to assess, use conservative query rates, and do not perform zone-transfer/brute-force checks without scope approval. The offline fixture does not validate DNS behavior.

**Status: offline fixture runnable; DNSRecon installation and live DNS enumeration remain unverified.**
