/** Прогнози: огляд, транзити, соляр і прогресії з підрозділами. */
import type { ReactNode } from 'react';
import { LAST_DATE } from '../lib/dates.ts';
import { cap } from '../lib/text.ts';
import type { ForecastPage as PageData, Part } from '../server/karta/view.ts';
import { useAnswer } from './api.ts';
import { DayField, PlaceField, SavedCalcs } from './Controls.tsx';
import { useKarta, useUi } from './context.ts';
import { Section } from './Item.tsx';
import { At, Loaded, Notice, Page, ShortToggle } from './Page.tsx';
import type { Context } from './saved.ts';
import { type ForecastKind, type Kind, START_KIND, type Step, groupName, kindsOf } from './steps.ts';
import { Link, Pieces } from './text.tsx';
import { Legend, Timeline } from './Timeline.tsx';
import { WheelView } from './Wheel.tsx';

/** Рядок «про що цей прогноз». */
export function useTagline() {
  const { forecastsPage: T } = useUi();
  const { chart } = useKarta();
  return (kind: ForecastKind) => cap(T.TAGLINE[kind]) + (kind === 'solar' && typeof chart.birth.time !== 'string' ? ` (${T.NO_TIME})` : '');
}
export function ForecastsPage() {
  const ui = useUi();
  const { open } = useKarta();
  const { forecastsPage: T, steps } = ui;
  const tagline = useTagline();
  return (
    <Page kicker={steps.forecasts} title={steps.forecasts} lead={T.LEAD}>
      <div className="nc-panel nc-panel-text"><p className="nc-intro">{T.START}</p></div>
      {kindsOf(ui).map((kind) => (
        <div key={kind} className="nc-fc">
          <div><h2 className="nc-fc-name">{groupName(ui, kind)}</h2><p className="nc-fc-line">{tagline(kind)}</p></div>
          <button type="button" className={`nc-btn ${kind === START_KIND ? 'nc-main' : ''}`} onClick={() => open({ view: kind })} aria-label={`${T.OPEN}: ${groupName(ui, kind)}`}>{T.OPEN}</button>
        </div>
      ))}
    </Page>
  );
}

/** Плитки, підсумок і пояснення — перший крок прогнозу. */
export function Overview({ of: { title, noTime, tiles, lead, note } }: { of: PageData }) {
  return (
    <>
      <h2 className="nc-result">{title}</h2>
      {noTime && <p className="nc-caption">🕰️ {noTime}</p>}
      <div className="nc-glance">
        {tiles.map(({ label, value, target }) => <Link key={label} to={target} className="nc-tile nc-tile-link"><span className="nc-tile-label">{label}</span><span className="nc-tile-value"><Pieces pieces={value} /></span></Link>)}
      </div>
      {lead && <p><Pieces pieces={lead} /></p>}
      <p className="nc-caption">{note}</p>
    </>
  );
}
export function PartBody({ part, above }: { part: Part; above?: ReactNode }) {
  if (part.kind === 'wheel') return <div className="nc-wheel nc-gap"><WheelView wheel={part.wheel} title={part.note} /><p className="nc-wheel-hint">{part.note}</p></div>;
  if (part.kind === 'text') return part.sections.map((x, i) => <Section key={x.key} section={x} heading={part.sections.length > 1 ? x.title : undefined}>{i === 0 && above}</Section>);
  return (
    <>
      <p className="nc-caption">{part.note}</p>
      <Legend />
      {part.timelines.map(({ title, timeline }) => <section key={title} className="nc-timeline"><h2>{title}</h2><Timeline of={timeline} /></section>)}
    </>
  );
}
/** Екран підрозділу: «транзити · найближчі 12 місяців». */
export function PartPage({ kind, step, page, context, above }: { kind: Kind; step: Step; page: PageData; context: Context; above?: ReactNode }) {
  const ui = useUi();
  const part = page.parts.find(({ key }) => step.view === `${kind}.${key}`)!;
  return (
    <Page kicker={groupName(ui, kind)} title={part.title} lead={page.title} actions={part.kind === 'text' && <ShortToggle />}>
      {page.noTime && <p className="nc-caption">🕰️ {page.noTime}</p>}
      <At kind={kind} view={step.view} context={context}><PartBody part={part} above={above} /></At>
    </Page>
  );
}

/** Спільне для транзитів, соляра й прогресій. */
export function ForecastPage({ kind, step }: { kind: 'transits' | 'solar' | 'progressions'; step: Step }) {
  const ui = useUi();
  const { forecast: T, steps, progressionsPage } = ui;
  const { requests, conditions: { day, place } } = useKarta();
  const reply = useAnswer(kind, requests[kind]);
  const { data } = reply;
  const context: Context = kind === 'solar' ? { day, ...(data && 'year' in data && { year: data.year }), ...(place && { place }) } : { day };
  if (data && 'parts' in data && step.view !== kind) return <PartPage kind={kind} step={step} page={data} context={context} />;
  const [title, lead, label, help] = {
    transits: [steps.transits, T.transitsLead, T.transitsDay, T.transitsHelp],
    solar: [steps.solar, T.solarLead, T.solarDay, T.solarDayHelp],
    progressions: [steps.progressions, progressionsPage.LEAD, progressionsPage.DAY_LABEL, progressionsPage.DAY_HELP],
  }[kind] as [string, string, string, string];
  const isLocked = data && 'locked' in data;
  return (
    <Page kicker={groupName(ui, kind)} title={title} lead={lead}>
      {!isLocked && (
        <div className="nc-row">
          <DayField kind={kind} label={label} help={help} max={LAST_DATE} />
          {kind === 'solar' && <PlaceField label={T.solarCity} help={T.solarCityHelp} noCity={T.solarNoCity} />}
        </div>
      )}
      {kind === 'transits' && <SavedCalcs kind="transits" />}
      <Loaded of={reply} name={kind}>{(page) => ('locked' in page ? <Notice>{page.locked}</Notice> : <Overview of={page} />)}</Loaded>
    </Page>
  );
}
