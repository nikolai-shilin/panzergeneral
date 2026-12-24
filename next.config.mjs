// The game is a page that runs wholly in the browser, so Next.js writes it out as plain files (out/).
// tools/relative.mjs then makes the links in them relative, so that the folder works at any address.
const config = { output: 'export', reactStrictMode: false, images: { unoptimized: true }, devIndicators: false };
export default config;
