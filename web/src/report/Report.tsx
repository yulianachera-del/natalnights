/** Звіт для PDF: карта, таблиці, тлумачення й пораховані прогнози одним друкованим документом. */
import { Fragment, type ReactNode } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import italicCyrillic from '../fonts/IBMPlex-sans-italic-cyrillic.woff2?inline';
import italicLatin from '../fonts/IBMPlex-sans-italic-latin.woff2?inline';
import normalCyrillic from '../fonts/IBMPlex-sans-normal-cyrillic.woff2?inline';
import normalLatin from '../fonts/IBMPlex-sans-normal-latin.woff2?inline';
import { Balance } from '../karta/Balance.tsx';
import { PrintContext, UiContext, useUi } from '../karta/context.ts';
import { plain } from '../karta/paragraphs.ts';
import { Portrait } from '../karta/Reading.tsx';
import { PLANETS, Strip } from '../karta/Retro.tsx';
import { CompositeCard, HousesCard, LinksCard, OverviewCard } from '../karta/Synastry.tsx';
import { Art, Glyph, Link } from '../karta/text.tsx';
import { Timeline } from '../karta/Timeline.tsx';
import { cap, fill } from '../lib/text.ts';
import type { AspectRow } from '../server/karta/chart.ts';
import type { MonthPage, RetroPage, YearPage } from '../server/karta/forecasts.ts';
import type { Report } from '../server/karta/report.ts';
import type { SynastryPage } from '../server/karta/synastry.ts';
import type { ForecastPage, Item as ItemData, Part, Piece, Section as SectionData, Target, Wheel } from '../server/karta/view.ts';
import colors from '../styles/karta/colors.css?inline';
import forecastStyles from '../styles/karta/forecasts.css?inline';
import readingStyles from '../styles/karta/reading.css?inline';
import synastryStyles from '../styles/karta/synastry.css?inline';
import theme from '../styles/theme.css?inline';
import { doubleWheel, wheel as drawWheel } from '../wheel/wheel.ts';
import styles from './report.css?inline';

const idOf = ({ view, item }: Target) => (item ? `${view}/${item}` : view);
/** Chrome веде посилання PDF вище за ціль на верхнє поле аркуша, тож ціль стоїть на стільки ж нижче. */
const Anchor = ({ to }: { to: Target }) => <span className="anchor" id={idOf(to)} />;
/** Готовий малюнок кола займає всю ширину. */
const Drawing = ({ svg, note }: { svg: string; note?: string }) => <><div className="chart" dangerouslySetInnerHTML={{ __html: svg }} />{note && <p className="muted">{note}</p>}</>;
const wheelSvg = ({ chart, outer, from, aspects }: Wheel, title: string) => (outer ? doubleWheel(chart, outer, aspects, { theme: 'site', title, from }) : drawWheel(chart, aspects, { theme: 'site', title }));

/** На папері немає підказок словника; виділення теж лишаємо екранам. */
const Text = ({ of, glyphs = false }: { of: readonly Piece[]; glyphs?: boolean }) => of.map((piece, i) => {
  if (typeof piece === 'string') return piece;
  const { text, glyph, link, bold } = piece;
  const body = glyphs && glyph ? <><Glyph>{glyph}</Glyph> {text}</> : text;
  return <Fragment key={i}>{link ? <Link to={link}>{body}</Link> : bold ? <b>{body}</b> : body}</Fragment>;
});
const fullOf = ({ paragraphs }: ItemData) => paragraphs.filter(({ mode }) => mode !== 'short').map(({ sentences }) => sentences.flatMap(({ pieces }) => pieces));
/** Довгий пункт може переходити на наступний аркуш, короткий — ні. */
const LONG = 700;
const isLong = (item: ItemData) => fullOf(item).reduce((n, pieces) => n + plain(pieces).length, 0) > LONG;

