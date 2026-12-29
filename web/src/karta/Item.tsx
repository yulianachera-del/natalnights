/** Пункти й розділи тлумачення: заголовок, текст, образ, поради й пояснення «Чому так?». */
import { type ReactNode, useContext, useState } from 'react';
import { fill } from '../lib/text.ts';
import type { Item as ItemData, Section as SectionData, Why as WhyData } from '../server/karta/view.ts';
import { Balance } from './Balance.tsx';
import { PlaceContext, useKarta, useUi } from './context.ts';
import { favorites, findFavorite, toggleFavorite } from './saved.ts';
import { plain, sentencesOf } from './paragraphs.ts';
import { Art, Pieces, Sentences } from './text.tsx';

const EXCERPT = 220;
export const excerptOf = ({ paragraphs }: ItemData) => {
  const text = paragraphs.filter(({ mode }) => mode !== 'short').slice(0, 2).map(({ sentences }) => sentences.map(({ pieces }) => plain(pieces)).join('')).join(' ');
  return text.length <= EXCERPT ? text : `${text.slice(0, EXCERPT).replace(/\s+\S*$/, '')}…`;
};

function Star({ item, section }: { item: ItemData; section: string }) {
  const { favorites: T } = useUi();
  const { chart } = useKarta();
  const { view, context } = useContext(PlaceContext)!;
  const one = { chart: chart.id, view, item: item.key, context, section, title: item.title, excerpt: excerptOf(item) };
  const on = findFavorite(favorites.use(), one) !== undefined;
  return (
    <button type="button" className={`nc-fav-star ${on ? 'nc-fav-on' : ''}`} aria-pressed={on} title={on ? T.remove : T.add} aria-label={`${on ? T.remove : T.add}: ${item.title}`}
      onClick={() => toggleFavorite(one)} />
  );
}
export function Why({ facts, rule }: WhyData) {
  const { read: T } = useUi();
  return (
    <details className="nc-why">
      <summary>{T.why}</summary>
      <div className="nc-why-body">
        <ul>{facts.map((line, i) => <li key={i}><Pieces pieces={line} /></li>)}</ul>
        {rule && <div className="nc-why-rule"><b>{T.rule}</b> {rule}</div>}
        <div className="nc-why-note">{T.whyNote}</div>
      </div>
    </details>
  );
}

/** section — назва розділу для «Обраного»; без неї зірочки немає. */
export function Item({ item, section, first = false, children }: { item: ItemData; section?: string; first?: boolean; children?: ReactNode }) {
  const { read: T } = useUi();
  const short = useContext(PlaceContext)?.short ?? false;
  const { heading, badge, strong, position, list, image, steps, why } = item;
  const paragraphs = item.paragraphs.filter((x) => sentencesOf(x, short).length > 0);
  return (
    <article className={`nc-item ${first ? 'nc-first' : ''} ${strong ? 'nc-strong' : ''}`} data-key={item.key}>
      {section !== undefined && <Star item={item} section={section} />}
      <h3 className="nc-title"><Pieces pieces={heading} />{badge && <span className="nc-badge">{badge}</span>}</h3>
      {position && <p className="nc-position"><Pieces pieces={position} /></p>}
      {children}
      {list ? <ul className="nc-text">{paragraphs.map((x, i) => <li key={i}><Sentences of={x} short={short} /></li>)}</ul>
        : paragraphs.map((x, i) => <p key={i} className="nc-text nc-para"><Sentences of={x} short={short} /></p>)}
      {image && <p className="nc-image">{image.art && <span className="nc-image-pic"><Art svg={image.art} size={24} /></span>}<span>{T.image}: {image.text}</span></p>}
      {steps.length > 0 && (
        <div className="nc-steps">
          <div className="nc-steps-title">{T.steps}</div>
          <ul>{steps.map(({ label, pieces }, i) => <li key={i}>{label && <b>{label}: </b>}<Pieces pieces={pieces} /></li>)}</ul>
        </div>
      )}
      {why && <Why {...why} />}
    </article>
  );
}

const TOC_FROM = 3;
/** Зміст угорі розділу; на телефоні спершу згорнутий. */
function Contents({ items }: { items: ItemData[] }) {
  const { read: T } = useUi();
  const { open, route, data: _ } = useKarta();
  const [wide] = useState(() => matchMedia('(min-width: 641px)').matches);
  return (
    <details className="nc-toc" open={wide}>
      <summary>{T.inStep} · {items.length}</summary>
      <ol>{items.map(({ key, title }) => (
        <li key={key}><a className="nc-toc-link" href={`#${key}`} onClick={(event) => {
          event.preventDefault();
          open({ view: route.view, item: key });
        }}>{title}</a></li>
      ))}</ol>
    </details>
  );
}

function Items({ section: { items, showFirst = items.length, title } }: { section: SectionData }) {
  const { read: T } = useUi();
  const one = (item: ItemData, i: number) => <Item key={item.key} item={item} section={title} first={i === 0} />;
  const rest = items.slice(showFirst);
  return (
    <>
      {items.slice(0, showFirst).map(one)}
      {rest.length > 0 && (
        <details className="nc-more">
          <summary><span className="nc-more-open">{fill(T.more, { n: rest.length })}</span><span className="nc-more-close">{T.less}</span></summary>
          {rest.map((item, i) => one(item, i + 1))}
        </details>
      )}
    </>
  );
}
/** children — сітка чи схема між вступом і пунктами. */
export function Section({ section, heading, children }: { section: SectionData; heading?: string; children?: ReactNode }) {
  const { intro, items, empty, minor, balance } = section;
  return (
    <section className="nc-panel">
      {heading && <h2 className="nc-subhead">{heading}</h2>}
      {items.length >= TOC_FROM && <Contents items={items} />}
      {intro && <p className="nc-intro">{intro}</p>}
      {balance && <Balance {...balance} />}
      {children}
      {empty && <p className="nc-muted"><Pieces pieces={empty} /></p>}
      <Items section={section} />
      {minor && (
        <div className="nc-minor">
          <h2 className="nc-subhead">{minor.title}</h2>
          {minor.intro && <p className="nc-intro">{minor.intro}</p>}
          {minor.empty && <p className="nc-muted"><Pieces pieces={minor.empty} /></p>}
          <Items section={minor} />
        </div>
      )}
    </section>
  );
}
