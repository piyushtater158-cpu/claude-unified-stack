# Skill: /cso (Security Review)

1. Search for hardcoded secrets:
   grep -r "password\|secret\|api_key\|token" --include="*.ts" --include="*.js" -l
2. Check all user inputs are validated before use
3. Check all SQL uses parameterized form
4. Verify .env is in .gitignore
5. Check auth routes have rate limiting
6. Check for console.log with sensitive data

Output: CRITICAL / WARN / OK per check.
