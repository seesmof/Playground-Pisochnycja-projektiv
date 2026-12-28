"use client";

import React, { useState } from "react";

export default function IndexPage() {
  const [userName, setUserName] = useState<string>("");
  const [names, setNames] = useState<string[]>([]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    if (!userName) {
      console.error("No name provided.");
      return;
    }

    setNames([...names, userName]);
    setUserName("");
  };

  return (
    <div className="p-5">
      <form className="flex gap-3" onSubmit={handleSubmit}>
        <input
          className="input w-full"
          type="text"
          name="nameInput"
          id="nameInput"
          value={userName}
          onChange={(e) => setUserName(e.target.value)}
          placeholder="Ім'я користувача для додавання..."
        />
        <button className="btn">Додати</button>
      </form>
    </div>
  );
}
