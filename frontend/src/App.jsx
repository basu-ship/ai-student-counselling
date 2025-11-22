// src/App.jsx
import React, { useState, useEffect } from "react";
import { Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar.jsx";
import Home from "./pages/Home.jsx";

export default function App() {
  const [theme, setTheme] = useState(() => {
    return localStorage.getItem("theme") || "dark";
  });

  useEffect(() => {
    document.documentElement.classList.toggle("dark", theme === "dark");
    localStorage.setItem("theme", theme);
  }, [theme]);

  return (
    <div className={`min-h-screen flex flex-col transition-all
  ${theme === "dark" ? "bg-slate-950 text-white" : "bg-white text-gray-900"}`}>
      <Navbar theme={theme} setTheme={setTheme} />

      <div className="flex flex-1 w-full max-w-[1400px] mx-auto px-6 py-6 gap-6">
        <main className="flex-1">
          <Routes>
            <Route path="/" element={<Home />} />
          </Routes>
        </main>
      </div>
    </div>
  );
}
