# Security-scanning

## GitHub Advanced Security demo

This repository contains a small, synthetic CodeQL example. `code_scanning_demo.py`
uses MD5 and SHA-1 only to produce repeatable demonstration digests; it does not
process credentials or protect data. CodeQL should report the weak
cryptographic algorithms so you can show code-scanning alerts without a
vulnerable service.

### Run the example

```sh
python code_scanning_demo.py
```

### View code-scanning results

CodeQL default setup is already enabled for this repository. GitHub must detect
Python and finish an analysis before this example produces an alert; this file
is at the repository root to help language detection. After analysis completes,
review results under **Security → Code scanning**. If Python is not included in
the default setup, enable it there. Do not add a separate CodeQL Actions
workflow while default setup is enabled, because the two configurations
conflict. The alert may be classified as a warning rather than an error.

This example intentionally demonstrates a weak hash; do not copy it into
security-sensitive code.

### Secret-scanning demo

`demo/fake-secrets.env.example` contains a dummy token documented by GitHub for
testing secret scanning; it grants no access. Secret scanning is enabled, while
push protection depends on repository and account settings. To demonstrate
push protection, attempt a push with it enabled and cancel the blocked push.
To create a persistent alert, an authorized maintainer must explicitly allow
the test-only value in GitHub; never bypass protection for a real credential.

### Dependabot demo

`demo/dependabot/requirements.txt` is a scan-only fixture pinned to
`requests==2.19.1`, which is affected by
[CVE-2018-18074](https://github.com/advisories/GHSA-x84v-xcm2-53pg). Do not
install this fixture. Dependabot alerts and security updates are enabled, and
the default branch currently has open Dependabot alerts for this dependency.

The MD5 and SHA-1 calls in `code_scanning_demo.py` are the intended CodeQL demo
findings.