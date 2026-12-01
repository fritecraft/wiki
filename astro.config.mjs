// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkBreaks from 'remark-breaks';

export default defineConfig({
  site: 'https://wiki.fritecraft.fr',
  // Wiki.js transformait chaque retour à la ligne en saut de ligne
  markdown: { remarkPlugins: [remarkBreaks] },
  // Anciennes URLs Wiki.js (avec accents) -> nouvelles
  redirects: {
    '/packs/raretés': '/packs/raretes',
    // Ancienne page des rangs (29/11/2026 : remplacée par la section Rangs)
    '/fritecraft/rangs': '/rangs/presentation/',
    // Ancienne page « Boutique » (01/12/2026 : remplacée par la présentation de la section Boutiques)
    '/fritecraft/shop': '/boutiques/',
    // Fringirl renommée Hollowgirl (01/12/2026)
    '/boutiques/fringirl': '/boutiques/hollowgirl/',
    '/adorations/fringirl': '/adorations/hollowgirl/',
  },
  integrations: [
    starlight({
      title: 'Fritecraft',
      description: 'Le wiki du serveur Minecraft Fritecraft',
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
        { label: 'Aventures', autogenerate: { directory: 'aventures' } },
        { label: 'Lore', autogenerate: { directory: 'lore' } },
        { label: 'Adorations', autogenerate: { directory: 'adorations' } },
        { label: 'Tutoriels', autogenerate: { directory: 'tutoriels' } },
        { label: 'Packs', autogenerate: { directory: 'packs' } },
        { label: 'Boutiques', autogenerate: { directory: 'boutiques' } },
        { label: 'Objets', autogenerate: { directory: 'objets' } },
        { label: 'Armes', autogenerate: { directory: 'armes' } },
        { label: 'Progrès', autogenerate: { directory: 'progres' } },
      ],
    }),
  ],
});
