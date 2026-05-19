export const metadata = { title: "Über uns – Acme GmbH" };

export default function UeberUns() {
  return (
    <section className="mx-auto max-w-4xl px-6 py-20">
      <h1 className="text-4xl font-bold">Über uns</h1>
      <p className="mt-6 text-lg text-slate-700">
        Die Acme GmbH wurde im Jahr 2004 gegründet und beschäftigt heute über
        80 Mitarbeitende an drei Standorten. Wir verstehen uns als
        verlässlicher Partner für mittelständische Unternehmen und
        Konzerne.
      </p>

      <h2 className="mt-12 text-2xl font-semibold">Unsere Mission</h2>
      <p className="mt-4 text-slate-700">
        Wir entwickeln Lösungen, die einfach funktionieren – pragmatisch,
        nachhaltig und auf den langfristigen Erfolg unserer Kunden
        ausgerichtet.
      </p>

      <h2 className="mt-12 text-2xl font-semibold">Unsere Werte</h2>
      <ul className="mt-4 list-disc space-y-2 pl-6 text-slate-700">
        <li>Transparenz in der Zusammenarbeit</li>
        <li>Qualität vor Quantität</li>
        <li>Verantwortung gegenüber Kunden und Umwelt</li>
      </ul>
    </section>
  );
}
