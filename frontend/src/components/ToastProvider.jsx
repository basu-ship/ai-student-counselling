// src/components/ToastProvider.jsx
import React, { createContext, useContext, useState, useCallback } from "react";
import { motion, AnimatePresence } from "framer-motion";

const ToastContext = createContext();

export function useToast() {
  return useContext(ToastContext);
}

export function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([]);

  const showToast = useCallback((message, opts = {}) => {
    const id = Date.now() + Math.random();
    const toast = {
      id,
      message,
      type: opts.type || "info",
      duration: opts.duration || 3000,
    };
    setToasts((t) => [toast, ...t]);
    if (toast.duration > 0) {
      setTimeout(() => {
        setToasts((t) => t.filter((x) => x.id !== id));
      }, toast.duration);
    }
  }, []);

  const removeToast = useCallback((id) => {
    setToasts((t) => t.filter((x) => x.id !== id));
  }, []);

  return (
    <ToastContext.Provider value={{ showToast, removeToast }}>
      {children}

      {/* Toast container (top-right) */}
      <div className="fixed top-4 right-4 z-50 flex flex-col gap-3 w-[320px] max-w-[90vw]">
        <AnimatePresence initial={false}>
          {toasts.map((t) => (
            <motion.div
              key={t.id}
              initial={{ opacity: 0, x: 30, scale: 0.98 }}
              animate={{ opacity: 1, x: 0, scale: 1 }}
              exit={{ opacity: 0, x: 30, scale: 0.98 }}
              transition={{ type: "spring", stiffness: 600, damping: 30 }}
              className={`rounded-lg shadow-lg p-3 flex justify-between items-start gap-3 ${
                t.type === "info" ? "bg-sky-600 text-white" :
                t.type === "success" ? "bg-emerald-500 text-white" :
                t.type === "danger" ? "bg-rose-600 text-white" : "bg-slate-800 text-white"
              }`}
            >
              <div className="text-sm leading-tight">{t.message}</div>
              <button
                className="ml-2 text-xs opacity-90"
                onClick={() => removeToast(t.id)}
                aria-label="dismiss"
              >
                ✕
              </button>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </ToastContext.Provider>
  );
}
