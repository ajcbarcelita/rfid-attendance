# frontend

Dashboard: login, card and reader enrollment, attendance log, reader health.

Stack: Vue 3, Vite, TypeScript, Vue Router, TanStack Query, TanStack Table, shadcn-vue (Reka UI) and Tailwind v4 (see `docs/DECISIONS.md`).

```bash
pnpm install
pnpm dev                       # http://localhost:5173, /api is proxied to the backend on :8000
pnpm build                     # type-check and build
pnpm lint
pnpm dlx shadcn-vue@latest add button   # add a component into src/components/ui
```
