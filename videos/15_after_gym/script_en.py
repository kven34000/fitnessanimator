# Things you do after the gym that stop your muscles from growing — original script
_L = [
# A hook (0-5)
"You train hard. You sweat, you push, you hit every set. And your muscles still don't grow.",     # 0
"Here's the thing most people miss: muscle doesn't grow in the gym.",                            # 1
"In the gym you break it down. It grows after, while you recover.",                               # 2
"So what you do in the hours after training decides whether that workout counts.",               # 3
"Here are eight things you do after the gym that quietly kill your gains.",                       # 4
# B 1 skip food (5-10)
"Number one: you skip the meal. You think not eating after training burns more fat.",              # 5
"But your body needs building material right now. No protein, no repair.",                       # 6
"Get a real meal with twenty to forty grams of protein within a few hours. Chicken and rice, eggs, a shake.",  # 7
"The so-called anabolic window isn't thirty minutes. But skipping food until tomorrow is a waste of the workout.",  # 8
"And over the whole day, aim for about one point six grams of protein per kilo of bodyweight.",   # 9
# C 2 junk reward (10-14)
"Number two: the reward meal. I trained, so I deserve a pizza and a soda.",                       # 10
"One burger won't ruin you. But if every workout ends with a thousand calories of junk, the fat grows faster than the muscle.",  # 11
"Reward yourself with real food. Your body treats the hours after training like a construction site. Don't deliver garbage.",  # 12
# D 3 alcohol (13-17)
"Number three: drinks after the gym. Alcohol slows down muscle protein synthesis, the exact process that builds muscle.",  # 13
"It also wrecks your sleep, dehydrates you and lowers recovery hormones.",                       # 14
"One beer isn't a disaster. A night out after leg day is throwing that leg day away.",           # 15
# E 4 no sleep (16-21)
"Number four: you don't sleep. Gaming until three in the morning, scrolling in bed.",             # 16
"Deep sleep is when your body releases most of its growth hormone and repairs muscle.",            # 17
"Sleep five hours and your strength, recovery and even your testosterone take a hit.",            # 18
"Seven to nine hours. Phone away, dark room, same time every night. It's the cheapest supplement in the world.",  # 19
# F 5 painkillers (20-23)
"Number five: popping painkillers for normal soreness. High doses of anti-inflammatory pills may blunt part of the growth signal.",  # 20
"If you're injured, follow your doctor. But regular muscle soreness? Let it do its job.",          # 21
# G 6 ice bath (22-26)
"Number six: the ice bath right after lifting. Feels hardcore. But studies show cold water right after strength training can reduce muscle growth over time.",  # 22
"Inflammation is part of the repair signal. Shut it down instantly and you mute the message.",    # 23
"Cold exposure is fine on other days, or long after training. Just not as your post-workout ritual if size is the goal.",  # 24
# H 7 water (25-28)
"Number seven: you forget water. You lose a lot of fluid when you sweat. Even slight dehydration makes you weaker and slower to recover.",  # 25
"Drink after training, and through the rest of the day. Clear-ish urine is the simple check.",     # 26
# I 8 lying all day (27-31)
"Number eight: total couch mode. You trained, so you lie down for the rest of the day.",           # 27
"Light movement after training, like a walk, gets blood flowing and actually speeds up recovery.",  # 28
"Rest doesn't mean frozen. It means easy.",                                                      # 29
# J recap (30-34)
"Let's recap the recovery formula. Eat protein. Skip the junk reward. Go easy on alcohol.",         # 30
"Sleep seven to nine hours. Save the painkillers and ice baths for when you really need them.",    # 31
"Drink water, and keep moving lightly.",                                                         # 32
"The workout is the spark. Recovery is the fire. Feed the fire.",                                # 33
"Which of these eight were you doing? Be honest in the comments, and subscribe for more.",         # 34
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
