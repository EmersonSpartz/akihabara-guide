# Akihabara Experience Map

110 themed cafes, concept cafes (concafe), shisha lounges, themed bars and historic
Kanda restaurants in and around Akihabara, Tokyo. Every venue was checked as still
open as of August 2026.

**Live:** https://emersonspartz.github.io/akihabara-guide/

Each entry has its theme explained in English, opening hours, whether it serves
food / alcohol / shisha, and a direct Google Maps link.

Akihabara has 400+ concept cafes. Included here are the ones with a theme you could
describe to someone: a hospital, a prison, a convent, a bathhouse, a detective agency.

Notable closures filtered out (these still dominate blog listicles, and some still
show on Yelp, but they are gone): Gundam Cafe (2022), The Lock Up (2022), Schatz
Kiste (2020), Granvania (2019), N3331 (2024), Niku no Mansei (2024), AKB48 Cafe
(2023) and Square Enix Cafe Tokyo (2025).

## Files

- `index.html` — the page: pin map, filters (food / alcohol / shisha / open past
  midnight / top picks), and a per-card × to remove venues (saved in localStorage)
- `akihabara-map.kml` — import into Google My Maps, pre-grouped by category
- `akihabara-google-my-maps-import.csv` — same data, all columns
- `data.json` / `build.py` — source data and generator (`python3 build.py`)

Map tiles © OpenStreetMap contributors.
