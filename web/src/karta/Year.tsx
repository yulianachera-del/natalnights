/** «Рік по місяцях»: стрічка місяців, минулі — згорнуті. */
import { LAST_DATE } from '../lib/dates.ts';
import { fill } from '../lib/text.ts';
import type { YearPage as PageData } from '../server/karta/forecasts.ts';
import { useAnswer } from './api.ts';
import { DayField, PlaceField, SavedCalcs } from './Controls.tsx';
import { useKarta, useUi } from './context.ts';
import { Item } from './Item.tsx';
import { At, Loaded, Page, ShortToggle } from './Page.tsx';
import type { Context } from './saved.ts';
import { Link, Pieces } from './text.tsx';

function Months({ page: { title, period, place, intro, noTime, months } }: { page: PageData }) {
  const { yearPage: T, forecast: F } = useUi();
  const month = (x: PageData['months'][number], i: number) => <Item key={x.key} item={x} section={title} first={i === 0} />;
  const past = months.filter((x) => x.past);
  return (
    <>
      <h2 className="nc-result">{title}</h2>
      {noTime && <p className="nc-caption">🕰️ {noTime}</p>}
      <p><b>{period}</b> · {fill(F.yearPlace, { place })}</p>
      <p className="nc-intro">{intro} {T.STRIP_HINT}</p>
      <div className="nc-panel">
        <nav className="nc-ystrip">
          {months.map((x) => (
            <Link key={x.key} to={{ view: 'year', item: x.key }} className={`nc-ys ${x.past ? 'nc-ys-past' : ''} ${x.now ? 'nc-ys-now' : ''}`}>
              <b>{x.title.split(' · ')[0]}</b><span><Pieces pieces={x.headline.length ? x.headline : ['—']} /></span>
            </Link>
          ))}
        </nav>
        {past.length > 0 && <details className="nc-ym-past"><summary>{fill(T.PAST_SUMMARY, { n: past.length })}</summary>{past.map(month)}</details>}
        {months.filter((x) => !x.past).map(month)}
      </div>
    </>
  );
}

export function YearPage() {
  const { steps, yearPage: T, forecast: F } = useUi();
  const { requests, conditions: { day, place } } = useKarta();
  const reply = useAnswer('year', requests.year);
  const context: Context = { day, ...(place && { place }) };
  return (
    <Page kicker={steps.year} title={steps.year} lead={T.LEAD} actions={reply.data && <ShortToggle />}>
      <div className="nc-row">
        <DayField kind="year" label={T.DAY_LABEL} help={T.DAY_HELP} max={LAST_DATE} />
        <PlaceField label={T.CITY_LABEL} help={F.solarCityHelp} noCity={F.yearNoCity} />
      </div>
      <SavedCalcs kind="year" />
      <Loaded of={reply} name="year">{(page) => <At kind="year" view="year" context={context}><Months page={page} /></At>}</Loaded>
    </Page>
  );
}
