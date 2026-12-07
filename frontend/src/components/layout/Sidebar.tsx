import { NavLink } from "react-router";

interface SidebarProps {
  onNavigate?: () => void;
}

const navigation = [
  { label: "Dashboard", path: "/", icon: "◫" },
  { label: "Meetings", path: "/meetings", icon: "▤" },
];

export default function Sidebar({ onNavigate }: SidebarProps) {
  return (
    <aside className="flex h-full w-full flex-col overflow-y-auto border-r border-slate-800 bg-slate-950 text-white">
      <div className="flex h-16 shrink-0 items-center border-b border-slate-800 px-6">
        <span className="text-xl font-bold tracking-tight">
          Meet<span className="text-blue-400">Mind</span>
        </span>
      </div>

      <nav className="flex-1 space-y-2 px-3 py-6">
        <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-wider text-slate-500">
          Workspace
        </p>

        {navigation.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            end={item.path === "/"}
            onClick={onNavigate}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-colors ${
                isActive
                  ? "bg-blue-600 text-white"
                  : "text-slate-400 hover:bg-slate-800 hover:text-white"
              }`
            }
          >
            <span>{item.icon}</span>
            {item.label}
          </NavLink>
        ))}
      </nav>

      <div className="shrink-0 border-t border-slate-800 p-4">
        <div className="rounded-lg bg-slate-900 p-3">
          <p className="text-sm font-medium">Local AI Workspace</p>
          <p className="mt-1 text-xs text-slate-400">
            Powered by Whisper & Ollama
          </p>
        </div>
      </div>
    </aside>
  );
}
