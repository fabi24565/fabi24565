# Acme GmbH Website

Mehrseitige Unternehmens-Website auf Basis von Next.js (App Router) und Tailwind CSS.

## Setup

```bash
npm install
npm run dev
```

Die Seite läuft anschließend auf [http://localhost:3000](http://localhost:3000).

## Skripte

- `npm run dev` – Entwicklungsserver
- `npm run build` – Produktions-Build
- `npm run start` – Produktionsserver
- `npm run lint` – Linter

## Seiten

- `/` – Startseite mit Hero und Features
- `/ueber-uns` – Über das Unternehmen
- `/services` – Übersicht der Angebote
- `/kontakt` – Kontaktinformationen und Formular

## Struktur

```
app/                # Next.js App Router Seiten + Layout
components/         # Wiederverwendbare UI-Komponenten (Navbar, Footer)
tailwind.config.ts  # Tailwind-Konfiguration mit Marken-Farben
```

Alle Inhalte (Firmenname, Adresse, Texte) sind Platzhalter und können
in den jeweiligen `page.tsx`-Dateien angepasst werden.
