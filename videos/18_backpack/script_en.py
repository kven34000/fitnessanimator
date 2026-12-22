# What if your backpack got heavier every day for ten years? - original story script (NeonFit 18)
# Numbers: pebble 10 g (~1/3 oz). 365 = 3.65 kg (8 lb); 1095 = 24 lb; 1825 = 40 lb; 2920 = 64 lb; 3650 = 36.5 kg (80 lb).
# Weber fraction for lifted weight ~2 % -> 10 lb needs ~3 oz to be noticed. Teens: 8-10 h sleep (AASM/CDC). School bag 10-20 % of body weight (AAP).
_L = [
# A hook (0-6)
"What if your backpack got heavier every single day, for ten years, and nobody told you?",        # 0
"Not by much. One pebble a day. Smaller than a coin.",                                            # 1
"You don't notice. You just think school is getting harder.",                                     # 2
"Then, one day, the strap breaks. For the first time in ten years, you're not wearing it.",       # 3
"And the first thing you do without it, is pick up a car.",                                       # 4
"So who put the pebbles in? And why?",                                                            # 5
# B day one (6-11)
"Day one. You're ten years old. Skinny. You just lost an arm wrestling match to your little cousin.",  # 6
"Your grandpa saw the whole thing. He didn't laugh.",                                             # 7
"He fixes the zipper on your old red backpack, and says: wear it. Every day. No matter what.",    # 8
"You shrug, and walk out the door.",                                                              # 9
"You don't see the secret pocket he sewed into the bottom.",                                      # 10
"One pebble goes in. And in a small notebook, he writes the number one.",                         # 11
# C year one (12-17)
"Year one. Three hundred and sixty-five pebbles. That's eight pounds.",                           # 12
"How do you not feel it? Because your brain only notices big changes.",                           # 13
"With ten pounds on your back, somebody has to add about three ounces before you feel anything.",  # 14
"One pebble is a third of one ounce. To you, it's invisible.",                                    # 15
"But your legs feel it. Your back feels it. And every night, they rebuild a little stronger.",    # 16
"At the end of the summer, you beat your little cousin. You think she let you win.",              # 17
# D year three (18-23)
"Year three. Twenty-four pounds.",                                                                # 18
"Your classroom is on the third floor. Everybody gets there out of breath. You get there talking.",  # 19
"The bus driver lifts your bag for you, and almost falls over. What do you have in there? You say: books.",  # 20
"Soldiers have a name for what you're doing. Rucking. Walking with weight on your back.",         # 21
"It trains your heart like a jog, and your legs, core and back like a workout. At the same time.",  # 22
"And you do it twice a day. Uphill. Because grandpa told you the short road was closed.",         # 23
# E year five (24-29)
"Year five. Forty pounds.",                                                                       # 24
"One morning you're late, and you forget the backpack at home.",                                  # 25
"You run for the bus. And you pass it.",                                                          # 26
"The driver looks at you. You look at the driver.",                                               # 27
"You decide he was just going slow.",                                                             # 28
"That evening, grandpa asks how your day was. Normal, you say. He writes something down, and coughs to hide a smile.",  # 29
# F rules (30-34)
"Then there are grandpa's rules. Rule one: nobody leaves the table hungry. Eggs, meat, potatoes, milk.",  # 30
"Rule two: lights out at ten. Always. You think he's saving electricity.",                        # 31
"He's not. A teenager needs eight to ten hours of sleep, because that's when the body builds.",   # 32
"Rule three: you never take two days off in a row.",                                              # 33
"You think he's strict. You have no idea he's your coach.",                                       # 34
# G year eight (35-43)
"Year eight. Sixty-four pounds. And you've had enough.",                                          # 35
"Your friends have new bags. Light ones. Cool ones. Yours has nine patches, and smells like rain.",  # 36
"You throw it on the floor. The whole house shakes.",                                             # 37
"Why do I have to wear this stupid thing?",                                                       # 38
"Grandpa is quiet for a long time. Then he says: two more years. After that, I'll buy you a new one.",  # 39
"You're about to say no.",                                                                        # 40
"But he bends down to pick it up for you. And he can't. His hands are shaking.",                  # 41
"When did he get so old?",                                                                        # 42
"So you pick it up. With one hand. And you put it back on.",                                      # 43
# H year ten (44-56)
"Year ten. You're twenty. Eighty pounds. Three thousand, six hundred and fifty pebbles.",         # 44
"You're walking home, and the strap finally snaps.",                                              # 45
"The backpack hits the street like a bag of cement.",                                             # 46
"And you feel strange. Light. Like gravity forgot about you.",                                    # 47
"You take one step, and it's too long. You jump, and you almost miss the ground.",                # 48
"Then you hear a scream.",                                                                        # 49
"A small car has rolled off the road, and there's a dog trapped under it.",                       # 50
"Nobody moves. So you do. Feet flat. Back straight. You grab the bumper.",                        # 51
"It's the heaviest thing you've ever felt.",                                                      # 52
"But your legs know this. They've been getting ready for three thousand, six hundred and fifty days.",  # 53
"The wheels leave the ground. The dog runs free.",                                                # 54
"Silence. Everybody is staring at you. But you're staring at the backpack.",                      # 55
"It's open. And thousands of pebbles are rolling down the street.",                               # 56
# I the notebook (57-65)
"You walk home. Grandpa is at the kitchen table, with the notebook in front of him.",             # 57
"Ten years of numbers. And next to the numbers, notes.",                                          # 58
"Day one. He lost to his cousin. He tried not to cry. Never again.",                              # 59
"Day one thousand, eight hundred and twelve. He outran the bus. I laughed all night.",            # 60
"Day two thousand, nine hundred. He wanted to quit. He came back. He's already strong. He just doesn't know it yet.",  # 61
"And on the last page: day three thousand, six hundred and fifty. Now he knows.",                 # 62
"You ask him: why didn't you just tell me?",                                                      # 63
"And he says: if I told you it was eighty pounds, you would never have put it on.",               # 64
# J honest part + outro (65-74)
"Okay. Honest part. The car is the movie version. And please don't load up a kid's school bag. Doctors say ten to twenty percent of body weight, at most.",  # 65
"But the pebble is real. In the gym, it's called progressive overload.",                          # 66
"A little more, so slowly that your body always has time to catch up.",                           # 67
"If you're an adult, start with ten pounds in a backpack. Twenty minutes, three times a week.",   # 68
"Every two weeks, add a pound or two. In a year, you won't recognize your legs.",                 # 69
"Everybody wants to lift the car on day one. Nobody wants to carry the pebble.",                  # 70
"So this year, don't look for the big change. Look for the small one you can repeat.",            # 71
"Tell me in the comments: what's your pebble? And subscribe. One video at a time. You won't even feel it.",  # 72
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