interface ItemProps { item: ItemData; view: string; isUntitled?: boolean }
function Item({ item, view, isUntitled = false }: ItemProps) {
  const { read: T } = useUi();
  const { key, heading, badge, strong, position, image, steps, list, why } = item;
  const texts = fullOf(item);
  const title = !isUntitled && <b><Text of={heading} glyphs />{badge && ` (${badge})`}{strong ? '' : '. '}</b>;
  const lines: ReactNode[] = [...(position ? [position] : []), ...(list ? [] : texts)].map((pieces, i) => <Text key={i} of={pieces} />);
  if (strong || !lines.length) lines.unshift('');
  /** Назва й дати транзиту — разом із текстом. */
  const isHead = Boolean(strong ?? position);
  return (
    <div className={`item-wrap ${isLong(item) ? 'long' : ''}`}>
      <Anchor to={{ view, item: key }} />
      {lines.map((line, i) => <p key={i} className={`item ${i ? '' : isHead ? 'head' : ''} ${strong && !i ? 'strong' : ''}`}>{i === 0 && title}{line}</p>)}
      {list && <ul className="list">{texts.map((pieces, i) => <li key={i}><Text of={pieces} /></li>)}</ul>}
      {image && <p className="image">{image.art && <Art svg={image.art} size={22} />}{T.image}: {image.text}</p>}
      <Steps of={steps} />
      {why && <WhyLine of={why} />}
    </div>
  );
}
function Steps({ of }: { of: ItemData['steps'] }) {
  const { read: T } = useUi();
  if (!of.length) return null;
  return <div className="steps"><b>{T.steps}</b><ul>{of.map(({ label, pieces }, i) => <li key={i}>{label && <b>{label}: </b>}<Text of={pieces} /></li>)}</ul></div>;
}
function WhyLine({ of: { facts, rule } }: { of: NonNullable<ItemData['why']> }) {
  const { read: T } = useUi();
  const line = [...facts.map(plain), ...(rule ? [`${T.rule} ${rule}`] : [])].join('; ');
  return <p className="why"><b>{T.why.replace(/\?$/, ':')}</b> {line}{/[.!?]$/.test(line) ? '' : '.'}</p>;
}

interface SectionProps { of: Omit<SectionData, 'key'>; view: string; above?: ReactNode; isUntitled?: boolean }
function Section({ of: { title, intro, items, empty, more, balance, minor }, view, above, isUntitled }: SectionProps) {
  const head = <><h2>{title}</h2>{intro && <p className="muted">{intro}</p>}</>;
  const blocks = [
    ...(above ? [<div key="above" className="scaled">{above}</div>] : []),
    ...(empty ? [<p key="empty" className="muted"><Text of={empty} /></p>] : []),
    ...items.map((item) => <Item key={item.key} item={item} view={view} isUntitled={isUntitled} />),
    // великі картки на початку переїжджали б на новий аркуш і лишали півсторінки порожньою
    ...(balance ? [<div key="balance" className="scaled"><Balance {...balance} /></div>] : []),
    ...(more ? [<p key="more" className="item"><Text of={more} /></p>] : []),
  ];
  const [first, ...rest] = blocks;
  const isFirstLong = !above && !empty && items[0] && isLong(items[0]);
  return (
    <>
      <section className="sec">
        {isFirstLong ? <><div className="sec-head">{head}</div>{first}</> : <div className="keep">{head}{first}</div>}
        {rest}
      </section>
      {minor && <Section of={minor} view={view} />}
    </>
  );
}
/** Кожна частина звіту — з нового аркуша. */
const Chapter = ({ title, view, children }: { title: string; view: string; children: ReactNode }) => <div className="chapter"><Anchor to={{ view }} /><h1>{title}</h1>{children}</div>;
const Muted = ({ children }: { children?: string }) => children && <p className="muted">{children}</p>;

