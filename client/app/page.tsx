"use client";

import { useState } from "react";

export default function IndexPage() {
  const [userName, setUserName] = useState<string>("");

  return (
    <div className="p-5">
      <form className="flex gap-3">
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
