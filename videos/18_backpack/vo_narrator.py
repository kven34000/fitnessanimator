# narrator lines for Alistair Ashford (Magnific 1472, eleven_v4): part (phrase, index) -> text with audio tags. Words must stay as in script_en.py
import runpy, os
D = os.path.dirname(os.path.abspath(__file__)); C = runpy.run_path(f'{D}/vo_cast.py')['CAST']; L = runpy.run_path(f'{D}/script_en.py')['_L']
TAG = {(0, 0): '[energetic, mysterious] ', (3, 0): '[excited] ', (5, 0): '[whispers] ', (7, 0): '[serious] ', (13, 0): '[curious] ', (15, 0): '[whispers] ', (17, 0): '[excited] ', (20, 0): '[amused] ',
       (23, 0): '[amused] ', (25, 0): '[hurried] ', (26, 0): '[excited] ', (27, 0): '[deadpan] ', (30, 0): '[cheerful] ', (34, 0): '[mysterious] ', (35, 0): '[tense] ', (37, 0): '[angry] ', (39, 0): '[softly] ',
       (41, 0): '[sad] ', (42, 0): '[softly] ', (43, 0): '[determined] ', (45, 0): '[tense] ', (46, 0): '[shocked] ', (47, 0): '[amazed] ', (48, 0): '[excited] ', (50, 0): '[urgent] ', 
       (52, 0): '[strained voice] ', (53, 0): '[determined] ', (54, 0): '[triumphant] ', (55, 0): '[softly] ', (56, 0): '[amazed] ', (57, 0): '[warmly] ', (62, 0): '[softly] ', (65, 0): '[friendly] ', (70, 0): '[confident] ', (72, 0): '[cheerful] '}
PARTS = [(i, j, s) for i, t in enumerate(L) for j, (sp, s) in enumerate(C.get(i, [('N', t)])) if sp == 'N']
PARTS = [(i, j, 'You' + s[3:] if s.startswith('you') else s) for i, j, s in PARTS]
TEXT = '\n'.join(TAG.get((i, j), '') + s for i, j, s in PARTS)
if __name__ == '__main__': open(f'{D}/vo/tts_text.txt', 'w').write(TEXT); print(len(TEXT), len(PARTS)); print(TEXT)
