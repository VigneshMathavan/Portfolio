#!/usr/bin/env python3
"""
update-stats.py — refresh the numbers shown on the portfolio.

Reads each product's own data (read-only), merges in the few figures that
cannot be read automatically (tools/stats.manual.json), and writes
stats.json at the site root. The homepage loads that file.

    python tools/update-stats.py          # rewrite stats.json
    python tools/update-stats.py --push   # also commit and push it

Sources
  Zoro Gaming      latest "daily-takings-from-cloud-*.csv" export in its
                   cloud-backups folder (sessions, takings, days open)
  Crosslens Studio the uptime checks Apex Control records for its sites
  Everything else  tools/stats.manual.json

Nothing here writes to, or opens for writing, any product's data.
"""
import csv, glob, json, os, re, sqlite3, subprocess, sys
from datetime import datetime, timezone

ROOT     = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECTS = os.path.dirname(ROOT)                      # the folder that holds every project
ZORO_BACKUPS = os.path.join(PROJECTS, 'Zoro Gaming', 'cloud-backups')
APEX_DB      = os.path.join(PROJECTS, 'Apex Design Systems', 'data', 'apex.db')
MANUAL       = os.path.join(ROOT, 'tools', 'stats.manual.json')
OUT          = os.path.join(ROOT, 'stats.json')

notes = []          # anything that could not be read, reported at the end


def zoro():
    """Sessions and takings from the newest daily-takings export."""
    files = sorted(glob.glob(os.path.join(ZORO_BACKUPS, 'daily-takings-from-cloud-*.csv')))
    if not files:
        notes.append('Zoro: no daily-takings export found in ' + ZORO_BACKUPS)
        return None
    path = files[-1]
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    days = [r for r in rows[1:] if r and re.match(r'\d{4}-\d{2}-\d{2}$', r[0])]
    if not days:
        notes.append('Zoro: export has no daily rows: ' + path)
        return None
    return {
        'sessions': sum(int(r[1] or 0) for r in days),
        'takings_inr': sum(int(float(r[2] or 0)) for r in days),
        'days_open': len(days),
        'first_day': days[0][0],
        'daily': [[r[0], int(r[1] or 0), int(float(r[2] or 0))] for r in days],   # date, sessions, takings
        'as_of': days[-1][0],
    }


def crosslens_uptime():
    """Uptime of the Crosslens sites, from Apex Control's monitoring checks."""
    if not os.path.exists(APEX_DB):
        notes.append('Crosslens: Apex Control database not found at ' + APEX_DB)
        return None
    try:
        con = sqlite3.connect('file:' + APEX_DB.replace('\\', '/') + '?mode=ro', uri=True)
        row = con.execute("""
            select count(*), coalesce(sum(c.ok), 0), round(avg(c.ms)), min(c.at), max(c.at)
            from checks c join projects p on p.id = c.project_id
            where p.name like 'Crosslens%'""").fetchone()
        rel = con.execute("""
            select count(*) from releases r join projects p on p.id = r.project_id
            where p.name like 'Crosslens%'""").fetchone()[0]
        con.close()
    except sqlite3.Error as e:
        notes.append('Crosslens: could not read Apex Control: %s' % e)
        return None
    n, ok, ms, first, last = row
    if not n:
        notes.append('Crosslens: no uptime checks recorded yet')
        return None
    return {
        'checks': n,
        'uptime_pct': round(100.0 * ok / n, 2),
        'avg_response_ms': int(ms or 0),
        'monitored_since': (first or '')[:10],
        'as_of': (last or '')[:10],
        'releases': rel,
    }


def main():
    manual = json.load(open(MANUAL, encoding='utf-8')) if os.path.exists(MANUAL) else {}
    z, cx = zoro(), crosslens_uptime()

    booked = int(manual.get('crosslens_booked_inr', 0))
    gmv = booked + (z['takings_inr'] if z else 0)

    stats = {
        'updated': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'headline': [],
        'products': {},
    }
    H = stats['headline']
    if gmv:
        H.append({'key': 'gmv', 'value': gmv, 'format': 'inr',
                  'label': 'Booked and billed through products I built', 'source': 'Crosslens booked + Zoro billed'})
    if z:
        H.append({'key': 'sessions', 'value': z['sessions'], 'format': 'int',
                  'label': 'Gaming sessions timed and billed', 'source': 'Zoro Gaming'})
    if z:
        d0, d1 = (datetime.strptime(z[k], '%Y-%m-%d') for k in ('first_day', 'as_of'))
        every = (d1 - d0).days + 1 == z['days_open']
        H.append({'key': 'days', 'value': z['days_open'], 'format': 'int',
                  'label': 'Days in a row Zoro has been used, none missed' if every else 'Days Zoro has been used',
                  'source': 'Zoro Gaming'})
    if manual.get('kadhaisolai_chapters'):
        H.append({'key': 'chapters', 'value': int(manual['kadhaisolai_chapters']), 'format': 'int',
                  'label': 'Audiobook chapters produced', 'source': 'KadhaiSolai Dashboard'})
    if manual.get('live_products'):
        H.append({'key': 'live', 'value': int(manual['live_products']), 'format': 'int',
                  'label': 'Products in use', 'source': manual.get('live_products_names', 'Apex Digital Systems')})

    if z:
        stats['products']['zoro'] = z
    stats['products']['crosslens'] = dict(cx or {}, booked_inr=booked,
                                          booked_note=manual.get('crosslens_booked_note', ''),
                                          launched=manual.get('crosslens_launched', ''))
    stats['products']['kadhaisolai'] = {'chapters': manual.get('kadhaisolai_chapters'),
                                        'since': manual.get('kadhaisolai_since', '')}

    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
        f.write('\n')

    print('Wrote', OUT)
    for h in H:
        print('  %-10s %s' % (h['key'], h['value']))
    for n in notes:
        print('  NOTE:', n)

    if '--push' in sys.argv:
        run = lambda *a: subprocess.run(['git', '-C', ROOT, *a], check=True)
        run('add', 'stats.json')
        if subprocess.run(['git', '-C', ROOT, 'diff', '--cached', '--quiet']).returncode == 0:
            print('No change to publish.')
        else:
            run('commit', '-q', '-m', 'Update product stats (%s)' % stats['updated'][:10])
            run('push', '-q', 'origin', 'HEAD')
            print('Published.')


if __name__ == '__main__':
    main()
