import re
L = dict(A='eh',B='bee',C='see',D='dee',E='ee',F='ef',G='gee',H='aitch',I='eye',J='jay',K='kay',L='el',M='em',N='en',O='oh',P='pee',Q='queue',R='ar',S='ess',T='tee',U='you',V='vee',W='double you',X='ex',Y='why',Z='zee')
def spell(m):
    tok, plural = m.group(1), m.group(2)
    s = " ".join(L[c] for c in tok)
    if plural: s = s + "z"
    return s
def prep(t):
    t = t.replace("%", " percent").replace("—", ", ").replace("–", " to ")
    return re.sub(r'\b([A-Z]{2,6})(s)?\b', spell, t)
