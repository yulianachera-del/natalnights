/** «Ваш місяць»: 30 днів сіткою, події вибраного дня — під нею. */
import { useState } from 'react';
import { LAST_DATE, addDays } from '../lib/dates.ts';
import { cap, fill } from '../lib/text.ts';
import type { MonthDay, MonthPage as PageData } from '../server/karta/forecasts.ts';
import { useAnswer } from './api.ts';
import { DayField, SavedCalcs } from './Controls.tsx';
import { useKarta, useUi } from './context.ts';
import { Item } from './Item.tsx';
import { At, Loaded, Page } from './Page.tsx';
import { Pieces } from './text.tsx';
import { NATURE_COLORS } from './Timeline.tsx';

/** Стільки днів до кінця 2099 року треба лишити календареві. */
const ROOM = 60;
const dayNumber = (day: string) => Number(day.slice(8));

function Marks({ events }: { events: MonthDay['events'] }) {
  const { month: T, points } = useUi();
  return (
    <span className="nc-md-marks">
      {events.map(({ key, title, kind, nature, lunation, station }) => {
        if (kind === 'transit') return <i key={key} className="nc-md-dot" style={{ background: NATURE_COLORS[nature!] }} />;
        if (kind === 'lunation') return <b key={key} title={lunation === 'new' ? T.new : T.full}>{lunation === 'new' ? '●' : '○'}</b>;
        return <b key={key} title={title}>{kind === 'station' ? (station === 'retro' ? '℞' : 'D') : `${points.sun.glyph}→`}</b>;
      })}
    </span>
  );
}
function Legend({ days }: { days: MonthDay[] }) {
  const { month: T, monthPage: { LEGEND }, points, signs } = useUi();
  const moon = points.moon.glyph;
  const hasHouses = days.some(({ moonHouse }) => moonHouse);
  const hasIngress = days.some(({ events }) => events.some(({ kind }) => kind === 'ingress'));
  const marks: [string, string][] = [['●', T.legendNew], ['○', T.legendFull], ['℞ / D', T.legendStation], ...(hasIngress ? [[`${points.sun.glyph}→`, T.legendIngress] as [string, string]] : [])];
  return (
    <div className="nc-md-legend">
      <span><b>{moon} {hasHouses ? 2 : signs.Ari.glyph}</b> {hasHouses ? T.legendMoonHouse : T.legendMoonSign}</span>
      {LEGEND.map(([nature, text]) => <span key={nature}><i className="nc-md-dot" style={{ background: NATURE_COLORS[nature as keyof typeof NATURE_COLORS] }} />{text}</span>)}
      {marks.map(([mark, text]) => <span key={mark}><b>{mark}</b> {text}</span>)}
    </div>
  );
}

function Calendar({ page: { days, title, dateText, noTime, slowNote } }: { page: PageData }) {
  const { monthPage: T, month: M, forecast: { months }, points, signs, lang } = useUi();
  const { route: { item }, requests } = useKarta();
  const today = (requests.today as { date: string }).date;
  const withItem = days.findIndex(({ events }) => events.some(({ key }) => key === item));
  const [picked, pick] = useState(() => Math.max(withItem, days.findIndex(({ day }) => day === today), 0));
  const { day, moon, events } = days[picked]!;
  const date = new Date(`${day}T12:00:00Z`);
  const heading = new Intl.DateTimeFormat(lang, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(date);
  const lead = (new Date(`${days[0]!.day}T12:00:00Z`).getUTCDay() + 6) % 7;
  return (
    <>
      <h2 className="nc-result">{dateText}</h2>
      {noTime && <p className="nc-caption">🕰️ {noTime}</p>}
      <div className="nc-month">
        <p className="nc-md-hint">{T.HINT}</p>
        <Legend days={days} />
        <div className="nc-md-grid">
          {T.WEEKDAYS.map((name) => <div key={name} className="nc-md-wd">{name}</div>)}
          {days.map(({ day: one, moonHouse, moonSign, events: all }, i) => (
            <button key={one} type="button" className={`nc-md-cell ${one === today ? 'nc-md-today' : ''}`} style={i === 0 ? { gridColumnStart: lead + 1 } : undefined} aria-pressed={i === picked} onClick={() => pick(i)}>
              <span className="nc-md-num">{dayNumber(one)}{(i === 0 || dayNumber(one) === 1) && <span className="nc-md-mon">{months[Number(one.slice(5, 7)) - 1]}</span>}</span>
              <span className="nc-md-moon" title={moonHouse ? fill(M.moonInHouse, { h: moonHouse }) : signs[moonSign].name}>{points.moon.glyph} {moonHouse ?? signs[moonSign].glyph}</span>
              <Marks events={all} />
            </button>
          ))}
        </div>
        <section className="nc-md-panel" aria-live="polite">
          <h3 className="nc-md-head">{cap(heading)}</h3>
          {moon && <p className="nc-md-moontext">{moon}</p>}
          {events.length ? events.map((x, i) => <Item key={x.key} item={x} section={title} first={i === 0} />) : <p className="nc-md-quiet">{T.QUIET_DAY}</p>}
        </section>
      </div>
      <p className="nc-caption"><Pieces pieces={slowNote} /></p>
      <p className="nc-caption">{T.ACCURACY}</p>
    </>
  );
}

export function MonthPage() {
  const { steps, monthPage: T } = useUi();
  const { requests, conditions: { day } } = useKarta();
  return (
    <Page kicker={steps.month} title={steps.month} lead={T.LEAD}>
      <DayField kind="month" label={T.DAY_LABEL} help={T.DAY_HELP} max={addDays(LAST_DATE, -ROOM)} />
      <SavedCalcs kind="month" />
      <Loaded of={useAnswer('month', requests.month)} name="month">{(page) => <At kind="month" view="month" context={{ day }}><Calendar key={page.start} page={page} /></At>}</Loaded>
    </Page>
  );
}
