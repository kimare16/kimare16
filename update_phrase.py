import random, re, pathlib
phrases=[l.strip() for l in pathlib.Path('phrases.txt').read_text().splitlines() if l.strip()]
readme=pathlib.Path('README.md'); text=readme.read_text()
phrase=random.choice(phrases)
new=re.sub(r'<!-- phrase:start -->.*?<!-- phrase:end -->',f'<!-- phrase:start -->\n> {phrase}\n<!-- phrase:end -->',text,flags=re.S)
readme.write_text(new)
