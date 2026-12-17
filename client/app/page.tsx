export default function IndexPage() {
  return (
    <div className="bg-sky-50 min-h-screen">
      <div className="mx-auto max-w-3xl p-3">
        <div className="bg-white rounded-md outline-sky-300 p-3">
          <form className="flex gap-3">
            <input
              type="text"
              className="input flex-1"
              placeholder="Введіть ім'я користувача аби додати його до списку..."
            />
            <button className="btn">Додати</button>
          </form>
        </div>
      </div>
    </div>
  );
}
