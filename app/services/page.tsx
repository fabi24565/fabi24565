export const metadata = { title: "Services – Acme GmbH" };

const services = [
  {
    title: "Beratung",
    text: "Strategische Beratung für Digitalisierung und Prozessoptimierung.",
  },
  {
    title: "Softwareentwicklung",
    text: "Maßgeschneiderte Web- und Cloud-Anwendungen.",
  },
  {
    title: "Support & Wartung",
    text: "Zuverlässiger Betrieb Ihrer Systeme rund um die Uhr.",
  },
  {
    title: "Schulungen",
    text: "Praxisnahe Trainings für Ihre Teams – vor Ort oder remote.",
  },
];

export default function Services() {
  return (
    <section className="mx-auto max-w-6xl px-6 py-20">
      <h1 className="text-4xl font-bold">Unsere Services</h1>
      <p className="mt-4 text-lg text-slate-700">
        Vier Kernbereiche, in denen wir Sie unterstützen.
      </p>

      <div className="mt-12 grid gap-6 sm:grid-cols-2">
        {services.map((s) => (
          <div
            key={s.title}
            className="rounded-lg border border-slate-200 p-6 transition hover:border-brand hover:shadow-md"
          >
            <h2 className="text-xl font-semibold text-brand">{s.title}</h2>
            <p className="mt-2 text-slate-600">{s.text}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
