"""Packt den Nubo-Skill (.claude/skills/lunora) als ZIP zum Weitergeben.

  python3 lunora/skill/pack_skill.py          baut lunora/skill/Nubo_Skill.zip neu
  python3 lunora/skill/pack_skill.py --check  prüft nur, ob die ZIP aktuell ist
                                               (für den Stop-Hook in .claude/settings.json)

Die ZIP enthält den Ordner lunora/ mit SKILL.md und references/ (ohne evals/).
Der feste Dateiname sorgt dafür, dass der Link auf GitHub immer den neuesten Stand liefert.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / '.claude' / 'skills' / 'lunora'
ZIP = ROOT / 'lunora' / 'skill' / 'Nubo_Skill.zip'
ORDNER = 'lunora'


def inhalt():
    dateien = [SKILL / 'SKILL.md'] + sorted((SKILL / 'references').rglob('*'))
    return {f'{ORDNER}/{p.relative_to(SKILL).as_posix()}': p.read_bytes()
            for p in dateien if p.is_file()}


def zip_inhalt(pfad):
    if not pfad.exists():
        return None
    with zipfile.ZipFile(pfad) as z:
        return {n: z.read(n) for n in z.namelist() if not n.endswith('/')}


def bauen(pfad):
    with zipfile.ZipFile(pfad, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, daten in sorted(inhalt().items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, daten)


def main():
    args = sys.argv[1:]
    pfad = Path(args[args.index('--zip') + 1]) if '--zip' in args else ZIP
    if '--check' not in args:
        bauen(pfad)
        print(f'gebaut: {pfad} ({len(inhalt())} Dateien)')
        return 0
    if zip_inhalt(pfad) == inhalt():
        return 0
    try:
        hook = json.loads(sys.stdin.read() or '{}') if not sys.stdin.isatty() else {}
    except ValueError:
        hook = {}
    if hook.get('stop_hook_active'):
        return 0
    print('Nubo-Skill geändert, aber lunora/skill/Nubo_Skill.zip ist veraltet. '
          'Bitte "python3 lunora/skill/pack_skill.py" ausführen, die ZIP committen und pushen, '
          'damit der Weitergabe-Link den neuen Stand liefert.', file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main())
