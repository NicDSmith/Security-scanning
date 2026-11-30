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

### Enable code scanning

The `.github/workflows/codeql.yml` workflow runs CodeQL on pushes to any branch
and pull requests targeting `main`. It uses the `security-extended` query suite
and grants only the repository read, Actions read, and security-events write
permissions needed for analysis and alert upload.

1. Ensure GitHub Actions is enabled for the repository.
2. Push a change or open a pull request targeting `main` and let the **CodeQL**
   workflow complete.
3. Review the workflow's code-scanning results. After this change is merged to
   the default branch, review the persistent alert under **Security → Code
   scanning**. The alert may be classified as a warning rather than an error.

This example intentionally demonstrates a weak hash; do not copy it into
security-sensitive code.