# Security-scanning

## GitHub Advanced Security demo

This repository contains a small, synthetic CodeQL example. `demo/weak_hash.py`
uses MD5 only to produce a repeatable demonstration digest; it does not process
credentials or protect data. CodeQL should report the weak cryptographic
algorithm so you can show a code-scanning alert without a vulnerable service.

### Run the example

```sh
python demo/weak_hash.py
```

### View code-scanning results

CodeQL default setup is already enabled for this repository. Keep using that
setup; adding a separate CodeQL Actions workflow causes analysis uploads to
fail. Push a change or open a pull request targeting `main`, then review the
CodeQL results. After this change is merged to the default branch, the
persistent alert is available under **Security → Code scanning**. The alert
may be classified as a warning rather than an error.

This example intentionally demonstrates a weak hash; do not copy it into
security-sensitive code.