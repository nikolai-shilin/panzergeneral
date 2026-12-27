import { Sofia_Sans, Sofia_Sans_Extra_Condensed } from 'next/font/google';
import './globals.css';

const body = Sofia_Sans({ subsets: ['latin', 'latin-ext'], variable: '--body', display: 'swap' });
const head = Sofia_Sans_Extra_Condensed({ subsets: ['latin', 'latin-ext'], weight: ['600', '800'], variable: '--head', display: 'swap' });
const text = 'A turn-based 3D wargame of the Second World War on real terrain: 144 battles in twelve campaigns and nine shorter ones that follow a single army, from Poland in 1939 to Berlin in 1945.';
export const metadata = { title: 'Hard Ground', description: text, other: { 'claude:search': text } };
export const viewport = { width: 'device-width', initialScale: 1, viewportFit: 'cover', themeColor: '#1f2224' };
export default function Layout({ children }) { return <html lang="en" className={`${body.variable} ${head.variable}`}><body>{children}</body></html>; }
