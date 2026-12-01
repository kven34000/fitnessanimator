# What if you trained in secret for one year and told no one? — original story script
_L = [
# A hook (0-5)
"What if you trained in secret for one full year, and told absolutely no one?",                  # 0
"No posts. No gym selfies. No telling your friends you started working out.",                     # 1
"Just you, an alarm clock, and a promise you made to yourself.",                                 # 2
"This is what that year would look like, month by month.",                                       # 3
# B day 0 (4-9)
"Day zero. You look in the mirror. Skinny arms, soft belly, tired eyes.",                         # 4
"Everybody has an opinion about you, and nobody expects anything.",                              # 5
"That's your advantage. When nobody watches, nobody can tell you to quit.",                      # 6
"There's a reason to stay quiet. Studies on goals suggest that announcing them can feel like progress, and make you less likely to do the work.",  # 7
"So you hide it. Baggy hoodie. Same routine on the outside. A different life on the inside.",     # 8
# C month 1 (9-15)
"Month one. Alarm at six. Push-ups, squats, plank. Twenty minutes in your bedroom before anyone wakes up.",  # 9
"Week one is brutal. Everything hurts, and nothing changes in the mirror.",                      # 10
"But inside, your nervous system is already learning. Every rep gets a little easier.",          # 11
"You start eating differently. More protein, less junk. Nobody notices you skipped the pizza.",   # 12
"The hardest part isn't the workout. It's the days you don't feel like it. You do it anyway.",    # 13
"Thirty days. The first promise kept.",                                                          # 14
# D months 2-3 (15-21)
"Month two. You buy a cheap pull-up bar for your door. First you can't do a single rep.",         # 15
"So you hang. Then you jump up and lower yourself slowly. Then one day, you pull your chin over the bar. Alone. In your room.",  # 16
"Nobody claps. You don't need them to.",                                                          # 17
"Month three. Your clothes fit differently. Your posture changes. You sleep better.",             # 18
"Someone at school asks if you changed your hair. You just shrug.",                              # 19
"Ninety days. Your body is starting to believe you're serious.",                                  # 20
# E months 4-6 (21-27)
"Month four. You find a secret spot: an empty garage, a park at night. Dips, rows, sprints.",     # 21
"Month five. The beginner gains slow down. This is where most people quit. You don't, because no one knows you could.",  # 22
"You add weight. A backpack full of books. Slower reps. Harder variations.",                     # 23
"Month six. You catch your reflection and stop for a second. Shoulders. Arms. A line on your stomach.",  # 24
"The hoodie is getting tight across the chest. You buy a bigger one.",                           # 25
"Half a year. A hundred and eighty days of choosing yourself.",                                  # 26
# F months 7-11 (27-33)
"Month seven. People start talking. Did he get taller? Is he doing something?",                   # 27
"Month eight. A friend bumps into you and says you're like a wall. You just smile.",              # 28
"Month nine. You can do fifteen pull-ups, forty push-ups, a minute in a plank without shaking.",   # 29
"But the real change is in your head. You keep promises now. To yourself, first.",               # 30
"Month ten, month eleven. Training isn't a project anymore. It's who you are.",                   # 31
"Discipline replaced motivation a long time ago.",                                                # 32
# G reveal (33-38)
"Month twelve. Summer. The beach, the pool, a group of friends. Everyone pulls off their shirts.",  # 33
"You take off the hoodie.",                                                                       # 34
"Silence. Then: Wait. When did this happen?",                                                     # 35
"You could explain. Three hundred and sixty-five mornings. Thousands of reps. Every pizza you didn't eat.",  # 36
"But you just say: I've been busy.",                                                              # 37
# H outro (38-40)
"The secret was never the program. It was doing it for you, not for an audience.",                # 38
"Start your secret year today. Don't tell anyone. Just tell me in the comments: day one. And subscribe.",  # 39
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
