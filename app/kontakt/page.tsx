export const metadata = { title: "Kontakt – Acme GmbH" };

export default function Kontakt() {
  return (
    <section className="mx-auto max-w-4xl px-6 py-20">
      <h1 className="text-4xl font-bold">Kontakt</h1>
      <p className="mt-4 text-lg text-slate-700">
        Wir freuen uns auf Ihre Nachricht.
      </p>

      <div className="mt-12 grid gap-12 sm:grid-cols-2">
        <div>
          <h2 className="text-xl font-semibold">Adresse</h2>
          <address className="mt-2 not-italic text-slate-700">
            Acme GmbH
            <br />
            Musterstraße 1
            <br />
            12345 Musterstadt
            <br />
            Deutschland
          </address>

          <h2 className="mt-8 text-xl font-semibold">Direkter Kontakt</h2>
          <p className="mt-2 text-slate-700">
            Telefon: +49 123 456789
            <br />
            E-Mail:{" "}
            <a
              href="mailto:info@acme.example"
              className="text-brand hover:underline"
            >
              info@acme.example
            </a>
          </p>
        </div>

        <form
          className="space-y-4"
          action="mailto:info@acme.example"
          method="post"
          encType="text/plain"
        >
          <div>
            <label className="block text-sm font-medium">Name</label>
            <input
              type="text"
              name="name"
              required
              className="mt-1 w-full rounded-md border border-slate-300 px-3 py-2 focus:border-brand focus:outline-none"
            />
          </div>
          <div>
            <label className="block text-sm font-medium">E-Mail</label>
            <input
              type="email"
              name="email"
              required
              className="mt-1 w-full rounded-md border border-slate-300 px-3 py-2 focus:border-brand focus:outline-none"
            />
          </div>
          <div>
            <label className="block text-sm font-medium">Nachricht</label>
            <textarea
              name="message"
              rows={5}
              required
              className="mt-1 w-full rounded-md border border-slate-300 px-3 py-2 focus:border-brand focus:outline-none"
            />
          </div>
          <button
            type="submit"
            className="rounded-md bg-brand px-6 py-2 font-medium text-white hover:bg-brand-dark"
          >
            Senden
          </button>
        </form>
      </div>
    </section>
  );
}
