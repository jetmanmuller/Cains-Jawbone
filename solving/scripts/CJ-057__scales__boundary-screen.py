"""Reproduce CJ-057's lexical boundary retrieval at repository root.
Retrieval heuristic: shared distinct ASCII words >=4 letters in 220-char
end/start windows. It is not a semantic-completeness test.
"""
import re
from pathlib import Path

parts = re.split(r'^## Page (\d+)\s*$', Path('Cains_Jawbone_full_text.md').read_text(), flags=re.M)
pages = {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
assert list(pages) == list(range(1, 101))

def words(text):
    return set(re.findall(r'\b[a-z]{4,}\b', text.lower()))

def ranking(seed, reverse=False):
    rows = []
    for candidate in pages:
        if candidate == seed:
            continue
        a, b = (candidate, seed) if reverse else (seed, candidate)
        shared = sorted(words(pages[a][-220:]) & words(pages[b][:220]))
        rows.append((-len(shared), candidate, shared))
    return sorted(rows)

# Exact excerpts used in the attempt; each must occur on its claimed page.
QUOTES = {
    71: ['But next day that religious fellow’s head drapery', 'I thought of May', 'I felt that I was letting May down'],
    72: ['The complete novel length looked better. It was called Savage Conqueror, and I liked that.'],
    73: ['the little airless secret rooms hung round with'],
    74: ['photographs of young and laughing athletes', 'The red rose and the white only remained'],
    75: ['Thinking kindly of those two other flowers', 'after a scant four-and-twenty hours', 'the blight on the May, or on the delight that is as wide-eyed as a marigold'],
    66: ['the solemn old Hall, hung round with'],
    67: ['the darker works of Beardsley and Felicien Rops'],
    36: ['on the morning after I had introduced him', 'I would give him another day'],
}
for page, excerpts in QUOTES.items():
    for excerpt in excerpts:
        assert excerpt in pages[page], (page, excerpt)

if __name__ == '__main__':
    selected_targets = set()
    print('METHOD: 220-char windows; >=4-letter ASCII token set; ties ascending page number.')
    print('COVERAGE: all 100 page windows; 5*99 = 495 forward rows.')
    print('QUOTE CHECKS:', sum(map(len, QUOTES.values())), 'exact excerpt/page assertions; all pass.')
    for seed in range(71, 76):
        rows = ranking(seed)
        print(f'\nSEED {seed} END={pages[seed][-220:]!r}')
        for rank, (score, target, shared) in enumerate(rows[:5], 1):
            selected_targets.add(target)
            print(f'F rank={rank} page={target} shared={-score} tokens={shared!r} start={pages[target][:220]!r}')
        # Report manually noticed semantic candidates even when outside lexical top five.
        extras = {71: [], 72: [73, 74], 73: [74], 74: [75], 75: [71, 36]}[seed]
        for target in extras:
            if target not in {x[1] for x in rows[:5]}:
                selected_targets.add(target)
                pos = next(i for i, x in enumerate(rows, 1) if x[1] == target)
                print(f'F manual-context rank={pos} page={target} row={next(x for x in rows if x[1] == target)!r}')
    print('\nREVERSE RIVAL SCREENS: all 99 endings tested for each distinct selected target page.')
    reverse_count = 0
    for target in sorted(selected_targets):
        rows = ranking(target, reverse=True)
        reverse_count += len(rows)
        print(f'\nTARGET {target} START={pages[target][:220]!r}')
        for rank, (score, predecessor, shared) in enumerate(rows[:5], 1):
            print(f'R rank={rank} predecessor={predecessor} shared={-score} tokens={shared!r} end={pages[predecessor][-220:]!r}')
        for predecessor in (73, 74, 75, 71, 36, 66, 67):
            if predecessor != target and predecessor not in {x[1] for x in rows[:5]}:
                pos = next(i for i, x in enumerate(rows, 1) if x[1] == predecessor)
                print(f'R context rank={pos} predecessor={predecessor} row={next(x for x in rows if x[1] == predecessor)!r}')
    print(f'\nTOTAL reverse rows={reverse_count}; selected unique target pages={len(selected_targets)}.')
