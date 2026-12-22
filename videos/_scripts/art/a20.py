from common import *
Y = f'a chubby twenty-year-old man with {HAIR}, a loose orange t-shirt, grey sweat shorts, old white sneakers'
F = f'a lean fit twenty-year-old man with {HAIR}, an orange t-shirt, black running shorts, red running shoes'
W = f'a lean fit twenty-year-old man with {HAIR}, an orange winter jacket, black running tights, red running shoes'
D = 'a small brown and white dog with fluffy fur, the left ear standing up and the right ear hanging down, a blue collar'
DO = 'a small old brown and white dog with fluffy fur, grey fur around the eyes and muzzle, the left ear standing up and the right ear hanging down, a blue collar'
M = 'a kind old man with a white moustache, a brown flat hat, a long grey coat and a wooden cane'
DOG = G8.replace('8 figures', '8 dogs').replace('one figure per cell, same character', 'one dog per cell, same dog').replace('between figures', 'between dogs').replace('Whole body including shoes', 'Whole dog')
S = {
'y20run': ('4:3', sheet(Y + ', out of breath, red face, clumsy,' + RUN + G8)),
'y20act': ('4:3', sheet(Y + ', three-quarter view facing right.' + ACT + '1) tying his shoe, one knee down, tired; 2) standing, holding a torn dog leash, shocked; 3) bent over, hands on knees, breathing hard; 4) lying flat on his back, exhausted; 5) sitting up, pointing at something on the right, arguing; 6) holding up a strip of bacon like an offer; 7) stumbling, arms flying; 8) arms up like a champion, chin up.' + G8)),
'f20run': ('4:3', sheet(F + ',' + RUN.replace('running to', 'sprinting to') + G8)),
'f20act': ('4:3', sheet(F + '.' + ACT + '1) touching a tree trunk on the right with one stretched hand, happy; 2) jumping with both fists up, screaming with joy; 3) turning around, smile disappearing; 4) standing still, arms hanging, shocked; 5) one knee down, arms open to the right; 6) sitting on the ground, head down; 7) looking at small photos in his hand, sad; 8) standing up, determined, fists closed.' + G8)),
'f20hug': ('4:3', sheet(F + ' together with ' + DO + '. They sit on a kitchen floor.' + ACT + '1) he sits, the dog lies next to him; 2) he strokes the head of the dog; 3) the dog puts its head on his knee; 4) he leans down to the dog; 5) he hugs the dog, eyes closed; 6) the dog licks his cheek; 7) he laughs softly; 8) he crouches and offers his arms, the dog stands.' + G8P)),
'w20run': ('4:3', sheet(W + ', the head of ' + DO + ' is looking out of the front of his closed jacket, ears flying, he holds the dog with both arms,' + RUN + G8)),
'w20act': ('4:3', sheet(W + ' together with ' + DO + ' in deep snow.' + ACT + '1) he looks down at the dog, the dog sits; 2) he crouches in front of the dog; 3) he lifts the dog with both hands; 4) he puts the dog inside his jacket; 5) he stands with the dog in the jacket, determined; 6) he holds the dog far out in front of him with straight arms to the right; 7) he hugs the dog, laughing; 8) both look up happy.' + G8P)),
'w20walk': ('4:3', sheet(W + ',' + WALK + G8)),
'dog20run': ('4:3', 'Animation keyframe sheet of ' + D + ', running to the RIGHT, exact side profile view, all eight dogs face right. One COMPLETE gallop cycle, eight clearly DIFFERENT leg positions: 1) all legs gathered under the body; 2) hind legs push off; 3) fully stretched in the air; 4) front legs land; 5) front legs under the body; 6) back arched, hind legs swinging forward; 7) hind legs land; 8) front legs reach forward.' + DOG),
'dog20act': ('4:3', 'Animation keyframe sheet of ' + D + '.' + ' Eight clearly DIFFERENT poses, facing left: 1) sitting and waiting, looking left; 2) looking at its paw like at a watch; 3) tilting its head with pity; 4) eating a strip of bacon; 5) licking its nose, happy; 6) standing, tail up, ready to run; 7) barking; 8) lying down, bored, chin on the paws.' + DOG),
'dog20old': ('4:3', 'Animation keyframe sheet of ' + DO + ', walking slowly to the RIGHT with a slight limp on one hind leg, exact side profile view, all eight dogs face right. One COMPLETE slow walk cycle, eight DIFFERENT leg positions.' + DOG),
'dog20oact': ('4:3', 'Animation keyframe sheet of ' + DO + '. Eight clearly DIFFERENT poses, facing left: 1) sitting down slowly, tired; 2) sitting, looking up with kind eyes; 3) offering its head; 4) lying down; 5) standing in a small red winter coat; 6) sitting in a small red winter coat, tail wagging; 7) looking at an empty plate, offended; 8) sleeping curled up.' + DOG),
'man20': ('4:3', sheet(M + ', sitting on a green-painted wooden park bench, front view. The bench is identical in every cell.' + ACT + '1) sitting, both hands on the cane; 2) lifting one hand to greet; 3) speaking, one finger up; 4) laughing; 5) looking to the right, worried; 6) looking down, sad; 7) speaking softly, hand on heart; 8) wiping his glasses with a cloth, moved.' + G8.replace('no green objects', 'no other green objects')).replace('green-painted wooden', 'dark brown wooden')),
'props20': ('4:3', 'Props.' + O8 + '1) a black street lamp post, full height; 2) a plate with bacon strips; 3) a torn red dog leash; 4) a soft blue couch; 5) a white duck, side view; 6) three old photos of a brown and white puppy; 7) new red running shoes; 8) a stopwatch.'),
'bg_oak20': ('16:9', 'A city park meadow with one huge old oak tree on the right third of the picture, autumn morning, light fog.' + BG),
'bg_oaksnow20': ('16:9', 'The same city park meadow with one huge old oak tree on the right third of the picture, deep winter snow, soft pink sunrise.' + BG),
'bg_living20': ('16:9', 'A small messy living room with a soft blue couch, a television and a window, morning light.' + BG),
'bg_kit20': ('16:9', 'A small kitchen at night, one warm lamp, dark window with snow, dog bowl on the floor.' + BG),
'sidepark': ('21:9', 'Panoramic anime background of a city park path in golden autumn: behind the path a lawn, yellow and orange trees, evenly spaced black street lamps, benches, morning mist.' + SIDE),
'sideparksnow': ('21:9', 'Panoramic anime background of the same city park path in deep winter snow at pink sunrise: snowy lawn, bare trees with snow, evenly spaced black street lamps.' + SIDE),
}
if __name__ == '__main__': js(S)
