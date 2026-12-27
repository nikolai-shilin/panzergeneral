import { Sofia_Sans, Sofia_Sans_Extra_Condensed } from 'next/font/google';
import { Analytics } from '@vercel/analytics/next';
import './globals.css';
import './menu.css';

const body = Sofia_Sans({ subsets: ['latin', 'latin-ext'], variable: '--body', display: 'swap' });
const head = Sofia_Sans_Extra_Condensed({ subsets: ['latin', 'latin-ext'], weight: ['600', '800'], variable: '--head', display: 'swap' });
const text = 'A turn-based 3D wargame of the Second World War on real terrain: 226 battles and 19 campaigns that each follow one real army, chapter by chapter, from Poland in 1939 to Berlin in 1945.';
export const metadata = { title: 'Hard Ground', description: text, other: { 'claude:search': text } };
export const viewport = { width: 'device-width', initialScale: 1, viewportFit: 'cover', themeColor: '#1f2224' };
// Counts visits with Vercel Web Analytics, without cookies. Only builds made on Vercel have it: other hosts have no address to count at.
const counted = !!process.env.VERCEL;
export default function Layout({ children }) { return <html lang="en" className={`${body.variable} ${head.variable}`}><body>{children}{counted && <Analytics />}</body></html>; }
