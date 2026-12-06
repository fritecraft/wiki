# Wiki de Fritecraft

Wiki public du serveur Minecraft Fritecraft : https://wiki.fritecraft.fr

- Site statique [Astro Starlight](https://starlight.astro.build) : pages Markdown dans `src/content/docs/`.
- Les sections générées (objets, armes, adorations, rangs, boutiques, progrès) viennent des scripts de `generators/`, lancés en local : leurs pages et icônes sont commitées.
- `generators/gen_monde_ressources.py` : page « Ressources du monde » (minerais, générateurs, butin, structures), en **brouillon** (`draft: true`, absente du site) jusqu'à validation du monde mesuré ; données : `generators/data/stats_monde_ressources.json`, produites par `code/worldgen/stats_monde.py`. Publier : relancer avec `--publier`.

## Hébergement

Depuis le 30/11/2026, le wiki est servi par Cloudflare Workers (Worker `fritecraft-wiki`, fichiers statiques, voir `wrangler.jsonc`). Workers Builds reconstruit et met en ligne le wiki à chaque push sur `main` : publier = commit + push, en ligne une à deux minutes plus tard.

Adresse de test : https://fritecraft-wiki.fritecraft.workers.dev

Le `Dockerfile`, `nginx.conf`, `docker-compose.yml` et `deploy.sh` correspondent à l'ancien hébergement sur le serveur (conteneur nginx derrière le tunnel Cloudflare), gardé en secours.
