export function SettingsPage() {
  return (
    <div className="settings-grid">
      <section>
        <h2>Thresholds</h2>
        <label>
          Monitor
          <input type="number" value={40} readOnly />
        </label>
        <label>
          Retreino
          <input type="number" value={70} readOnly />
        </label>
      </section>
      <section>
        <h2>Engine</h2>
        <label>
          <input type="radio" checked readOnly />
          CustomDriftEngine
        </label>
        <label>
          <input type="radio" readOnly />
          Evidently adapter
        </label>
      </section>
    </div>
  );
}
