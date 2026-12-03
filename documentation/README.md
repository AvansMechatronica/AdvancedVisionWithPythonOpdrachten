# Bronbestanden van de documentatie

Deze map bevat de bron van de site (Sphinx + MyST-Markdown). Een push naar branch `2025` of `2026` bouwt de site opnieuw (zie `.github/workflows/documentation.yml`).

## Mappenstructuur

```
documentation/
├── index.rst            startpagina en menu (één blok per leeruitkomst)
├── conf.py              Sphinx-instellingen + doorverwijzingen voor oude adressen
├── _redirects.py        tabel oud adres -> nieuw adres
├── _static/             logo en versiekiezer
├── algemeen/            inleiding, voorbereidingen, installatie, referenties (+ images/)
├── lu1/                 LU1 Optica
│   ├── index.md         overzicht en lesvolgorde
│   ├── reader/          reader in 5 hoofdstukken (+ images/)
│   ├── practicum/       practica met Galaxy Viewer (+ images/), logboek als download
│   └── python/          Python-opdrachten
├── lu2/                 LU2 Machine Vision
│   ├── index.md         overzicht: werkcollege en practicum per onderwerp
│   ├── theorie/         opdrachten bij de werkcolleges
│   └── practicum/       practica met de Daheng-camera, template en logboek
├── lu3/                 LU3 Vision with AI
└── intern/              notities voor docenten
```

Code, templates, logboeken en uitwerkingen staan buiten deze map in `Workspace/LU1`, `Workspace/LU2` en `Workspace/LU3`.

## Afspraken

- Elke map heeft een `index.md` met een korte uitleg en een `toctree` van de pagina's in die map.
- Afbeeldingen staan in een map `images/` naast de pagina's die ze gebruiken.
- Een nieuwe pagina zet je in de juiste map en voeg je toe aan de `toctree` van de `index.md` in die map.
- Verplaats je een pagina, voeg dan in `_redirects.py` een regel toe van het oude naar het nieuwe adres.
