// The game is a page that runs wholly in the browser, so Next.js writes it out as plain files (out/).
// tools/relative.mjs then makes the links in them relative, so that the folder works at any address.
// The salt gives every script a new name. Vercel keeps scripts by name for good, and its first builds here stored copies with the
// renamed links in them (see vercel.json); change it if stored copies are ever wrong again.
const config = { outputHashSalt: 'vercel-2', output: 'export', reactStrictMode: false, images: { unoptimized: true }, devIndicators: false };
export default config;
