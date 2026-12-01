# Every body type and how to train for it — English script (estimated timings ~2.7 words/s until the voice is recorded)
_L = [
# A ectomorph (0-12)
"The ectomorph. You're the skinny guy. Long arms, narrow shoulders, a fast metabolism.",          # 0
"You can eat anything you want and not gain a single pound. People call that a gift.",            # 1
"But if you've ever tried to build muscle, you know it's not a gift. It's a curse.",              # 2
"Everything you eat just burns away. You look at a treadmill and lose a kilo.",                   # 3
"You train for months and barely see a difference, while the guy next to you grows just by looking at dumbbells.",  # 4
"Here's what's really going on: a fast metabolism and more slow-twitch fibers. Built for endurance, not for size.",  # 5
"Your body was made to run, not to carry. But that doesn't mean you can't grow. You just need a different plan.",  # 6
"Mistake number one: you don't eat enough. You think you eat a lot. Write down one full day and you'll be shocked.",  # 7
"You need a real surplus: three to five hundred extra calories, every single day. Protein at least one point eight grams per kilo.",  # 8
"Train heavy compound lifts: squats, deadlifts, bench press, overhead press and rows.",          # 9
"Moderate volume. Three to four sessions a week, seventy-five minutes max.",                    # 10
"And cut the cardio. Every mile you run is calories your body could have turned into muscle.",   # 11
# B endomorph (12-22)
"The endomorph. The exact opposite. You gain weight easily. You look at a pizza, and your body already stores it.",  # 12
"Wide frame, naturally higher body fat. It feels like your metabolism works against you.",       # 13
"Ten thousand years ago, when food was scarce, this was a superpower. Today, with food on every corner, you store fat faster than everyone else.",  # 14
"But here's what nobody tells you: endomorphs build muscle really well. Your body is built to grow.",  # 15
"The problem is the muscle is hidden under fat, and the nutrition plan is wrong.",                # 16
"The biggest mistake is a brutal calorie deficit. Your metabolism drops, your body clings to fat, and you lose muscle.",  # 17
"What works: a moderate deficit, high protein to keep your muscle, and strength training as the base. Not hours of cardio.",  # 18
"Muscle is active tissue. It burns calories even at rest. More muscle, higher metabolism.",      # 19
"Put your carbs around your workouts. That's when your muscles actually use them.",              # 20
"Four to five strength sessions a week, plus two or three short walks. Not treadmill marathons that just make you hungrier.",  # 21
# C mesomorph (22-28)
"The mesomorph. You won the genetic lottery, and most people hate you for it.",                  # 22
"Broad shoulders, narrow waist. Muscle comes easy, fat leaves easy. Three months in the gym and you look like you've trained for years.",  # 23
"And that's the trap. When everything works, you never learn discipline.",                       # 24
"Average program, average food, random sleep, and you still look good. So mesomorphs hit a plateau early and stay there forever.",  # 25
"Your enemy isn't your body. It's comfort. You have the highest ceiling of all, and most never reach it.",  # 26
"Train with structure. Cycle strength and hypertrophy phases. Log your numbers and actually beat them.",  # 27
# D skinny fat (28-34)
"Skinny fat. The one nobody talks about. In clothes you look normal. Not fat, not skinny. Just nothing.",  # 28
"Shirt off, it's a different story. No definition, soft belly, arms that look the same flexed and relaxed.",  # 29
"Bulking feels scary, there's already fat. Cutting feels scary, there's no muscle underneath.",   # 30
"The way out is body recomposition. As a beginner, you can lose fat and build muscle at the same time.",  # 31
"Eat at maintenance or two to three hundred below. Protein around two grams per kilo. Lift heavy with progressive overload.",  # 32
"In six to twelve months you'll look completely different, even if the scale barely moves. The worst moves: endless cardio without weights, and dirty bulking.",  # 33
# E dad bod (34-40)
"The dad bod. You used to be in shape. In school, in your twenties. Then work got serious, kids came, sleep disappeared.",  # 34
"Now you're fifteen or twenty kilos heavier. Your back hurts, your knees hurt, and it feels like the window has closed.",  # 35
"It hasn't. It's just a layover. Your muscles keep the nuclei they built before. When you start again, you rebuild much faster than a beginner.",  # 36
"Three full-body workouts a week, forty-five to sixty minutes. Moderate weight, focus on technique. Start easy, progress slowly.",  # 37
"Start with protein. Get it to one point six grams per kilo. Then clean up the rest: save the beer for the weekend, cook at home more.",  # 38
"You didn't gain it in a month, you won't lose it in a month. But in six months you'll be a different man, if you just keep showing up.",  # 39
# F ex-athlete (40-45)
"The ex-athlete. Football, basketball, swimming, wrestling. For years the sport kept you in shape without even thinking about it.",  # 40
"Then the sport ended, and the body built for constant load slowly lost its edge. Not because you got weak. The stimulus disappeared.",  # 41
"The fix: find structure again. Your coordination, body awareness and work capacity are still there. They're just asleep.",  # 42
"Three to four sessions a week with strength and conditioning. Supersets, explosive work. And find the competition again, even if it's just last week's numbers.",  # 43
# G outro (44-46)
"Six types, six different stories, one truth. The plan that works for someone else won't work for you. Find yours.",  # 44
"Use the right strategy, and give it time. Which type are you? Tell me in the comments, and subscribe for more.",  # 45
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
