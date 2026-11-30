# Security-scanning

## GitHub Advanced Security demo

This repository contains a small, synthetic CodeQL example. `demo/weak_hash.py`
uses MD5 and SHA-1 only to produce repeatable demonstration digests; it does not
process credentials or protect data. CodeQL should report the weak
cryptographic algorithms so you can show code-scanning alerts without a
vulnerable service.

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

### Secret-scanning demo

`demo/fake-secrets.env.example` contains a dummy token documented by GitHub for
testing secret scanning; it grants no access. Secret scanning and push
protection are enabled for this repository. A push containing the fixture may
be blocked. To demonstrate push protection, attempt the push and cancel it. To
create a persistent alert, an authorized maintainer must explicitly allow the
test-only value in GitHub; never bypass protection for a real credential.