function FirstPage({ report: { title, facts, notes, texts: T, chart: { tables: { points, cusps, majors, minors }, wheelNote }, svg } }: { report: Report }) {
  const { chart: C } = useUi();
  const table = (head: string[], rows: ReactNode[][]) => <table><thead><tr>{head.map((name) => <th key={name}>{name}</th>)}</tr></thead><tbody>{rows.map((row, i) => <tr key={i}>{row.map((cell, k) => <td key={k}>{cell}</td>)}</tr>)}</tbody></table>;
  const aspects = (rows: AspectRow[]) => table([C.first, C.aspect, C.second, C.orb], rows.map(({ names, aspect, orb }) => [names[0], aspect, names[1], orb]));
  const hasHouses = cusps.length > 0;
  return (
    <>
      <h1>{title}</h1>
      <table className="facts"><tbody>{facts.map(([label, value]) => <tr key={label}><td>{label}</td><td>{value}</td></tr>)}</tbody></table>
      {notes.map((note) => <div key={note} className="note">{note}</div>)}
      <Drawing svg={svg} note={wheelNote} />
      <div className="columns" id="chart">
        <div><h2>{T.planets}</h2>{table([C.object, C.position, ...(hasHouses ? [C.house] : [])], points.map(({ name, position, house }) => [name, plain(position), ...(hasHouses ? [house] : [])]))}</div>
        <div><h2>{T.cusps}</h2>{hasHouses ? table([C.house, C.cusp], cusps.map(({ house, position }) => [house, plain(position)])) : <p className="muted">{T.noCusps}</p>}</div>
      </div>
      <h2>{T.majors}</h2>{aspects(majors)}
      {minors.length > 0 && <><h2>{T.minors}</h2>{aspects(minors)}</>}
    </>
  );
}
function Reading({ report: { texts: T, chart: { reading: { summary, portrait, sections, disclaimer } } } }: { report: Report }) {
  return (
    <Chapter title={T.reading} view="portrait">
      <p className="muted">{plain(summary)}</p>
      <div className="portrait"><Portrait {...portrait} /></div>
      {sections.map((x) => <Section key={x.key} of={x} view={x.key} />)}
      <Muted>{disclaimer}</Muted>
    </Chapter>
  );
}

/** Транзити, соляр, прогресії й сумісність. */
function Forecast({ kind, page: { title, noTime, lead, note, parts }, timelineNote, above }: { kind: string; page: ForecastPage; timelineNote: string; above?: (key: string) => ReactNode }) {
  const body = (part: Part) => {
    const view = `${kind}.${part.key}`;
    if (part.kind === 'wheel') return <Drawing svg={wheelSvg(part.wheel, part.note)} note={part.note} />;
    if (part.kind === 'text') return part.sections.map((x, i) => <Section key={x.key} of={{ ...x, title: i ? `${part.title}: ${x.title}` : part.title }} view={view} above={above?.(part.key)} />);
    return part.timelines.filter(({ timeline }) => timeline.rows.length).map(({ title: name, timeline }, i) => (
      <div key={name} className="nc-timeline">{i === 0 && <><h2>{part.title}</h2><p className="muted">{timelineNote}</p></>}<h3>{name}</h3><Timeline of={timeline} /></div>
    ));
  };
  /** Коло пари — просто перед її текстом. */
  const wheels = parts.filter(({ key }) => key === 'composite-wheel');
  const order = parts.filter((x) => !wheels.includes(x)).flatMap((x) => (x.key === 'composite' ? [...wheels, x] : [x]));
  return (
    <Chapter title={title} view={kind}>
      {lead && <p><Text of={lead} /></p>}
      <Muted>{note}</Muted>
      <Muted>{noTime}</Muted>
      {order.map((part) => <div key={part.key} className="part"><Anchor to={{ view: `${kind}.${part.key}` }} />{body(part)}</div>)}
    </Chapter>
  );
}
function Synastry({ page, timelineNote }: { page: SynastryPage; timelineNote: string }) {
  const above = (key: string) => {
    const houses = page.houses[key];
    if (houses) return <HousesCard of={houses} view={`synastry.${key}`} />;
    return { overview: <OverviewCard page={page} />, aspects: page.links.length > 0 && <LinksCard links={page.links} />, composite: <CompositeCard /> }[key];
  };
  return <Forecast kind="synastry" page={page} timelineNote={timelineNote} above={above} />;
}

