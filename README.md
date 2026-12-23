# OpenNews Radar (OpeRadarNews)

An independent, lightweight RSS/Atom monitoring prototype for journalists. Python 3.10+, standard library only.

## Usage / Uso

`python radar.py https://example.org/feed.xml --db radar.sqlite`

Replace the illustrative URL with an authorized public feed. Run periodically with your scheduler. New URLs are emitted as JSON lines; previously recorded URLs are skipped. Feed failures are reported separately and return a nonzero exit status. Headlines are leads, not verified news. No automatic publishing.

Sustituye la URL ilustrativa por una fuente RSS pública autorizada. Ejecuta periódicamente. Las novedades salen en JSON; los enlaces registrados no se repiten. Los titulares requieren verificación editorial.

## Tests / Pruebas

`python -m unittest discover -s tests`

## Limitations / Límites

Prototype: URL-based deduplication only; no semantic clustering, Slack, Sheets or delivery guarantees yet. A crash between database commit and output may lose an alert. Only use trusted feed URLs on a local machine; not designed as a public network service. Respect source terms and copyright. No credentials or private newsroom data included.

## Contributions

Issues and pull requests welcome. Please include reproducible tests. MIT license; see LICENSE.
