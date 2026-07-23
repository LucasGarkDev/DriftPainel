export function AboutPage() {
  return (
    <div className="about-panel">
      <h2>DriftPainel</h2>
      <p>
        Plataforma fullstack de MLOps para comparar datasets de treino e dados atuais, detectar data drift,
        ranquear features alteradas, gerar alertas e persistir relatorios reproduziveis.
      </p>
      <dl>
        <dt>Arquitetura</dt>
        <dd>Modular Monolith + Worker Assincrono + API-driven Dashboard</dd>
        <dt>Backend</dt>
        <dd>FastAPI, SQLAlchemy, Celery, Pandas, SciPy, MinIO</dd>
        <dt>Frontend</dt>
        <dd>React, TypeScript, TanStack Query, Recharts</dd>
      </dl>
    </div>
  );
}