/** Дні з подіями — по черзі, решта — одним рядком: сітку з кліками папір не передасть. */
function Month({ page: { title, dateText, noTime, days }, quietDays }: { page: MonthPage; quietDays: string }) {
  const { monthPage: T, lang } = useUi();
  const named = (day: string, options: Intl.DateTimeFormatOptions) => new Intl.DateTimeFormat(lang, { day: 'numeric', month: 'long', timeZone: 'UTC', ...options }).format(new Date(`${day}T12:00:00Z`));
  const quiet = days.filter(({ events }) => !events.length);
  return (
    <Chapter title={title} view="month">
      <p><b>{dateText}.</b> {T.LEAD}</p>
      <Muted>{noTime}</Muted>
      {days.filter(({ events }) => events.length).map(({ day, moon, events }) => <Section key={day} of={{ title: cap(named(day, { weekday: 'long' })), intro: moon, items: events }} view="month" />)}
      {quiet.length > 0 && <Muted>{fill(quietDays, { days: quiet.map(({ day }) => named(day, {})).join(', ') })}</Muted>}
      <Muted>{T.ACCURACY}</Muted>
    </Chapter>
  );
}
function Retro({ page }: { page: RetroPage }) {
  const { retroPage: T, points, steps } = useUi();
  const { items, start, dateText } = page;
  const now = PLANETS.flatMap((planet) => items.filter((x) => x.planet === planet && x.state));
  return (
    <Chapter title={steps.retro} view="retro">
      <p>{T.LEAD}</p>
      <div className="nc-rt">
        <h3 className="nc-rt-h">{T.NOW_TITLE}: {dateText}</h3>
        {now.length ? <ul>{now.map(({ key, planet, state }) => <li key={key}><b>{points[planet].name}</b> — {state!.text}</li>)}</ul> : <p>{T.NOW_NONE}</p>}
        <h3 className="nc-rt-h">{T.TIMELINE_TITLE}</h3>
        <div className="nc-rt-legend">{T.LEGEND.map(([phase, text]) => <span key={phase}><i className={`nc-rt-${phase}`} />{text}</span>)}<span><b>℞ / D</b> — {T.STATIONS}</span></div>
        <Strip page={page} />
        <p className="nc-rt-about">{T.SHADOW_ABOUT.replaceAll('**', '')}</p>
        <h3 className="nc-rt-h">{T.CYCLES_TITLE}</h3>
        {items.map((x) => {
          const badge = x.state?.text ?? (x.spans.at(-1)!.end < start ? T.PAST : undefined);
          return (
            <div key={x.key} className="nc-rt-card">
              <Anchor to={{ view: 'retro', item: x.key }} />
              <h3 className="nc-title">℞ {x.title}{badge && <span className="nc-badge">{badge}</span>}</h3>
              <ul className="nc-rt-rows">{x.facts.map((fact, i) => <li key={fact} className={`nc-rt-r${i}`}>{fact}</li>)}</ul>
              {fullOf(x).map((pieces, i) => <p key={i}><Text of={pieces} /></p>)}
              {x.steps.map(({ label, pieces }) => <p key={label}><b>{label}: </b><Text of={pieces} /></p>)}
            </div>
          );
        })}
      </div>
      <Muted>{T.PAGE_NOTE}</Muted>
    </Chapter>
  );
}
/** Минулий місяць — лише головне. */
function Year({ page: { title, period, place, intro, noTime, months }, pastNote }: { page: YearPage; pastNote: string }) {
  const { forecast: F } = useUi();
  return (
    <Chapter title={title} view="year">
      <p><b>{period}</b> {fill(F.yearPlace, { place })}. {intro}</p>
      <Muted>{noTime}</Muted>
      {months.map(({ past, ...month }) => {
        const { why: _, ...main } = month;
        const item: ItemData = past ? { ...main, paragraphs: month.paragraphs.filter(({ mode }) => mode !== 'short').slice(0, 1), steps: [] } : month;
        return <Section key={month.key} of={{ title: month.title, intro: past ? pastNote : '', items: [item] }} view="year" isUntitled />;
      })}
    </Chapter>
  );
}

