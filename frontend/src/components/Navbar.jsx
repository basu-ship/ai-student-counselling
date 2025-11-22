// src/components/Navbar.jsx
import React from "react";
import { Link, NavLink } from "react-router-dom";

export default function Navbar({ theme, setTheme }) {
  return (
    <header className="sticky top-0 z-50 bg-slate-900/70 dark:bg-slate-900/70 backdrop-blur-md border-b border-slate-800 w-full">
      <div className="max-w-[1400px] mx-auto flex items-center justify-between px-6 py-3 text-white">

        {/* Logo */}
        <Link to="/" className="text-xl font-bold tracking-wide">
          AI Counselling
        </Link>

        {/* Navigation */}
        <nav className="flex items-center gap-6 text-sm">
          <NavLink
            to="/"
            className={({ isActive }) =>
              isActive
                ? "text-sky-400 font-medium"
                : "text-slate-300 hover:text-white"
            }
          >
            Home
          </NavLink>

          {/* Removed Journal */}
          {/* Removed Mood Badge */}

          {/* Theme Toggle */}
          <button
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            className="px-3 py-1 rounded-md 
              bg-slate-200 text-gray-900 
              dark:bg-slate-800 dark:text-slate-100 
              hover:bg-slate-300 dark:hover:bg-slate-700 text-xs transition"
          >
            {theme === "dark" ? "Light" : "Dark"}
          </button>
        </nav>
      </div>
    </header>
  );
}
