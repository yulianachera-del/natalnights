/** Повний розбір карти народження: портрет і розділи. */
import type { Lang } from '../../lib/texts.ts';
import type { Chart } from '../natal/chart.ts';
import { aspectsSection } from './aspects.ts';
import { balanceSection } from './balance.ts';
import { baseSection, findings } from './base.ts';
import { bigThreeSection } from './big-three.ts';
import { natalView } from './facts.ts';
import { housesSection } from './houses.ts';
import { planetsSection } from './planets.ts';
import { portrait } from './portrait.ts';
import { voice } from './say.ts';
import type { Reading } from './types.ts';

export function reading(chart: Chart, lang: Lang): Reading {
  const view = natalView(chart);
  const say = voice(lang);
  const found = findings(view, say);
  const three = bigThreeSection(view, say);
  return {
    summary: say.t.reading.SUMMARY || three.items.map(({ title }) => title).join(', '),
    disclaimer: say.t.reading.DISCLAIMER, noTime: '', portrait: portrait(view, found, say),
    sections: [
      baseSection(found, say), three, balanceSection(view, say), planetsSection(view, say), housesSection(view, say), aspectsSection(view, say),
    ],
  };
}
