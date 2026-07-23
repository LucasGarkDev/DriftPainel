import { BarChart3, Bell, FileText, FolderKanban, History, Info, Settings, Upload } from 'lucide-react';
import { NavLink } from 'react-router-dom';

const links = [
  { to: '/', label: 'Dashboard', icon: BarChart3 },
  { to: '/projects', label: 'Projetos', icon: FolderKanban },
  { to: '/history', label: 'Historico', icon: History },
  { to: '/settings', label: 'Ajustes', icon: Settings },
  { to: '/about', label: 'Sobre', icon: Info }
];

export function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-mark">DP</div>
        <div>
          <strong>DriftPainel</strong>
          <span>MLOps Monitor</span>
        </div>
      </div>
      <nav className="nav-list">
        {links.map(({ to, label, icon: Icon }) => (
          <NavLink key={to} to={to} className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}>
            <Icon size={18} />
            {label}
          </NavLink>
        ))}
        <div className="nav-divider" />
        <NavLink to="/projects" className="nav-link">
          <Upload size={18} />
          Upload
        </NavLink>
        <NavLink to="/projects" className="nav-link">
          <Bell size={18} />
          Alertas
        </NavLink>
        <NavLink to="/projects" className="nav-link">
          <FileText size={18} />
          Relatorios
        </NavLink>
      </nav>
    </aside>
  );
}
