/** Кольори картинки: нічне небо й перлинний ранок; стихія задає колір сяйва. */
import type { Element } from '../lib/astrology.ts';

export type ShareTheme = 'dark' | 'light';
export interface Look {
  from: string; to: string; ink: string; muted: string; line: string; divider: string; brand: string; card: string;
  /** Колір сяйва, коли переважної стихії немає. */
  even: string;
  hard: string;
  elements: Record<Element, string>;
  nebulae: readonly string[];
  stars: readonly string[];
  /** Непрозорість: туманності, зорі (від і до), сектори знаків (звичайний і переважної стихії), середина кола, сяйво тла, сяйво написів. */
  alpha: { nebula: number; star: readonly [number, number]; sector: number; lead: number; disc: number; glow: number; text: number };
}
export const LOOKS: Record<ShareTheme, Look> = {
  dark: {
    from: '#17143a', to: '#0a0920', ink: '#f4f1ff', muted: '#b9b3dc', line: '#3d3a72', divider: '#8f89d6', brand: '#f0b955', card: 'rgba(32,28,78,.6)', even: '#ff9ec4', hard: '#ff7a8a',
    elements: { fire: '#ff7a5c', earth: '#f5bf5a', air: '#c39bff', water: '#4cc3ff' },
    nebulae: ['#7a55f0', '#e0559f', '#2f7cf0', '#9b4fd8', '#e08a4f'], stars: ['#ffffff', '#ffe7b3', '#d6ccff', '#bfe3ff'],
    alpha: { nebula: 0.42, star: [0.35, 0.95], sector: 0.26, lead: 0.55, disc: 0.35, glow: 0.3, text: 0.67 },
  },
  light: {
    from: '#fbf6f0', to: '#f1e5ef', ink: '#2b2238', muted: '#6e6380', line: '#e0d2df', divider: '#ffffff', brand: '#8a3f16', card: 'rgba(255,255,255,.72)', even: '#d65a8c', hard: '#e0546a',
    elements: { fire: '#e4573d', earth: '#d48a12', air: '#8a63e6', water: '#1c9fe6' },
    nebulae: ['#f8b98f', '#cdb3f7', '#f3a6c0', '#a9d8f7', '#f7d28f'], stars: ['#c99434', '#a98be8', '#e59ab0', '#d8a85a'],
    alpha: { nebula: 0.52, star: [0.4, 0.85], sector: 0.14, lead: 0.45, disc: 0.5, glow: 0.25, text: 0.4 },
  },
};
