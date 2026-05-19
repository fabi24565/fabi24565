import Link from "next/link";

export default function Home() {
  return (
    <>
      <section className="bg-gradient-to-br from-brand to-brand-dark text-white">
        <div className="mx-auto max-w-6xl px-6 py-24 sm:py-32">
          <h1 className="text-4xl font-bold tracking-tight sm:text-6xl">
            Lösungen, die Ihr Geschäft voranbringen.
          </h1>
          <p className="mt-6 max-w-2xl text-lg text-blue-100">
            Acme GmbH unterstützt Unternehmen mit innovativen Produkten und
            individueller Beratung – seit über 20 Jahren.
          </p>
          <div className="mt-10 flex gap-4">
            <Link
              href="/services"
              className="rounded-md bg-white px-6 py-3 font-medium text-brand hover:bg-blue-50"
            >
              Unsere Services
            </Link>
            <Link
              href="/kontakt"
              className="rounded-md border border-white/40 px-6 py-3 font-medium text-white hover:bg-white/10"
            >
              Kontakt aufnehmen
            </Link>
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-6xl px-6 py-20">
        <h2 className="text-3xl font-bold">Warum Acme?</h2>
        <div className="mt-10 grid gap-8 sm:grid-cols-3">
          {[
            {
              title: "Erfahrung",
              text: "Über 20 Jahre Branchenerfahrung in komplexen Projekten.",
            },
            {
              title: "Qualität",
              text: "Höchste Standards bei jedem Schritt – zertifiziert nach ISO 9001.",
            },
            {
              title: "Partnerschaft",
              text: "Wir arbeiten Hand in Hand mit Ihnen für nachhaltige Erfolge.",
            },
          ].map((f) => (
            <div
              key={f.title}
              className="rounded-lg border border-slate-200 p-6 shadow-sm"
            >
              <h3 className="text-xl font-semibold text-brand">{f.title}</h3>
              <p className="mt-2 text-slate-600">{f.text}</p>
            </div>
          ))}
        </div>
      </section>
    </>
  );
}
