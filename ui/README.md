# UI

The Angular app: login, chats, the step view and the cluster panel, built in the Tenax design system
([`docs/design-system/`](../docs/design-system/)). Run it through the repository's Makefile, not `ng` directly:

```bash
make ui PROFILE=real   # install the locked packages if needed, then serve on http://localhost:4200
make test              # includes the UI specs (Vitest)
make lint              # includes ESLint and strict TypeScript
```

`PROFILE` is one of `real`, `sim` or `demo` (see [`config/`](../config/)); the app backend must be reachable, which
`make app-forward` provides. See the [main README](../README.md) for the whole system.
