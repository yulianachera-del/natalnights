import { useEffect, useRef, useState } from 'react';
import { mountDisk, type DiskHandle } from '../disk/disk.ts';
import { FIRST_DATE, LAST_DATE, dateText, isSiteDate, kyivNoon } from '../lib/dates.ts';
import { lightLongitude, lightRetrograde } from '../lib/ephemeris-light.ts';
import type { SkyDay } from '../lib/sky.ts';
import { PLANETS, PLANET_NAME, SIGN_OF, zodiacPlace } from '../lib/zodiac.ts';
import './SkyDisk.css';

interface Props {
  /** Небо першого показаного дня: сервер уже порахував його, тож сторінка читається й без скриптів. */
  initial: SkyDay;
  today: string;
}

/** Поки круг крутять, градуси наближені; коли спинився — точні, з /api/sky. */
function approximateSky(date: string): SkyDay {
  const utc = kyivNoon(date);
  return {
    date,
    utc: new Date(utc).toISOString(),
    points: PLANETS.map((id) => ({ id, longitude: lightLongitude(id, utc), retrograde: lightRetrograde(id, utc) })),
  };
}

export default function SkyDisk({ initial, today }: Props) {
  const canvas = useRef<HTMLCanvasElement>(null);
  const disk = useRef<DiskHandle | null>(null);
  const known = useRef(new Map([[initial.date, initial]]));
  const [date, setDate] = useState(initial.date);
  const [typed, setTyped] = useState(initial.date);
  const [exact, setExact] = useState<SkyDay | null>(initial);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    const handle = mountDisk(canvas.current!, initial.date, setDate);
    disk.current = handle;
    return () => handle.destroy();
  }, [initial.date]);

  useEffect(() => {
    setTyped(date);
    setFailed(false);
    const ready = known.current.get(date);
    if (ready) { setExact(ready); return; }
    const request = new AbortController();
    // коротка пауза: поки коло крутиться, дні міняються швидко, і питати про кожен не треба
    const pause = setTimeout(async () => {
      try {
        const response = await fetch(`/api/sky?date=${date}`, { signal: request.signal });
        if (!response.ok) throw new Error(String(response.status));
        const sky = (await response.json()) as SkyDay;
        known.current.set(date, sky);
        setExact(sky);
      } catch {
        if (!request.signal.aborted) setFailed(true);
      }
    }, 180);
    return () => { clearTimeout(pause); request.abort(); };
  }, [date]);

  const settled = exact?.date === date;
  const sky = settled ? exact : approximateSky(date);

  return (
    <div className="sky">
      <canvas
        ref={canvas}
        className="sky-disk"
        role="slider"
        tabIndex={0}
        aria-label="День. Крутіть коло або натискайте стрілки: один крок — один день"
        aria-valuemin={kyivNoon(FIRST_DATE) / 864e5}
        aria-valuemax={kyivNoon(LAST_DATE) / 864e5}
        aria-valuenow={Math.round(kyivNoon(date) / 864e5)}
        aria-valuetext={dateText(date)}
      />
      <div className="sky-text">
        <h1>Небо {dateText(date)}</h1>
        <p className="sky-hint">Крутіть коло: один оберт — один рік.</p>
        <ul className="sky-list" aria-label="Де стоять планети">
          {sky.points.map(({ id, longitude, retrograde }) => {
            const { sign, degree, minute } = zodiacPlace(longitude);
            return (
              <li key={id}>
                <b>{PLANET_NAME[id]}</b>
                <span>
                  {degree}°<span className={settled ? undefined : 'sky-pending'}>{String(minute).padStart(2, '0')}′</span>
                  {' '}{SIGN_OF[sign]}
                  {retrograde && <i>, ретроградно</i>}
                </span>
              </li>
            );
          })}
        </ul>
        <form className="sky-form" method="get">
          <label>
            День
            <input
              type="date" name="date" required min={FIRST_DATE} max={LAST_DATE} value={typed}
              onChange={(e) => {
                setTyped(e.target.value);
                if (isSiteDate(e.target.value)) disk.current?.setDate(e.target.value);
              }}
            />
          </label>
          {date !== today && (
            <a href="?" onClick={(e) => { e.preventDefault(); disk.current?.setDate(today); }}>До сьогодні</a>
          )}
          <noscript><button>Показати</button></noscript>
        </form>
        <p className="sky-note" role="status">
          {failed
            ? 'Точні мінути зараз не завантажилися: показано наближене положення.'
            : 'Положення планет опівдні за Києвом.'}
        </p>
      </div>
    </div>
  );
}
