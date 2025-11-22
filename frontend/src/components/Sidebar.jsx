// src/components/Sidebar.jsx
import React, { useState } from "react";
import { NavLink, Link } from "react-router-dom";
import { FiMenu, FiX, FiBook, FiHome, FiSun, FiMoon } from "react-icons/fi";

export default function Sidebar({ theme = "dark", setTheme, mood = "Low" }) {
  const [open, setOpen] = useState(false);

  const moodColor = () => {
    if (mood === "Urgent") return "bg-red-700";
    if (mood === "High") return "bg-red-600";
    if (mood === "Medium") return "bg-amber-500";
    return "bg-green-600";
  };

  return (
    <>
      {/* Mobile toggle button */}
      <button
        onClick={() => setOpen(true)}
        className="lg:hidden fixed top-4 left-4 z-50 p-2 bg-slate-800 text-white rounded-md shadow-md"
      >
        <FiMenu size={22} />
      </button>

      {/* Sidebar */}
      <div
        className={`
          fixed top-0 left-0 h-full w-64 bg-slate-900 border-r border-slate-800 
          transform ${open ? "translate-x-0" : "-translate-x-full"} 
          lg:translate-x-0 lg:static transition-transform duration-300 z-40
        `}
      >
        <div className="flex items-center justify-between px-5 py-4 border-b border-slate-800">
          <Link to="/" className="text-lg font-semibold text-white">
            AI Counseling
          </Link>

          {/* Close button mobile */}
          <button
            onClick={() => setOpen(false)}
            className="lg:hidden text-white"
          >
            <FiX size={22} />
          </button>
        </div>

        {/* Mood badge */}
        <div className="px-5 py-4">
          <span
            className={`inline-block px-3 py-1 rounded-md text-xs font-semibold text-white ${moodColor()}`}
          >
            Mood: {mood}
          </span>
        </div>

        {/* Navigation links */}
        <nav className="flex flex-col gap-1 px-4 mt-2">
          <NavLink
            to="/"
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-2 rounded-md text-sm ${
                isActive
                  ? "bg-sky-600 text-white"
                  : "text-slate-300 hover:bg-slate-800"
              }`
            }
          >
            <FiHome size={18} />
            Home
          </NavLink>

          <NavLink
            to="/journal"
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-2 rounded-md text-sm ${
                isActive
                  ? "bg-sky-600 text-white"
                  : "text-slate-300 hover:bg-slate-800"
              }`
            }
          >
            <FiBook size={18} />
            Journal
          </NavLink>
        </nav>

        {/* Theme toggle */}
        <div className="px-5 py-4 mt-4">
          <button
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            className="flex items-center gap-3 px-4 py-2 bg-slate-800 hover:bg-slate-700 rounded-md text-sm"
          >
            {theme === "dark" ? (
              <>
                <FiSun size={18} />
                Light Mode
              </>
            ) : (
              <>
                <FiMoon size={18} />
                Dark Mode
              </>
            )}
          </button>
        </div>
      </div>

      {/* Background Overlay (mobile) */}
      {open && (
        <div
          onClick={() => setOpen(false)}
          className="fixed inset-0 bg-black/40 backdrop-blur-sm lg:hidden z-30"
        ></div>
      )}
    </>
  );
}
