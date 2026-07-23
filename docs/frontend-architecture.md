# Frontend

O frontend usa React, Vite, TypeScript, React Router, TanStack Query, Zustand, Recharts e componentes proprios.

Organizacao:

- `services/`: chamadas HTTP centralizadas.
- `types/`: contratos TypeScript equivalentes aos schemas da API.
- `stores/`: estado local pequeno para projeto/run selecionados.
- `components/`: layout, shared, upload, drift, alertas e relatorios.
- `pages/`: dashboard, projetos, upload, detalhes de run, ranking, feature detail, alertas, relatorios, historico, ajustes e sobre.

TanStack Query controla cache, loading e invalidacao. O layout prioriza workflows operacionais: criar projeto, enviar datasets, iniciar analise, acompanhar status e baixar relatorios.
