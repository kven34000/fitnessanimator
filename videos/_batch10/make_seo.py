# Writes videos/<dir>/SEO.md for 10-17; chapter times from vo/segs.json (phrase index -> start).
import json, os
R = '/home/claude/fitnessanimator/videos'
FOOT = '''---
NeonFit: honest fitness, animated. New science-backed workout videos every week.
Subscribe: https://www.youtube.com/@neonfitanime

This video is for education and entertainment, not medical advice. Check with a doctor before starting a new training program.'''
V = {
'10_body_types': ('Every Body Type and How to Train for It', ['Ectomorph vs Endomorph vs Mesomorph: Train for YOUR Body', 'Which Body Type Are You?'],
 'Skinny, endomorph, mesomorph, skinny fat, dad bod or ex-athlete: every body type has its own trap and its own plan. How to eat and train for yours.',
 [(0, 'Ectomorph: the skinny guy'), (12, 'Endomorph'), (22, 'Mesomorph'), (28, 'Skinny fat'), (34, 'Dad bod'), (40, 'Ex-athlete'), (44, 'Find your plan')],
 'body types,ectomorph,endomorph,mesomorph,skinny fat,dad bod,body recomposition,how to build muscle,how to lose fat,workout plan,bulking,cutting,fitness animation,neonfit'),
'11_back_not_growing': ("Back Not Growing? You're Training It Wrong", ['How to Build a Wide V-Shaped Back (Gym and Home)', 'The Back Mistakes Keeping You Narrow'],
 'Pull with your elbows, not your hands. Lats for width, rows for thickness, traps and rear delts for the finish, plus the mind-muscle connection. Gym and home versions.',
 [(0, 'Why the back changes everything'), (7, 'Lats: width'), (17, 'Mid and upper back: thickness'), (26, 'Traps and rear delts'), (33, 'Mind-muscle connection')],
 'back workout,wide back,v shape,lats,pull ups,lat pulldown,rows,face pulls,shrugs,rear delts,home back workout,mind muscle connection,fitness animation,neonfit'),
'12_tendons': ('Tendon Training Beats the Barbell', ['5 Moves That Make You Stronger Without Weights', 'Train the Tissue Nobody Trains'],
 'Muscles produce force, tendons transmit it. Five no-equipment holds and slow lowerings for stronger tendons: dead hang, wall sit, heel drop, push-up hold and glute bridge.',
 [(0, 'The tissue nobody trains'), (5, 'Dead hang'), (14, 'Grip strength and longevity'), (17, 'Wall sit'), (24, 'Heel drop'), (30, 'Push-up hold'), (35, 'Glute bridge hold'), (40, 'Recap')],
 'tendon training,isometric exercises,dead hang,wall sit,heel drops,achilles,push up hold,glute bridge,grip strength,no equipment workout,joint health,fitness animation,neonfit'),
'13_twenty_pushups': ('What 20 Push-Ups a Day Do to Your Body', ['I Did 20 Push-Ups Every Day: Here\'s What Happens', '20 Push-Ups a Day for 6 Months'],
 'Twenty push-ups, less than a minute a day. What changes on day one, week one, month one, three and six months, how to keep progressing, and three mistakes that kill your results.',
 [(0, '20 push-ups a day'), (5, 'Day one'), (10, 'Week one'), (16, 'Month one'), (24, 'Three and six months'), (29, '3 mistakes'), (33, 'Start today')],
 'push ups every day,20 push ups a day,push up challenge,daily push ups,what happens to your body,progressive overload,diamond push ups,home workout,calisthenics,fitness animation,neonfit'),
'14_secret_year': ('What If You Trained in Secret for 1 Year', ['Train in Secret for 1 Year: The Transformation', 'Nobody Knew I Was Training'],
 'No posts, no gym selfies, no telling anyone. One year of training in secret, month by month: the first push-ups, the first pull-up, the plateau, and the day the hoodie comes off.',
 [(0, 'The secret year'), (4, 'Day zero'), (9, 'Month 1'), (15, 'Months 2-3'), (21, 'Months 4-6'), (27, 'Months 7-11'), (33, 'Month 12')],
 'body transformation,1 year transformation,train in secret,motivation,discipline,home workout,pull ups,calisthenics,glow up,fitness animation,neonfit'),
'15_after_gym': ('8 Things After the Gym That Kill Your Gains', ['Stop Doing This After the Gym', 'Why Your Muscles Are Not Growing'],
 'Muscle grows after the gym, not in it. Eight post-workout habits that quietly kill your gains: skipped meals, junk rewards, alcohol, bad sleep, painkillers, ice baths, dehydration and couch mode.',
 [(0, 'Muscle grows after the gym'), (5, '1. Skipping the meal'), (10, '2. The reward meal'), (13, '3. Alcohol'), (16, '4. No sleep'), (20, '5. Painkillers'), (22, '6. Ice bath'), (25, '7. Water'), (27, '8. Couch mode'), (30, 'Recovery formula')],
 'after gym mistakes,muscle recovery,post workout,muscle growth,protein after workout,sleep and muscle,alcohol and gains,ice bath,hydration,fitness animation,neonfit'),
'16_love_handles_xmas': ('Lose Love Handles by Christmas', ['10-Minute Morning Routine for Love Handles', 'How to Lose Love Handles (No Gym)'],
 'A 10-minute morning routine for your obliques plus three simple rules that actually burn the fat: mountain climbers, side plank, Russian twists and plank, a small deficit, walking, and a holiday strategy.',
 [(0, 'Love handles before Christmas'), (4, "You can't spot-reduce"), (11, '10-minute morning routine'), (20, '3 rules that burn fat'), (27, 'What to expect')],
 'love handles,lose love handles,oblique workout,side fat,belly fat,christmas workout,morning routine,mountain climbers,side plank,russian twists,no gym,fitness animation,neonfit'),
'17_skinny_arms': ('Why Your Arms Stay Skinny', ['3 Mistakes Keeping Your Arms Small', 'How to Build Bigger Arms (Fix These 3 Mistakes)'],
 'It is almost never genetics. Ego curls, no triceps work and not eating enough keep your arms small. Arm anatomy, the fixes and a simple twice-a-week arm plan.',
 [(0, 'Skinny arms'), (3, 'Arm anatomy'), (9, 'Mistake 1: ego curls'), (14, 'Mistake 2: no triceps'), (19, "Mistake 3: you don't eat enough"), (23, 'The arm plan')],
 'bigger arms,skinny arms,arm workout,biceps,triceps,hammer curls,dips,overhead extension,brachialis,progressive overload,how to build muscle,fitness animation,neonfit'),
}
def ts(t): t = int(t); return f'{t // 60}:{t % 60:02d}'
for d, (title, alts, desc, ch, tags) in V.items():
    segs = json.load(open(f'{R}/{d}/vo/segs.json'))
    chs = '\n'.join(f'{"0:00" if i == 0 else ts(segs[i][0] - 0.3)} {name}' for i, name in ch)
    md = f'''# SEO: {d}

## Title
{title}

Alternatives:
''' + ''.join(f'- {a}\n' for a in alts) + f'''
## Description
```
{desc}

Chapters:
{chs}

{FOOT}
```

## Tags
```
{tags}
```

## Upload settings
Category: Sports. Language: English. Not made for kids. Thumbnail: covers/en/{d[:2]}.jpg. Extra audio track: Spanish (Spain), free Piper dub.
'''
    open(f'{R}/{d}/SEO.md', 'w').write(md); print(d, len(chs.splitlines()))
