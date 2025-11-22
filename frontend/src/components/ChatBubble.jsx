// src/components/ChatBubble.jsx
import React from "react";
import { motion } from "framer-motion";
import { HiOutlineUser, HiOutlineUserCircle } from "react-icons/hi";

export default function ChatBubble({ message }) {
  const isUser = message.role === "user";
  const time = message.time || "";

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: 10 }}
      className={`flex items-start gap-2 ${
        isUser ? "justify-end" : "justify-start"
      } mb-4`}
    >
      {/* Avatar (Assistant) */}
      {!isUser && (
        <div className="flex-shrink-0 text-slate-400 dark:text-slate-300">
          <HiOutlineUserCircle size={28} />
        </div>
      )}

      {/* Message Bubble */}
      <motion.div
        initial={{ scale: 0.98 }}
        animate={{ scale: 1 }}
        transition={{ type: "spring", stiffness: 300, damping: 20 }}
        className={`max-w-[75%] px-4 py-2 rounded-xl whitespace-pre-line shadow-md
          ${
            isUser
              ? "bg-sky-500 text-white dark:bg-sky-600"
              : "bg-slate-200 text-gray-900 dark:bg-slate-700 dark:text-slate-100"
          }`}
      >
        {/* Text */}
        {message.text}

        {/* Time */}
        <div className="flex justify-end mt-2 opacity-60 text-xs">
          {time}
        </div>
      </motion.div>

      {/* Avatar (User) */}
      {isUser && (
        <div className="flex-shrink-0 text-slate-400 dark:text-slate-300">
          <HiOutlineUser size={26} />
        </div>
      )}
    </motion.div>
  );
}
