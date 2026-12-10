SECTION = {
    "key": "access",
    "title": "Ontario-first accessibility app",
    "url": "/access/",
    "summary": "An app in development for people with spinal cord injuries in Ontario. Built by ALENZA CODES. Not yet released.",
    "standalone": True,
}

PAGES = [
dict(
    url="/access/",
    slug="access",
    title="Ontario-first accessibility app",
    short="Ontario-first accessibility app",
    summary="A working name for an app in development for people with spinal cord injuries in Ontario. Built by ALENZA CODES, a Toronto product company. Not yet released, and no public demo yet.",
    keywords=["accessibility", "Ontario", "spinal cord injury", "progressive web app", "OpenStreetMap"],
    sources=[
        ("OpenStreetMap copyright", "https://www.openstreetmap.org/copyright"),
        ("Open Database License (ODbL) 1.0", "https://opendatacommons.org/licenses/odbl/1-0/"),
    ],
    body="""
ALENZA CODES, a Toronto product company, is building this app. The working name is Ontario-first accessibility app. It does not have a brand name yet.

It is for people with spinal cord injuries in Ontario.

## Status

In development. Not yet released. There is no public demo yet.

## Current work

A French and English (bilingual), offline-first progressive web app, built with React and Vite. It keeps preferences on the device. It is tested with axe and Playwright.

An open-data pipeline with about 918,512 accessibility facts, drawn from OpenStreetMap, municipal open data, transit feeds and TTC alerts. Each fact is labelled with a verification tier.

## Planned, not built

The following are planned. They are not built.

- An assistant that answers from those sourced facts.
- Photo checks for ramps and steps.
- Speech.

## Data credits

OpenStreetMap contributors (ODbL), plus municipal and transit open data.

## In French

<p lang="fr">ALENZA CODES, une entreprise de Toronto qui conçoit des produits, prépare une application d'accessibilité pensée d'abord pour l'Ontario. Elle s'adresse aux personnes ayant une lésion médullaire en Ontario. Elle n'a pas encore de nom de marque. Elle est en développement : elle n'est pas publiée, et il n'y a pas de démonstration publique. Le travail en cours est une application web progressive bilingue (français et anglais), hors ligne d'abord, faite avec React et Vite, qui garde les préférences sur l'appareil et qui est mise à l'essai avec axe et Playwright, ainsi qu'un pipeline d'environ 918\u202f512 faits sur l'accessibilité tirés d'OpenStreetMap, de données ouvertes municipales, de flux de transport en commun et d'alertes de la TTC. Chaque fait porte un niveau de vérification. Un assistant qui répond à partir de ces faits sourcés, des vérifications photo des rampes et des marches, et la parole sont prévus, et non construits.</p>
"""),
]
