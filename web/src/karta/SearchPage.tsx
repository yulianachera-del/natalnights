/** Пошук по тлумаченню відкритої карти. */
import { useDeferredValue, useEffect, useMemo, useRef, useState } from 'react';
import { fill, plural } from '../lib/text.ts';
import { useKarta, useUi } from './context.ts';
import { Notice } from './Page.tsx';
import { type Source, search } from './search.ts';
import { groupName } from './steps.ts';

export function SearchPage({ sources, query, setQuery, onLong }: { sources: Source[]; query: string; setQuery: (query: string) => void; onLong: () => void }) {
  const ui = useUi();
  const { search: T } = ui;
  const { open, short } = useKarta();
  const field = useRef<HTMLInputElement>(null);
  useEffect(() => field.current?.focus(), []);
  const wanted = useDeferredValue(query.trim());
  const { groups, hits, total, isPartial } = useMemo(() => search(sources, wanted, T!.steps), [sources, wanted, T]);
  if (!T) return null;
  const counted = (n: number, [one, few, many]: string[]) => `${n} ${plural(n, one!, few!, many!)}`;
  const missing = (['transits', 'solar', 'synastry'] as const).filter((kind) => !sources.some((x) => x.kind === kind)).map((kind) => `«${ui.steps[kind]}»`);
  const headOf = ({ entry: { kind, section } }: (typeof hits)[number]) => (kind === 'reading' ? section : `${groupName(ui, kind)} · ${section}`);
  const sections = new Set(hits.map(headOf)).size;
  return (
    <>
      <h1 className="nc-step-title">{T.title}</h1>
      <p className="nc-step-lead">{T.lead}</p>
      <div className="nc-field nc-wide"><label htmlFor="query">{T.field}</label><input ref={field} id="query" type="search" value={query} placeholder={T.placeholder} autoComplete="off" onChange={({ target }) => setQuery(target.value)} /></div>
      <div className="nc-pills" role="group" aria-label={T.topicsLabel}><span className="nc-label">{T.topicsLabel}</span>{T.topics.map((topic) => <button key={topic} type="button" aria-pressed={topic === query.trim()} onClick={() => setQuery(topic)}>{topic}</button>)}</div>
      {missing.length > 0 && <p className="nc-caption">{fill(T.notComputed, { missing: missing.join(', ') })}</p>}
      {!wanted ? <p className="nc-caption">{T.emptyQuery}</p> : !groups.length ? <Notice>{T.noTerms}</Notice> : !hits.length ? <Notice>{fill(T.nothing, { query: wanted })}</Notice> : (
        <>
          <p role="status">{fill(T.found, { items: counted(total, T.items), sections: counted(sections, T.sections) })}</p>
          {groups.map(({ word, theme }) => theme && <p key={word} className="nc-caption">{fill(T.theme, { word, related: theme.words.join(', ') })}</p>)}
          {isPartial && <p className="nc-caption">{T.partial}</p>}
          {total > hits.length && <p className="nc-caption">{fill(T.more, { shown: hits.length })}</p>}
          {hits.map((hit, i) => {
            const { entry: { view, item, section }, label, parts, inShort } = hit;
            const head = headOf(hit);
            return (
              <article key={`${view} ${item.key}`} className="nc-found">
                {(i === 0 || headOf(hits[i - 1]!) !== head) && <h2 className="nc-search-section">{head}</h2>}
                <button type="button" className="nc-found-title" title={T.open} onClick={() => {
                  if (short && !inShort) onLong();
                  open({ view, item: item.key });
                }}>{item.title || section}</button>
                <p className="nc-hit-text">{label && <span className="nc-hit-label">{label}: </span>}{parts.map(({ text, mark }, k) => (mark ? <mark key={k} className="nc-hit">{text}</mark> : text))}</p>
              </article>
            );
          })}
        </>
      )}
    </>
  );
}
