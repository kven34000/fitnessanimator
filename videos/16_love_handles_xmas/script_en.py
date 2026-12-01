# Lose your love handles by Christmas — simple morning routine — original script
_L = [
# A hook (0-6)
"Christmas is coming. Family photos, holiday parties, and that soft roll above your belt that just won't leave.",  # 0
"Love handles. The most stubborn fat on a guy's body.",                                           # 1
"Here's the plan: a ten-minute morning routine, plus three simple rules, every day until Christmas.",  # 2
"No gym. No crazy diet. Just you, a bit of floor, and a few weeks.",                              # 3
"But first, the truth nobody likes to hear.",                                                     # 4
# B truth (5-11)
"You can't burn fat from one spot. A thousand side bends won't melt the fat on your sides.",       # 5
"Your body chooses where it loses fat, and for most guys the love handles go last.",               # 6
"So two things have to happen together: lose overall body fat, and build the muscles underneath.",  # 7
"The muscles under your love handles are your obliques. They wrap around your waist like a natural belt.",  # 8
"Strong obliques pull your waist in, improve your posture, and make your midsection look tighter as the fat goes.",  # 9
"So the routine trains your obliques, and the rules take care of the fat.",                       # 10
# C routine (11-22)
"The morning routine. Ten minutes, right after you wake up. Four moves, forty seconds each, twenty seconds rest. Two rounds.",  # 11
"Move one: mountain climbers. Drive your knees to your chest fast. Your heart rate goes up and your whole core switches on.",  # 12
"Keep your hips low and your shoulders over your hands.",                                         # 13
"Move two: the side plank. Forearm under your shoulder, body one straight line, hips up.",          # 14
"Twenty seconds each side. Too easy? Dip your hips down and lift them back up.",                  # 15
"Move three: Russian twists. Lean back, feet up, rotate your chest from side to side.",            # 16
"Don't just move your arms. Turn your ribs. That's what loads the obliques.",                      # 17
"Move four: the plank. Squeeze your glutes, brace your abs, breathe. Hold.",                       # 18
"Two rounds and you're done. Ten minutes. Shower, breakfast, go.",                                # 19
# D rules (20-29)
"Now the three rules that actually burn the fat.",                                                # 20
"Rule one: a small calorie deficit. About three hundred to five hundred calories below maintenance. Not starving.",  # 21
"Protein at every meal keeps you full and protects your muscle while you lose fat.",               # 22
"Rule two: walk. Eight to ten thousand steps a day. Walking burns fat without making you starving hungry.",  # 23
"Rule three: holiday strategy. You're going to parties. Enjoy the main meal, but skip the endless snacks, the sugary drinks and the third dessert.",  # 24
"Alcohol is liquid calories. Pick one or two drinks, not ten.",                                    # 25
"And sleep. Short sleep makes you hungrier and makes your body hold on to belly fat.",              # 26
# E timeline (27-32)
"What to expect. Week one: you feel lighter, less bloated. That's water and less junk.",           # 27
"Week two: your obliques are sore, your jeans close a bit easier.",                               # 28
"Week three and four: the scale drops slowly, half a kilo a week, and your waist starts to tighten.",  # 29
"You won't get a six-pack in three weeks. But you can look and feel visibly tighter in your Christmas photos.",  # 30
"And if you keep going after New Year, those love handles will finally lose the fight.",          # 31
# F outro (32-34)
"Ten minutes every morning, three simple rules. Start tomorrow morning.",                         # 32
"Tell me in the comments how many days you have until Christmas, and subscribe so you don't miss the next one.",  # 33
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
