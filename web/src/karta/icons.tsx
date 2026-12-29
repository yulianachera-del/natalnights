/** Рухомі значки стихій і хрестів. */
import type { ReactNode } from 'react';
import type { Element } from '../lib/astrology.ts';
import type { Modality } from '../server/reading/facts.ts';

/** Кольори — змінні картки: --light, --dark, --c. */
const ELEMENTS: Record<Element, ReactNode> = {
  fire: (
    <g fill="var(--light)" stroke="var(--dark)" strokeLinejoin="round">
      <path className="ic-flame" d="M32 6c3 10 14 15 14 30a14 14 0 0 1-28 0c0-8 5-12 7-18 2 5 4 7 7 8-1-8-2-13 0-20z" strokeWidth="2.2" />
      <path className="ic-flame ic-inner" d="M32 30c2 5 7 7 7 13a7 7 0 0 1-14 0c0-4 3-6 4-9 1 2 2 3 3 3z" fill="#fff6ee" strokeWidth="1.8" />
    </g>
  ),
  earth: (
    <g stroke="var(--dark)" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M4 54 22 26l10 14 8-10 20 24z" fill="var(--light)" />
      <g className="ic-sprout"><path d="M46 30v-12" /><path d="M46 22c-6 0-9-4-9-8 5 0 9 3 9 8zM46 19c5 0 8-3 8-7-4 0-8 3-8 7z" fill="#e9f1df" strokeWidth="1.8" /></g>
      <path d="M2 56h60" />
    </g>
  ),
  air: (
    <>
      <g fill="none" stroke="var(--dark)" strokeWidth="2.4" strokeLinecap="round">
        <path className="ic-wind" d="M6 22h34a7 7 0 1 0-7-7" /><path className="ic-wind" d="M6 34h46a7 7 0 1 1-7 7" /><path className="ic-wind" d="M6 46h22a6 6 0 1 1-6 6" />
      </g>
      <circle cx="50" cy="16" r="3" fill="var(--light)" /><circle cx="56" cy="30" r="2" fill="var(--light)" />
    </>
  ),
  water: (
    <g fill="none" stroke="var(--dark)" strokeLinecap="round">
      <path d="M32 6C24 18 16 26 16 37a16 16 0 0 0 32 0C48 26 40 18 32 6z" fill="var(--light)" strokeWidth="2.2" strokeLinejoin="round" />
      <path className="ic-wave" d="M8 58c4-3 8-3 12 0s8 3 12 0 8-3 12 0 8 3 12 0 8-3 12 0" strokeWidth="1.8" />
      <path d="M25 36c0 5 3 8 7 9" stroke="#fff" strokeWidth="2.4" />
    </g>
  ),
};
const MODALITIES: Record<Modality, ReactNode> = {
  cardinal: <path className="ic-rise" d="M10 40 32 14l22 26M32 16v34" strokeLinejoin="round" />,
  fixed: <><rect x="14" y="14" width="36" height="36" rx="6" /><circle className="ic-pulse" cx="32" cy="32" r="6" fill="var(--c)" stroke="none" /></>,
  mutable: <path className="ic-turn" d="M14 26a18 18 0 0 1 32-6M50 38a18 18 0 0 1-32 6M46 10v10H36M18 54V44h10" />,
};
export const ElementIcon = ({ element, className }: { element: Element; className: string }) => <svg className={className} viewBox="0 0 64 64" aria-hidden="true">{ELEMENTS[element]}</svg>;
export const ModalityIcon = ({ modality, className }: { modality: Modality; className: string }) => (
  <svg className={className} viewBox="0 0 64 64" fill="none" stroke="var(--c)" strokeWidth="5" strokeLinecap="round" aria-hidden="true">{MODALITIES[modality]}</svg>
);