/** Усе, на що у звіті можна послатися. */
function targetsOf({ chart: { reading }, parts }: Report): Set<string> {
  const { transits, solar, progressions, synastry, month, retro, year } = parts;
  const ids = ['portrait', 'chart'];
  const add = (view: string, items: { key: string }[]) => ids.push(...items.map(({ key }) => idOf({ view, item: key })));
  const addSection = (view: string, { items, minor }: SectionData) => add(view, [...items, ...(minor?.items ?? [])]);
  for (const section of reading.sections) addSection(section.key, section);
  for (const [kind, page] of Object.entries({ transits, solar, progressions, synastry })) {
    if (!page || !('parts' in page)) continue;
    ids.push(kind);
    for (const part of page.parts) {
      ids.push(`${kind}.${part.key}`);
      if (part.kind === 'text') for (const section of part.sections) addSection(`${kind}.${part.key}`, section);
    }
  }
  for (const [kind, items] of Object.entries({ month: month?.days.flatMap(({ events }) => events), retro: retro?.items, year: year?.months })) {
    if (!items) continue;
    ids.push(kind);
    add(kind, items);
  }
  return new Set(ids);
}

const FONTS = [
  ['normal', normalCyrillic, 'U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116'], ['italic', italicCyrillic, 'U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116'],
  ['normal', normalLatin, 'U+0000-00FF, U+2000-206F, U+2212'], ['italic', italicLatin, 'U+0000-00FF, U+2000-206F, U+2212'],
].map(([style, file, range]) => `@font-face { font-family: "IBM Plex Sans"; font-weight: 100 700; font-style: ${style}; src: url("${file}") format("woff2"); unicode-range: ${range}; }`).join('\n');
/** Сторінка нічого не завантажує й нічого не виконує. */
const POLICY = "default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:";

export function reportHtml(report: Report): string {
  const { lang, ui, texts: T, title, parts: { transits, month, retro, solar, year, progressions, synastry } } = report;
  const ids = targetsOf(report);
  const href = (to: Target) => [idOf(to), to.view].filter((id) => ids.has(id)).map((id) => `#${encodeURIComponent(id)}`)[0];
  return `<!doctype html>${renderToStaticMarkup(
    <html lang={lang}>
      <head>
        <meta charSet="utf-8" />
        <meta httpEquiv="Content-Security-Policy" content={POLICY} />
        <title>{title}</title>
        <style dangerouslySetInnerHTML={{ __html: [FONTS, theme, colors, readingStyles, forecastStyles, synastryStyles, styles].join('\n') }} />
      </head>
      <body>
        <UiContext value={ui}>
          <PrintContext value={href}>
            <FirstPage report={report} />
            <Reading report={report} />
            {transits && <Forecast kind="transits" page={transits} timelineNote={T.timelineNote} />}
            {month && <Month page={month} quietDays={T.quietDays} />}
            {retro && <Retro page={retro} />}
            {solar && 'parts' in solar && <Forecast kind="solar" page={solar} timelineNote={T.timelineNote} />}
            {year && <Year page={year} pastNote={T.pastMonth} />}
            {progressions && <Forecast kind="progressions" page={progressions} timelineNote={T.timelineNote} />}
            {synastry && <Synastry page={synastry} timelineNote={T.timelineNote} />}
            <footer>{T.footer}</footer>
          </PrintContext>
        </UiContext>
      </body>
    </html>,
  )}`;
}
