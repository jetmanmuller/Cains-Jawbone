#!/usr/bin/env python3
"""Independent verifier audit of CJ-138's fixed Pages 1–10 rubric-v2 pilot.

Read-only; parses printed pages independently and checks all displayed anchors,
opening-unit boundaries, literal spans/offsets, named target edge cases, and the
specific CJ-133 audit regressions. It intentionally does not infer an ordering.
"""
import re, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/'Cains_Jawbone_full_text.md'
raw=SRC.read_bytes(); text=raw.decode('utf-8')
chunks=list(re.finditer(r'^## Page (\d+)\s*$',text,re.M))
pages={int(m.group(1)):text[m.end():chunks[i+1].start() if i+1<len(chunks) else len(text)].strip() for i,m in enumerate(chunks)}
assert list(pages)==list(range(1,101))
assert len(hashlib.sha256(raw).hexdigest()) == 64
splitter=re.compile(r'(?<=[.!?])\s+')
units={n:splitter.split(pages[n]) for n in range(1,11)}
assert all(len(units[n])>=3 for n in units)
checks=0

def ck(ok,label):
 global checks
 checks+=1
 if not ok: raise AssertionError(label)

# Independently re-key the declared displays by printed page.
displays={
1:["I sit down alone at the appointed table","to give all whom it may concern","this little pen, this mottled black and silver Aquarius"],
2:["I plunged for the last time.","The few remaining figures and letters swam as they came up to me."],
3:["At my meeting with Clement yesterday, he had been quite specific","the assassin’s wonderful substance","I felt excellent as I took my second pill."],
4:["And I really think I would have preferred the Maestro Jimson’s title,","now that this piled abomination is actually before me.","But the queen can do no wrong."],
5:["the powerful grip of the new young man.","But it was parading a couple of letters for all to see."],
6:["I considered that venerable whose winter Achilles thought to take from the lips of Cressida."],
7:["I had gone to sleep the night before after rereading Typhoon.","It had always struck me as a remarkable work."],
8:["Could I be developing a green-eyed streak?","I investigated the body before me with the aid of a powerful glass."],
9:["The sound of the bell, as of a boding gnat, just came to me.","The finger causing it was, I knew, the index of a most skilful hand,","one that would pluck me from embarrassment, and yet one I vaguely distrusted."],
10:["Then came Hyacinth’s day.","He laughed when he remembered that,","and said it was too late for Jasmine’s day at any rate."],
}
for n,qs in displays.items():
 u=' '.join(units[n][:2])
 for q in qs:
  ck(q in pages[n],f'P{n} literal page display {q!r}')
  ck(q in u,f'P{n} display strictly in S1–2 {q!r}')

# Independently check every cited rationale/anchor token and the exact reported
# offset spans for the script's machine-generated trigger lists.
required={
1:["the appointed table","Aquarius","Amsterdam"],
2:["last","remaining","they"],
3:["Clement","yesterday","he","the assassin’s wonderful substance","then","second"],
4:["And","Maestro Jimson","this piled abomination","the queen can do no wrong"],
5:["new","it"],
6:["that venerable","Achilles","Cressida"],
7:["the night before","Typhoon","It"],
8:["the body before me","the aid of a powerful"],
9:["The sound of the bell","just","it","that would","yet"],
10:["Then","Hyacinth","He","he","that","it","Jasmine"],
}
for n,toks in required.items():
 u=' '.join(units[n][:2])
 for tok in toks: ck(tok.casefold() in u.casefold(),f'P{n} rationale token in S1–2: {tok!r}')
# Reported raw spans/offsets as printed by the author script, checked against
# the independently parsed S1–2 text. A span mismatch or stale offset fails.
hits={
1:[('this little',181),('this mottled',198),('it',76),('the appointed table and take',20),('Aquarius',228),('Amsterdam',285)],
2:[('they',75),('the last time',14),('The few remaining figures and',29),('last',18),('remaining',37)],
3:[('he',38),('the assassin’s wonderful substance',172),('the end of less than',235),('the glorious stuff galore for',273),('second',339),('then',268),('Clement',19)],
4:[('that this',74),('this piled',79),('the Maestro Jimson’s title',42),('the queen can do no',129),('And',0),('Maestro Jimson’s',46)],
5:[('it',104),('the powerful grip of',60),('the new young man',81),('new',85)],
6:[('that venerable',13),('the lips of Cressida',71),('Achilles',41),('Cressida',83)],
7:[('It',62),('the night before after rereading',20),('Typhoon',53)],
8:[('the body before me with',58),('the aid of a powerful',82)],
9:[('that would',155),('it',80),('The sound of the bell',0),('the bell',13),('The finger causing it was',61),('the index of a most',96),('yet',199)],
10:[('He',26),('he',42),('it',108),('the garden',87),('Then',0),('that',56),('Hyacinth’s',10),('Jasmine’s',128)],
}
for n,spans in hits.items():
 u=' '.join(units[n][:2])
 for span,pos in spans:
  ck(u[pos:pos+len(span)]==span,f'P{n} @pos={pos} points to exact {span!r}')

# Rule-v2 additions/false-positive handling and the seven CJ-133 challenge items.
ck('And I really' in units[4][0], 'P4 sentence-initial And lies in S1')
ck('now that this' in units[4][0], 'P4 now-that false-positive context is in S1')
ck('that would' in ' '.join(units[9][:2]), 'P9 relative-that false-positive context is in S1–2')
ck('and yet' in ' '.join(units[9][:2]), 'P9 contrastive-yet false-positive context is in S1–2')
ck('the reverse' in units[5][2] and 'the reverse' not in ' '.join(units[5][:2]), 'P5 reverse remains outside S1–2')
ck('Now' in units[7][2] and not re.search(r'\bNow\b',' '.join(units[7][:2])), 'P7 Now is S3-only')
ck('it' in units[8][2] and not re.search(r'\bit\b',' '.join(units[8][:2]),re.I), 'P8 it is S3-only')
# Ambiguity safeguard: all five pages changed to C(Possible) do actually contain
# the named triggers or declared presuppositional material in the opening unit.
for n,token in {2:'remaining',3:'second',4:'And',5:'new',6:'that venerable'}.items():
 ck(token.casefold() in ' '.join(units[n][:2]).casefold(),f'P{n} revised C(Possible) trigger is present')
# Page 10's bare-that has an immediate, in-unit antecedent (P10 S1), an
# important qualification to the author's C(clear) rationale.
ck('Hyacinth’s day' in units[10][0] and re.search(r'remembered that',units[10][1]),'P10 bare-that antecedent occurs in preceding S1')
# Page 1 sync check: changed v2 script display is on-page and within S1–2.
ck(displays[1][0] in ' '.join(units[1][:2]),'P1 display sync, appointed table')
ck('this little pen, this mottled black and silver Aquarius' in ' '.join(units[1][:2]),'P1 display sync, pen/Aquarius quote')
print(f'PASS: independent parse of 100 printed pages; {checks} assertions, 0 failures; source sha256={hashlib.sha256(raw).hexdigest()}')
