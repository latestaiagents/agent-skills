---
description: Run comprehensive security scan on codebase for OWASP vulnerabilities
---

# /security-scan

Scan your codebase for common security vulnerabilities.

## What I Need

Tell me:
- What language/framework is your project?
- Any specific concerns (auth, API, data handling)?
- Scope: full scan or specific files?

## Scan Coverage

### OWASP Top 10:2025 Checks

1. **A01 - Broken Access Control** - Authorization flaws, IDOR, SSRF
2. **A02 - Security Misconfiguration** - Security settings, defaults, XXE
3. **A03 - Software Supply Chain Failures** - Vulnerable or untrusted dependencies, build pipeline
4. **A04 - Cryptographic Failures** - Encryption, sensitive data exposure
5. **A05 - Injection** - SQL, NoSQL, command injection, XSS
6. **A06 - Insecure Design** - Missing security controls by design
7. **A07 - Authentication Failures** - Session management, passwords
8. **A08 - Software or Data Integrity Failures** - Unsafe deserialization, unsigned updates
9. **A09 - Security Logging and Alerting Failures** - Insufficient logging and alerting
10. **A10 - Mishandling of Exceptional Conditions** - Fail-open error handling, unhandled errors

Source: https://top10.owasp.org/2025/

## Scan Process

### Step 1: Static Analysis
I'll search for vulnerable patterns in your code:
- String concatenation in queries
- Eval/exec with user input
- Hardcoded secrets
- Missing input validation

### Step 2: Dependency Check
I'll review your dependencies:
- Known CVEs
- Outdated packages
- Unused dependencies

### Step 3: Configuration Review
I'll check security settings:
- CORS configuration
- Security headers
- Cookie settings
- Environment variables

## Output

I'll provide:
- Severity-ranked findings
- Specific file:line locations
- Fix recommendations with code examples
- Links to relevant documentation

## Quick Commands

```bash
# Run with Semgrep
semgrep --config=p/owasp-top-ten .

# Check dependencies (npm)
npm audit

# Check dependencies (Python)
pip-audit

# Scan secrets
gitleaks detect --source .
```
