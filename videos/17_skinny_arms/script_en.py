# Why your arms stay skinny (and how to make them grow) — original script
_L = [
# A hook (0-5)
"You do curls. Lots of curls. And your arms still look the same as last year.",                  # 0
"Skinny arms are one of the most common complaints in any gym. And it's almost never genetics.",  # 1
"It's usually three mistakes. Fix them, and your sleeves start getting tight.",                    # 2
"First, a quick anatomy lesson that changes everything.",                                        # 3
# B anatomy (4-10)
"Your upper arm has two main muscles. The biceps on the front, and the triceps on the back.",       # 4
"Most guys train the biceps like crazy. But the triceps make up about two thirds of your upper arm.",  # 5
"Train only biceps, and you're ignoring most of the arm.",                                        # 6
"There's also the brachialis, under the biceps. When it grows, it pushes the biceps up and makes the arm look thicker from the side.",  # 7
"And your forearms. Big upper arms on thin wrists look unfinished.",                             # 8
# C mistake 1 (9-15)
"Mistake one: ego curls. Too heavy, swinging the whole body, half reps.",                         # 9
"The weight moves, but your back and shoulders do the work. Your biceps barely notice.",         # 10
"Pin your elbows to your sides. Curl all the way up, squeeze, and lower in two to three seconds.",  # 11
"Lighter weight, full range, real control. Your arms will burn like never before.",                # 12
"Add hammer curls, palms facing each other. That's the brachialis and forearm move.",              # 13
# D mistake 2 (14-21)
"Mistake two: no triceps work. Here are the moves that fix it.",                                   # 14
"Dips, on parallel bars or between two chairs. One of the best mass builders for the back of your arm.",  # 15
"Close-grip or diamond push-ups. Hands close together, elbows tucked.",                            # 16
"Overhead extensions. Arms up, lower the weight behind your head. The long head of the triceps gets a full stretch, and that's where growth happens.",  # 17
"Do triceps first in your arm workout. It's the bigger muscle.",                                   # 18
# E mistake 3 (19-26)
"Mistake three: you don't eat enough. This is the big one for skinny guys.",                       # 19
"Arms are small muscles. Your body won't build them if it doesn't have spare energy for the rest of you.",  # 20
"Eat a little more than you burn. Protein at every meal. If the scale doesn't move for two weeks, eat more.",  # 21
"Compound lifts help too. Pull-ups and rows grow your biceps, presses and dips grow your triceps.",  # 22
# F plan (23-29)
"The arm plan. Twice a week, on top of your regular training.",                                    # 23
"Dips: three sets of eight to twelve. Chin-ups, palms facing you: three sets, as many as you can.",  # 24
"Slow dumbbell curls: three sets of ten to twelve. Hammer curls: two sets.",                       # 25
"Overhead triceps extensions: three sets of twelve. And finish with grip work, hangs or squeezes.",  # 26
"Add a rep or a little weight every week. That's progressive overload.",                           # 27
# G outro (28-31)
"Measure your arm today. Check again in eight weeks.",                                             # 28
"Fix the form, train the triceps, eat enough. That's how skinny arms start filling your sleeves.",  # 29
"Drop your arm size in the comments, and subscribe to track your progress with me.",               # 30
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
