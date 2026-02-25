import { NavLink } from 'react-router-dom'

const navItems = [
  { to: '/', label: 'Dashboard' },
  { to: '/projects', label: 'Projects' },
]

export default function Sidebar() {
  return (
    <aside className="w-64 bg-federal-900 text-white min-h-screen p-4">
      <div className="text-xl font-bold mb-8 px-2">ALL THINGS</div>
      <nav className="space-y-1">
        {navItems.map(({ to, label }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) =>
              `block px-3 py-2 rounded text-sm font-medium transition-colors ${
                isActive
                  ? 'bg-federal-700 text-white'
                  : 'text-gray-300 hover:bg-federal-800 hover:text-white'
              }`
            }
          >
            {label}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}
