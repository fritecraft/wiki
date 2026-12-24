# Wiki de Fritecraft

Wiki public du serveur Minecraft Fritecraft : https://wiki.fritecraft.fr

- Site statique [Astro Starlight](https://starlight.astro.build) : pages Markdown dans `src/content/docs/`.
- Les sections générées (objets, armes, adorations, rangs, talents, boutiques, succès) viennent des scripts de `generators/`, lancés en local : leurs pages et icônes sont commitées.
- `generators/gen_metiers.py` : section « Métiers » (présentation et une page par métier), lue dans les réglages de fritejobs (`code/fritejobs/src/main/resources`), images tirées des aperçus de `documents/decorations-metiers`. À relancer après chaque changement des métiers.
- `generators/gen_adorations.py` : section « Adorations » (offrandes, bénédiction et matériaux d'autel de chaque divinité), lue dans les réglages de fritegods (`code/fritegods`). La page « Adorations » de la section Fritecraft est écrite à la main : la relire quand ces réglages changent.
- `generators/gen_talents.py` : section « Talents » (présentation, 17 pages de talents, XP au combat), lue dans la **config mcMMO du serveur Test** (`experience.yml`, `skillranks.yml`, `advanced.yml`, `potions.yml`, trésors ; variable `MCMMO_DIR` pour un autre dossier) et dans `code/adorations/adorations.yml` (favoris des divinités). À relancer après toute modification de la config mcMMO ou des favoris, puis commit + push. Les noms, descriptions et icônes de talents sont dans le script.
- `generators/gen_succes.py` : section « Succès » (présentation et une page par divinité), lue dans le contenu de fritequests du serveur Test (`contenu/succes.yml`). À relancer après chaque passage de `outils/succes_depuis_datapack.py` (dépôt fritequests), puis commit + push. Ni récompenses ni succès cachés.
- `generators/gen_structures.py` : section « Structures » (présentation et une page par famille, avec les images), en **brouillon** tant que `--publier` n'est pas donné ; données et images : `generators/data/structures.json` et `public/pages/structures/`, produites par `code/rendu-structures/export_wiki.py` (seulement les structures présentes dans le monde ressources).
- `generators/gen_monde_ressources.py` : page « Ressources du monde » (minerais, générateurs, butin, structures), en **brouillon** (`draft: true`, absente du site) jusqu'à validation du monde mesuré ; données : `generators/data/stats_monde_ressources.json`, produites par `code/worldgen/stats_monde.py`. Publier : relancer avec `--publier`.

## Hébergement

Depuis le 30/11/2026, le wiki est servi par Cloudflare Workers (Worker `fritecraft-wiki`, fichiers statiques, voir `wrangler.jsonc`). Workers Builds reconstruit et met en ligne le wiki à chaque push sur `main` : publier = commit + push, en ligne une à deux minutes plus tard.

Adresse de test : https://fritecraft-wiki.fritecraft.workers.dev

Le `Dockerfile`, `nginx.conf`, `docker-compose.yml` et `deploy.sh` correspondent à l'ancien hébergement sur le serveur (conteneur nginx derrière le tunnel Cloudflare), gardé en secours.
