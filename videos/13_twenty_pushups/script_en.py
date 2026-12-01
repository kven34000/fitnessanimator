# What 20 push-ups a day actually do to your body — original script
_L = [
# A hook (0-5)
"Twenty push-ups. Less than a minute a day. No gym, no equipment, no excuses.",                  # 0
"Sounds too small to matter, right? That's exactly why almost nobody does it.",                   # 1
"So what actually happens to your body if you do twenty push-ups every single day? Day one, week one, month one, and beyond.",  # 2
"First, the muscles. A push-up hits your chest, your front shoulders and your triceps.",          # 3
"Your abs and glutes work too, holding your body in one straight line. It's a moving plank.",      # 4
# B day 1 (5-10)
"Day one. If you haven't trained in a while, twenty in a row might be impossible. That's fine.",   # 5
"Split them: four sets of five, spread through the day. Morning, lunch, afternoon, evening.",      # 6
"Still too hard? Do them on your knees, or with your hands on a bench. The angle makes it easier.", # 7
"Day two, you'll feel it. Sore chest, sore arms. That soreness is small damage your body is about to repair.",  # 8
"Don't stop. Light movement actually helps the soreness pass faster.",                            # 9
# C week 1 (10-16)
"Week one. Here's the surprise: you'll get stronger before your muscles grow.",                    # 10
"Your nervous system learns the movement. It recruits more muscle fibers and fires them in better sync.",  # 11
"That's why the reps feel easier by day five, even though nothing looks different yet.",           # 12
"Your wrists, elbows and shoulders adapt too. Tendons get used to the load.",                     # 13
"And something else happens: a tiny daily win. You did what you said you'd do. That changes how you see yourself.",  # 14
"Consistency is a muscle too. Twenty push-ups trains it every morning.",                          # 15
# D month 1 (16-24)
"Month one. Twenty reps every day is six hundred push-ups a month.",                              # 16
"Now real changes start. Your chest feels firmer, your triceps get a little sharper, your posture opens up.",  # 17
"But here's the honest part. If twenty push-ups stay easy, your body stops changing.",             # 18
"Muscles grow from progressive overload. More reps, more time under tension, or a harder variation.",  # 19
"Slow it down: three seconds down, pause at the bottom, explode up. Same twenty reps, double the work.",  # 20
"Or level up: feet on a bench for decline push-ups, more upper chest and shoulders.",             # 21
"Close hands for diamond push-ups to hit the triceps. Wide hands for more chest.",                # 22
"Eat enough protein, and sleep. Push-ups break the muscle down. Food and sleep build it back bigger.",  # 23
# E 3-6 months (24-30)
"Three months. Eighteen hundred push-ups. You can do twenty in one set without stopping, maybe forty.",  # 24
"Your shoulders look rounder, your arms fill your sleeves, and your heart and lungs handle effort better.",  # 25
"Six months. Over three and a half thousand reps. For a beginner, that's a visibly different upper body.",  # 26
"Push-ups won't give you huge legs or a big back. Add squats and some pulling, and you have a complete program.",  # 27
"But as a daily habit, nothing is simpler. It takes one minute and one square meter of floor.",   # 28
# F mistakes (29-34)
"Three mistakes that kill your results.",                                                        # 29
"One: hips sagging. Your lower back takes the load instead of your chest. Squeeze your glutes.",   # 30
"Two: elbows flared straight out to the sides. Keep them at about forty-five degrees to protect your shoulders.",  # 31
"Three: half reps. Chest down to a fist above the floor, arms fully straight at the top.",         # 32
# G outro (33-35)
"Twenty push-ups a day won't change your body overnight. But in six months, you won't recognize it.",  # 33
"Start today. Do your first twenty right now, and write 'day one' in the comments. Subscribe and come back on day thirty.",  # 34
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
