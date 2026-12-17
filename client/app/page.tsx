"use client";

import { randomUUID } from "crypto";
import { useState } from "react";

export type TodoStatus = "todo" | "doing" | "done";

export type Todo = {
  id: string;
  content: string;
  status: TodoStatus;
};

export default function IndexPage() {
  const [todos, setTodos] = useState<Todo[]>([]);

  const createNewTodo = (content: string) => {
    setTodos([
      ...todos,
      { id: randomUUID(), content: content, status: "todo" },
    ]);
  };

  const updateTodo = (todo: Todo) => {
    let foundTodo = todos.find((t) => t.id === todo.id);
    if (foundTodo) {
      foundTodo.content = todo.content;
      foundTodo.status = todo.status;
      const updatedTodos = todos.map((t) =>
        t.id === todo.id ? (t = foundTodo) : t,
      );
      setTodos(updatedTodos);
    } else {
      console.error(`Could not find a todo with an ID of ${todo.id}`);
    }
  };

  const deleteTodo = (id: string) => {
    const updatedTodos = todos.filter((t) => t.id !== id);
    setTodos(updatedTodos);
  };

  return (
    <div className="min-h-screen bg-sky-50">
      <div className="mx-auto max-w-3xl p-3">
        <div className="bg-white p-3 rounded-md">
          <table className="table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Content</th>
                <th>Status</th>
              </tr>
            </thead>
          </table>
        </div>
      </div>
    </div>
  );
}
