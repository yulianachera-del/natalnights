/** Готові тексти сервера: виділене, значки, терміни словника й посилання. */
import { type CSSProperties, type MouseEvent, type ReactNode, createElement, useContext } from 'react';
import type { Paragraph, Piece, Target } from '../server/karta/view.ts';
import { KartaContext, PrintContext, useUi } from './context.ts';
import { sentencesOf } from './paragraphs.ts';

/** Посилання всередині застосунку: справжня адреса лишається для нової вкладки. */
interface LinkProps { to: Target; back?: string; className?: string; style?: CSSProperties; label?: string; children: ReactNode }
export function Link({ to, back, className = 'nc-link', style, label, children }: LinkProps) {
  const karta = useContext(KartaContext);
  const print = useContext(PrintContext);
  if (print) return createElement(print(to) ? 'a' : 'span', { className, style, href: print(to) }, children);
  if (!karta) return children;
  const params = new URLSearchParams({ c: karta.route.chart, v: to.view });
  const onClick = (event: MouseEvent) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    karta.open(to, back);
  };
  return <a className={className} style={style} href={`?${params}`} title={label} aria-label={label} onClick={onClick}>{children}</a>;
}

const TIP_WIDTH = 300;
/** Пояснення терміна не має виходити за край екрана. */
const placeTip = ({ currentTarget }: { currentTarget: HTMLElement }) => {
  const { left } = currentTarget.getBoundingClientRect();
  const width = Math.min(TIP_WIDTH, innerWidth * .75);
  currentTarget.style.setProperty('--tip-left', `${Math.min(0, innerWidth - 16 - width - left)}px`);
};
function Term({ index, children }: { index: number; children: ReactNode }) {
  const term = useUi().glossary?.terms[index];
  if (!term) return children;
  return <span className="nc-term" tabIndex={0} data-tip={term.tip} onMouseEnter={placeTip} onFocus={placeTip}>{children}</span>;
}
export const Glyph = ({ children }: { children: string }) => <span className="glyph">{children}</span>;

function Mark({ piece }: { piece: Exclude<Piece, string> }) {
  const { text, glyph, bold, term, link } = piece;
  let body: ReactNode = glyph ? <><Glyph>{glyph}</Glyph> {text}</> : text;
  if (term !== undefined) body = <Term index={term}>{body}</Term>;
  if (link) body = <Link to={link}>{body}</Link>;
  return bold ? <b>{body}</b> : body;
}
export const Pieces = ({ pieces }: { pieces: readonly Piece[] }) => pieces.map((piece, i) => (typeof piece === 'string' ? piece : <Mark key={i} piece={piece} />));

export const Sentences = ({ of, short = false }: { of: Paragraph; short?: boolean }) => sentencesOf(of, short).map(({ pieces, bold }, i) => (
  <span key={i} className={bold && 'nc-gist'}><Pieces pieces={pieces} /></span>
));
/** Малюнок образу чи символу. */
export const Art = ({ svg, size, label }: { svg: string; size: number; label?: string }) => (
  <svg className="nc-art" viewBox="0 0 64 64" width={size} height={size} role={label ? 'img' : undefined} aria-label={label} aria-hidden={!label} dangerouslySetInnerHTML={{ __html: svg }} />
);
