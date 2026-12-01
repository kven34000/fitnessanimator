# Tendon training gives you more strength than a barbell — English script
_L = [
# A hook (0-6)
"There's a tissue in your body that nobody trains, and it decides how much strength you can actually use.",  # 0
"Muscles get all the attention. But a muscle never touches the bone directly.",                  # 1
"Between them sits a tendon, and it decides how much of your strength actually gets through.",     # 2
"That's why someone can train for years and still feel fragile.",                                 # 3
"Here are five moves that load this tissue directly. No gym, no barbell, no machines. Let's go.",  # 4
# B dead hang (5-15)
"Move one: the dead hang. Grab a bar shoulder-width apart, arms straight, shoulders down away from your ears.",  # 5
"Lift your feet and just hang. It looks like nothing. That's the point.",                         # 6
"Your muscles barely work, but the tissue in your forearms, elbows and shoulders holds your whole bodyweight in one long tension.",  # 7
"Here's why it works. The muscle produces force. The tendon transmits it.",                       # 8
"Muscle protein rebuilds in days, so muscle grows fast. Tendon collagen rebuilds much, much slower.",  # 9
"That's why a guy can build muscle for a year and still wince reaching for a jar on the top shelf.",  # 10
"A stiffer tendon wastes less of what the muscle produces. More force reaches the bone.",          # 11
"Hang twenty to forty seconds. Rest one minute. Three sets. Under five minutes total.",           # 12
"Too easy? Wear a backpack. Too hard? Start with ten seconds and build from there.",              # 13
"Now the number that makes this matter. Researchers followed almost one hundred and forty thousand adults in seventeen countries.",  # 14
"One measurement: grip strength. Every five kilos of lost grip came with a sixteen percent higher risk of death during the study.",  # 15
"Grip strength predicted it better than blood pressure. It's a signal, not a sentence. But your hands have been talking all along.",  # 16
# C wall sit (17-24)
"Move two: the wall sit. Remember it from school gym class? You probably wrote it off as just a burn in your legs. Big mistake.",  # 17
"It's one of the simplest ways to put slow, constant tension on the tendons around your knee.",    # 18
"Back flat against the wall, feet shoulder-width apart. Slide down until your thighs are parallel to the floor, and hold.",  # 19
"Tendons respond to load at a fixed joint angle. A forty-second hold sends a signal a fast rep never will.",  # 20
"The first twenty or thirty seconds feel like muscle work. Around thirty seconds the burn settles, and the load goes deeper into the joint.",  # 21
"That's the tendon taking over. Hold forty to sixty seconds, three sets, about a minute of rest. Change the depth between sets.",  # 22
"Bonus: big recent reviews found isometric holds lower resting blood pressure better than standard exercise advice. No equipment at all.",  # 23
# D heel drop (24-30)
"Move three: the heel drop. Your Achilles is the strongest tendon in your body. It takes the full load of every step, jump and landing.",  # 24
"And it's one of the most likely to fail with age, because it almost never gets direct work.",     # 25
"The magic is the way down. When you lower your heel slowly, the calf lengthens while still producing force. That's called an eccentric.",  # 26
"Stand on a step with your heels hanging off. Rise on both feet, lift one foot, and lower the working heel for four to five seconds.",  # 27
"Swedish researcher Håkan Alfredson turned this into a protocol. It's still one of the best-studied treatments for Achilles problems.",  # 28
"Healthy tendon? Three sets of eight to twelve per leg, two or three times a week. Lowering phase exactly four seconds. Speed kills the point.",  # 29
# E push-up hold (30-35)
"Move four: the push-up hold. Your upper body has a pushing chain from wrists to elbows to shoulders, and there's a tendon at every link.",  # 30
"Lower until your chest is a few centimeters off the floor. Stop. Hold. Elbows bent, body one straight line.",  # 31
"The difference between a hold that works and a wasted one is intent. You survive a plank. You push a tendon hold. Push the floor away the whole time.",  # 32
"Fifteen to thirty seconds, three sets, forty-five seconds rest. Too hard? Do it from your knees.",  # 33
"Don't chase the shaking. Tendons don't respond to burn like muscles do. Stop while the position is still clean.",  # 34
# F bridge (35-40)
"Move five: the glute bridge hold. The quietest one, and the one people skip the most.",           # 35
"Lie on your back, knees bent, feet flat. Drive through your heels and lift your hips until your body is one line from shoulders to knees. Hold.",  # 36
"It loads the tendons behind your hips and knees, where your glutes and hamstrings attach to the bone.",  # 37
"Tendons heal slowly because they have very little blood supply compared to muscle. That's why a tendon injury can hurt for months.",  # 38
"Hold thirty to sixty seconds, three sets. Too easy? Extend one leg. That doubles the load without a single weight.",  # 39
# G outro (40-43)
"Dead hang, wall sit, heel drop, push-up hold, glute bridge. Five moves, five chains, zero barbells.",  # 40
"Every one is a long hold or a slow lowering instead of a fast rep. That's the difference between training the muscle and training the cable that carries it.",  # 41
"Your ceiling was never willpower. It was the tissue nobody trains. Five minutes, three times a week.",  # 42
"Tell me in the comments which of the five you'll start with first, and subscribe.",               # 43
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
