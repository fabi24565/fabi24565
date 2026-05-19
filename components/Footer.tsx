export default function Footer() {
  return (
    <footer className="mt-24 border-t border-slate-200 bg-slate-50">
      <div className="mx-auto max-w-6xl px-6 py-10 text-sm text-slate-600">
        <div className="flex flex-col items-start justify-between gap-4 sm:flex-row">
          <p>© {new Date().getFullYear()} Acme GmbH. Alle Rechte vorbehalten.</p>
          <p>Musterstraße 1 · 12345 Musterstadt</p>
        </div>
      </div>
    </footer>
  );
}
