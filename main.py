import os
from pathlib import Path

TEXT = """Cacao-Orange Vanilla Coffee Simmer (room scent only)
500 g water; 18 g coffee beans, lightly cracked; 1 vanilla pod (3 g), split, seeds scraped; 12 g dark brown sugar; 6 g cacao nibs; 4 g orange peel, pith removed; 2 g cinnamon; 1 g salt.
1. Toast beans and cacao in a dry pan 60 seconds, until fragrant, not smoking.
2. Add all to a small pot. Heat to steaming, about 85 C, never boiling: boiling turns coffee bitter and drives vanilla off.
3. Simmer lowest heat 20 minutes, topping up 100 g hot water if it drops a third. Keep attended; never on skin.
Scent: dark espresso softened by vanilla cream, warm cacao, brown-sugar caramel and a bright orange lift. The 18:3 coffee-to-vanilla ratio keeps either from shouting.
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
