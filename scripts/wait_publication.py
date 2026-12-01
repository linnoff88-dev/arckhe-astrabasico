ï»¿"""Wait for all verified assemblies, publish, then deliver the links to bot v3."""
import time,json,subprocess
from pathlib import Path
from publish_finished import publish,ROOT,REPO
for attempt in range(720):
 if all((ROOT/f'verification/assembled-{lang}.json').exists() for lang in ['pt','es','en']):
  blocks=json.loads((ROOT/'blocos/manifest.json').read_text())
  for b in blocks:
   key=f"{b['language']}-b{b['part']:02d}"
   alignment=json.loads((ROOT/'final'/key/'alignment.json').read_text())
   assert alignment['ratio']>.90, 'Needs speech review: '+key
   assert 'Check passed' in (ROOT/f'verification/check-final-{key}.log').read_text()
  publish()
  subprocess.run(['node','scripts/send_final_v3.mjs'],cwd=REPO,check=True)
  (ROOT/'STATUS.md').write_text('# Astra BêÂ¡sico ê¢â¬â concluêÂ­do\n\nTrêÂªs vêÂ­deos completos, MP4 e SRT, publicados na release v1.1.0. Guia atualizado por git e links enviados ao bot v3.\nhttps://linnoff88-dev.github.io/arckhe-astrabasico/
  break
 time.sleep(60)
