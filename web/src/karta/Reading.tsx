/** Кроки тлумачення й портрет карти. */
import { Fragment } from 'react';
import { fill } from '../lib/text.ts';
import type { Card as CardData, Item as ItemData, Paragraph, Portrait as PortraitData, Section as SectionData } from '../server/karta/view.ts';
import type { Element } from '../lib/astrology.ts';
import type { Hemisphere, Modality } from '../server/reading/facts.ts';
import { useAnswer } from './api.ts';
import { ELEMENT_COLORS, MODALITY_COLORS } from './Balance.tsx';
import { useKarta, useUi } from './context.ts';
import { Section, Why } from './Item.tsx';
import { At, Page, ShortToggle } from './Page.tsx';
import { SharePicture } from './Share.tsx';
import type { Step } from './steps.ts';
import { plain, sentencesOf } from './paragraphs.ts';
import { Art, Link, Pieces } from './text.tsx';
import { WheelView } from './Wheel.tsx';

const WORDS_PER_MINUTE = 170;
const words = (text: string) => text.match(/[\p{L}\d'’-]+/gu)?.length ?? 0;
const minutes = (count: number) => Math.max(1, Math.round(count / WORDS_PER_MINUTE));
const wordsOf = (paragraphs: Paragraph[], short: boolean) => paragraphs.flatMap((x) => sentencesOf(x, short)).reduce((n, { pieces }) => n + words(plain(pieces)), 0);
const itemWords = ({ title, position, paragraphs, image, steps }: ItemData, short: boolean) =>
  words(title) + words(plain(position ?? [])) + wordsOf(paragraphs, short) + words(image?.text ?? '') + steps.reduce((n, { label, pieces }) => n + words(label) + words(plain(pieces)), 0);
const sectionWords = ({ intro, items, minor }: SectionData, short: boolean): number =>
  words(intro) + items.reduce((n, x) => n + itemWords(x, short), 0) + (minor ? sectionWords(minor, short) : 0);

const useProgress = ({ num = 1 }: Step, count: number) => {
  const { steps } = useUi();
  const total = useKarta().data.reading.sections.length + 1;
  const two = (n: number) => String(n).padStart(2, '0');
  return { kicker: fill(steps.kicker, { num: two(num), total: two(total), minutes: minutes(count) }), progress: num / total };
};
/** Без часу народження: чого в тлумаченні немає. */
const NoTime = () => {
  const { noTime } = useKarta().data.reading;
  return noTime ? <p className="nc-caption">🕰️ {noTime}</p> : null;
};

export function ReadingPage({ step }: { step: Step }) {
  const { data: { reading: { sections, disclaimer } }, short } = useKarta();
  const section = sections.find(({ key }) => key === step.view)!;
  return (
    <Page {...useProgress(step, sectionWords(section, short))} title={section.title} actions={<ShortToggle />}>
      <NoTime />
      <At kind="reading" view={step.view}><Section section={section} /></At>
      {section === sections.at(-1) && <p className="nc-caption">{disclaimer}</p>}
    </Page>
  );
}

function Today() {
  const { data } = useAnswer('today', useKarta().requests.today);
  if (!data) return null;
  const { title, dayText, main, mood, pace, more, why } = data;
  return (
    <section className="nc-today">
      <h2 className="nc-today-title">☀︎ {title} <span>· {dayText}</span></h2>
      {[main, mood, pace].map(({ label, text, ...rest }) => (
        <div key={label} className="nc-today-row"><span className="nc-today-label">{label}</span><p>{text}{'tip' in rest && <> <b>{String(rest.tip)}</b></>}</p></div>
      ))}
      <p className="nc-today-more"><Pieces pieces={more} /></p>
      <Why facts={why} />
    </section>
  );
}

const Cards = ({ title, cards }: { title: string; cards: (CardData & { count?: number })[] }) => {
  const { portrait: T } = useUi();
  if (!cards.length) return null;
  return (
    <>
      <h3 className="nc-pt-head">{title}</h3>
      <div className="nc-pt-cards">
        {cards.map(({ title: heading, text, art, count = 1 }) => (
          <div key={text} className="nc-pt-card">
            {art && <span className="nc-pt-pic"><Art svg={art} size={44} /></span>}
            <div><b><Pieces pieces={heading} /></b><p>{text}</p>{count > 1 && <p>{T.twice}</p>}</div>
          </div>
        ))}
      </div>
    </>
  );
};
const HEMISPHERE_COLOR = '#8a93a6';
/** Рядки «назва — смуга — число з десяти». */
const Bars = ({ title, rows }: { title: string; rows: [label: string, n: number, color: string][] }) => (
  <div>
    <h3 className="nc-pt-head">{title}</h3>
    {rows.map(([label, n, color]) => (
      <div key={label} className="nc-pt-bar"><span>{label}</span><span className="nc-pt-track"><i style={{ width: `${n * 10}%`, background: color }} /></span><span>{n}</span></div>
    ))}
  </div>
);
export function Portrait({ summary, keywords, bigThreeTitle, bigThree, supports, balance, hemispheres }: PortraitData) {
  const { portrait: T, balance: B } = useUi();
  const lower = (text: string) => text.toLowerCase();
  return (
    <section className="nc-pt">
      <p className="nc-pt-summary">{summary}</p>
      {keywords.length > 0 && (
        <div className="nc-pt-words">
          <div className="nc-pt-label">{T.keywords}</div>
          <p>{keywords.map((word, i) => <Fragment key={word}>{i > 0 && <i> · </i>}{word}</Fragment>)}</p>
          <small>{T.keywordsNote}</small>
        </div>
      )}
      <Cards title={bigThreeTitle} cards={bigThree} />
      <Cards title={T.supports} cards={supports} />
      <div className="nc-pt-columns">
        {balance && <Bars title={T.elements} rows={(Object.entries(balance.elements) as [Element, number][]).map(([key, n]) => [lower(B.elements[key]), n, ELEMENT_COLORS[key][1]])} />}
        {balance && <Bars title={T.modalities} rows={(Object.entries(balance.modalities) as [Modality, number][]).map(([key, n]) => [lower(B.modalities[key]), n, MODALITY_COLORS[key]])} />}
        {hemispheres && <Bars title={T.hemispheres} rows={(['above', 'below', 'east', 'west'] as Hemisphere[]).map((key) => [T.half[key], hemispheres[key], HEMISPHERE_COLOR])} />}
      </div>
    </section>
  );
}

export function PortraitPage({ step }: { step: Step }) {
  const { steps, chart: T } = useUi();
  const { data: { reading: { summary, portrait }, wheel }, open } = useKarta();
  return (
    <Page {...useProgress(step, words(portrait.summary))} title={steps.portrait}
      lead={<><p>{plain(summary)}</p><NoTime /><Link to={{ view: 'chart' }}>{steps.toChart}</Link></>}
      side={<><SharePicture /><button type="button" className="nc-wheel nc-wheel-small" aria-label={steps.chart} title={steps.chart} onClick={() => open({ view: 'chart' })}><WheelView wheel={wheel} title={T.wheelAlt} /></button></>}>
      <Today />
      <Portrait {...portrait} />
    </Page>
  );
}
