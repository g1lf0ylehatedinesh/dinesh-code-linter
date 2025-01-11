# dinesh-code-linter

Automated CI gatekeeper designed to preserve system integrity by blocking bad engineering habits before they hit `main`.

## Ruleset

- Rejects unnecessary 3rd-party dependency bloat
- Flags Java-style over-engineering (`AbstractSingletonProxyFactoryBean`)
- Auto-requests changes if commit quality resembles Dinesh's

```bash
python3 lint_dinesh.py package.json
```
