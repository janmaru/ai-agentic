"""Lancia mkslides con la versione del deck per la query string dei file (cache busting).

In `mkslides.yml` i file del deck sono scritti come `theme.css?v=${deck_version:}`: a ogni
generazione (anche a ogni ricarica di `make serve`) il valore è il timestamp corrente, così il
browser riscarica CSS e JS invece di usare quelli in cache. Si usa al posto di `mkslides`:
`python scripts/mkslides_v.py serve slides`, stessi argomenti.
"""
from __future__ import annotations

import time

from omegaconf import OmegaConf

OmegaConf.register_new_resolver("deck_version", lambda: str(int(time.time())), replace=True)

from mkslides.__main__ import cli  # noqa: E402  (il resolver va registrato prima)

if __name__ == "__main__":
    cli()
