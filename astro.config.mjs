// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkBreaks from 'remark-breaks';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

// Empreinte de l'image d'aperçu : Discord garde en cache l'image d'une adresse, donc l'adresse change avec l'image.
const versionApercu = createHash('md5').update(readFileSync('public/apercu-wiki.jpg')).digest('hex').slice(0, 8);

export default defineConfig({
  site: 'https://wiki.fritecraft.fr',
  // Wiki.js transformait chaque retour à la ligne en saut de ligne
  markdown: { remarkPlugins: [remarkBreaks] },
  // Anciennes URLs Wiki.js (avec accents) -> nouvelles
  redirects: {
    '/packs/raretés': '/packs/raretes',
    // Ancienne page des rangs (29/11/2026 : remplacée par la section Rangs)
    '/fritecraft/rangs': '/rangs/presentation/',
    // Ancienne page « Les Talents » (06/12/2026 : remplacée par la section Talents)
    '/fritecraft/talents': '/talents/',
    // Ancienne page « Boutique » (01/12/2026 : remplacée par la présentation de la section Boutiques)
    '/fritecraft/shop': '/boutiques/',
    // Fringirl renommée Hollowgirl (01/12/2026)
    '/boutiques/fringirl': '/boutiques/hollowgirl/',
    '/adorations/fringirl': '/adorations/hollowgirl/',
    // Section Progrès remplacée par la section Succès (23/12/2026)
    '/progres': '/succes/',
    '/progres/nuggetsgirl': '/succes/nuggetsgirl/',
    '/progres/fritegirl': '/succes/fritegirl/',
    '/progres/hamburgirl': '/succes/hamburgirl/',
    '/progres/soupegirl': '/succes/soupegirl/',
    '/progres/sodagirl': '/succes/sodagirl/',
    '/progres/candygirl': '/succes/candygirl/',
    '/progres/flurrygirl': '/succes/flurrygirl/',
    '/progres/chocogirl': '/succes/chocogirl/',
    // Plugin des îles renommé friteiles → fritelands (12/12/2026)
    '/plugins/friteiles': '/plugins/fritelands/',
  },
  integrations: [
    starlight({
      title: 'Fritecraft',
      description: 'Le wiki du serveur Minecraft Fritecraft',
      // Image d'aperçu des liens partagés (générée par outils/logo/apercu.py du dépôt site)
      head: [
        { tag: 'meta', attrs: { property: 'og:image', content: `https://wiki.fritecraft.fr/apercu-wiki.jpg?v=${versionApercu}` } },
        { tag: 'meta', attrs: { property: 'og:image:width', content: '1200' } },
        { tag: 'meta', attrs: { property: 'og:image:height', content: '630' } },
        { tag: 'meta', attrs: { property: 'og:image:alt', content: 'Wiki de Fritecraft, serveur Minecraft semi-RP' } },
        { tag: 'meta', attrs: { name: 'twitter:card', content: 'summary_large_image' } },
      ],
      // Thème Fritecraft : logo (pomme de terre cuite), sombre par défaut, styles dans src/styles/fritecraft.css
      logo: { src: './src/assets/theme/logo.png', alt: '' },
      favicon: '/favicon.png',
      components: {
        ThemeProvider: './src/components/ThemeProvider.astro',
        // Pied de page avec le lien vers les mentions légales (fritecraft.fr)
        Footer: './src/components/Footer.astro',
      },
      defaultLocale: 'root',
      locales: { root: { label: 'Français', lang: 'fr' } },
      social: [
        { icon: 'discord', label: 'Discord', href: 'https://discord.gg/GB8NwEBWkY' },
        { icon: 'github', label: 'GitHub', href: 'https://github.com/fritecraft' },
      ],
      customCss: ['./src/styles/items.css', './src/styles/fritecraft.css'],
      editLink: { baseUrl: 'https://github.com/fritecraft/wiki/edit/main/' },
      sidebar: [
        // Classe fc-accueil : icône de l'entrée dans le menu (src/styles/fritecraft.css)
        { label: 'Accueil', link: '/', attrs: { class: 'fc-accueil' } },
        { label: 'Fritecraft', autogenerate: { directory: 'fritecraft' } },
        { label: 'Rangs', autogenerate: { directory: 'rangs' } },
        {
          label: 'Talents',
          items: [
            { label: 'Présentation', link: '/talents/' },
            { label: 'Combat', autogenerate: { directory: 'talents/combat' } },
            { label: 'Récolte', autogenerate: { directory: 'talents/recolte' } },
            { label: 'Artisanat', autogenerate: { directory: 'talents/artisanat' } },
          ],
        },
        { label: 'Aventures', autogenerate: { directory: 'aventures' } },
        { label: 'Structures', autogenerate: { directory: 'structures' } },
        { label: 'Lore', autogenerate: { directory: 'lore' } },
        { label: 'Adorations', autogenerate: { directory: 'adorations' } },
        { label: 'Tutoriels', autogenerate: { directory: 'tutoriels' } },
        // Plugins écrits pour Fritecraft : une page par plugin (écrites à la main)
        { label: 'Plugins Fritecraft', autogenerate: { directory: 'plugins' } },
        { label: 'Packs', autogenerate: { directory: 'packs' } },
        { label: 'Métiers', autogenerate: { directory: 'metiers' } },
        { label: 'Boutiques', autogenerate: { directory: 'boutiques' } },
        { label: 'Objets', autogenerate: { directory: 'objets' } },
        { label: 'Armes', autogenerate: { directory: 'armes' } },
        { label: 'Succès', autogenerate: { directory: 'succes' } },
      ],
    }),
  ],
});
