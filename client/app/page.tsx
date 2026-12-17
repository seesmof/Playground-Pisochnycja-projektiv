"use client";

import { randomUUID } from "crypto";
import Link from "next/link";
import React, { useState } from "react";

export type TodoStatus = "todo" | "doing" | "done";

export type Todo = {
  id: string;
  content: string;
  status: TodoStatus;
};

const initialTodos: Todo[] = [
  {
    id: "dc3c131a-8a46-5648-9323-5e8cd28edfd7",
    content: "Finish this app",
    status: "todo",
  },
  {
    id: "e5836ca7-43b2-5de6-907f-3c9669dc97e0",
    content: "Read Galatians",
    status: "doing",
  },
  {
    id: "aac3184a-3e8d-5e14-8f26-313b98ed8557",
    content: "Finish reading the Bible",
    status: "done",
  },
];

export default function IndexPage() {
  const [todos, setTodos] = useState<Todo[]>(initialTodos);
  const [input, setInput] = useState<string>("");

  const handleNewTodo = (e: React.FormEvent) => {
    e.preventDefault();
    createNewTodo(input);
  };

  const createNewTodo = (content: string) => {
    setTodos([...todos, { id: randomUUID, content: content, status: "todo" }]);
  };

  const updateTodo = (id: string, todo: Todo) => {
    let foundTodo = todos.find((t) => t.id === id);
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
        <div className="bg-white p-5 rounded-md">
          <h1 className="font-bold text-2xl mb-3">This is a todo tracker</h1>
          <p className="text-gray-700">Enter a new todo below to add it</p>

          <form className="flex gap-3 my-7" onSubmit={handleNewTodo}>
            <input
              type="text"
              className="input flex-1"
              placeholder="Enter the content of a task you need to complete..."
            />
            <button className="btn">Add</button>
          </form>
          <table className="table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Content</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {todos.map((todo) => (
                <tr key={todo.id}>
                  <td>{todo.id}</td>
                  <td>{todo.content}</td>
                  <td
                    className={`${todo.status === "todo" ? "text-orange-700" : todo.status === "doing" ? "text-sky-700" : "text-green-700"}`}
                  >
                    {todo.status === "todo"
                      ? "Todo"
                      : todo.status === "doing"
                        ? "Doing"
                        : todo.status === "done"
                          ? "Done"
                          : "Couldn't figure that one out"}
                  </td>
                  <td className="flex gap-3">
                    <Link href={`update/${todo.id}`} className="text-blue-700">
                      Update
                    </Link>
                    <Link href={`delete/${todo.id}`} className="text-red-700">
                      Delete
                    </Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
