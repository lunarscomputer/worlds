#!/usr/bin/env python3
"""Build CJK font families into fonts/.

This is isolated from the general font builder because CJK UFO sets are
large and should be run separately, with resumable per-UFO output.
"""
from pathlib import Path
import subprocess, sys

ROOT = Path(__file__).resolve().parent.parent
FONTMAKE = Path.home() / '.local/fontvenv/bin/fontmake'
OUT = ROOT / 'fonts'

FAMILIES = {
    'worldly-japanese': 'Worldly Japanese',
    'worldly-korean': 'Worldly Korean',
    'worldly-simplified-chinese': 'Worldly Simplified Chinese',
    'worldly-traditional-chinese': 'Worldly Traditional Chinese',
}


def build_one(ufo, folder):
    if any(folder.glob(f'{ufo.stem}.ttf')):
        return (ufo, 'skip')
    cmd = [str(FONTMAKE), '-u', str(ufo), '-o', 'ttf', '--ttf-curves', 'keep-quad',
           '--keep-overlaps', '--no-check-compatibility', '--output-dir', str(folder)]
    result = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    return (ufo, 'ok' if result.returncode == 0 else 'FAILED')


def main():
    from concurrent.futures import ThreadPoolExecutor, as_completed
    OUT.mkdir(parents=True, exist_ok=True)
    log = OUT / 'build-cjk.log'
    jobs = []
    for src_name, folder_name in FAMILIES.items():
        src_dir = ROOT / 'sources' / src_name
        folder = OUT / folder_name
        folder.mkdir(parents=True, exist_ok=True)
        ufos = sorted(src_dir.rglob('*.ufo'))
        print(f'{folder_name}: {len(ufos)} UFOs', flush=True)
        jobs += [(u, folder) for u in ufos]
    ok = fail = skip = 0
    with ThreadPoolExecutor(max_workers=3) as ex, log.open('ab') as logfile:
        futs = {ex.submit(build_one, u, f): (u, f) for u, f in jobs}
        for fut in as_completed(futs):
            ufo, status = fut.result()
            if status == 'ok':
                ok += 1
            elif status == 'skip':
                skip += 1
            else:
                fail += 1
                print(f'FAILED TTF {ufo.relative_to(ROOT)}', file=logfile, flush=True)
            print(f'[{ok + fail + skip}/{len(jobs)}] {status} {ufo.name}', flush=True)
    print(f'DONE ok={ok} failed={fail} skipped={skip}')

if __name__ == '__main__':
    raise SystemExit(main())
