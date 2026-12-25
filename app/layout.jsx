import { Saira_Stencil, Sofia_Sans, Sofia_Sans_Extra_Condensed } from 'next/font/google';
import './globals.css';

const body = Sofia_Sans({ subsets: ['latin', 'latin-ext'], variable: '--body', display: 'swap' });
const head = Sofia_Sans_Extra_Condensed({ subsets: ['latin', 'latin-ext'], weight: ['600', '800'], variable: '--head', display: 'swap' });
const sign = Saira_Stencil({ subsets: ['latin'], weight: '800', variable: '--sign', display: 'swap' });
const text = 'A turn-based 3D wargame of the Second World War on real terrain: three campaigns of four battles each, from Kursk to Kharkov, in Normandy and in the Ardennes.';
export const metadata = { title: 'Hard Ground', description: text, other: { 'claude:search': text } };
export const viewport = { width: 'device-width', initialScale: 1, viewportFit: 'cover', themeColor: '#2a3325' };
export default function Layout({ children }) { return <html lang="en" className={`${body.variable} ${head.variable} ${sign.variable}`}><body>{children}</body></html>; }
