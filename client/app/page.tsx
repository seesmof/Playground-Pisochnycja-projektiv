export default function IndexPage() {
  return (
    // Global bacgrkound
    <div className="bg-sky-50 min-h-screen">
      {/* Global Container with a Max Width */}
      <div className="mx-auto max-w-3xl">
        <div className="bg-white rounded-md">
          <h2>Додати ім`я</h2>
          <form>
            <button type="submit">Додати</button>
          </form>
        </div>
      </div>
    </div>
  );
}
