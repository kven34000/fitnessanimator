# Back not growing? You're training it wrong — English script
_L = [
# A hook (0-8)
"Ever noticed how some guys look powerful without even trying? It's not their arms. It's not their chest. It's their back.",  # 0
"A wide, developed back changes everything: your posture, your silhouette, the way you feel.",     # 1
"It gives you that V-shape. T-shirts fit better, you walk with more confidence, and you look strong even standing still.",  # 2
"But most guys never get there. They hit chest day, curl like crazy, and leave the back for later.",  # 3
"Then they wonder why their body looks flat and narrow after years of training.",                 # 4
"You don't need twenty exercises. You need the right ones, done with precision.",                # 5
"Gym and home versions. Let's build it brick by brick.",                                         # 6
# B lats (7-17)
"Part one: the lats, your foundation. If your chest is your armor, your lats are your wings.",    # 7
"They give you width. But most people never really turn them on.",                               # 8
"They pull with their hands instead of their elbows. The biceps steal the work, and the back stays soft.",  # 9
"Let's fix it. In a pull-up or a lat pulldown, your goal isn't to reach the bar.",                # 10
"Your goal is to drive your elbows down and in, toward your hips. That's what fully loads the lats.",  # 11
"Shoulder-width grip. Best option: neutral grip, palms facing each other. Less stress on the shoulders, more on the back.",  # 12
"Small detail, big change: at the top, let your shoulders rise. That stretch hits the fibers most people ignore.",  # 13
"Training at home? Anchor a resistance band in a door frame and copy the same movement.",         # 14
"Can't do a pull-up yet? Start with negatives. Jump up, then lower yourself slowly for three to five seconds.",  # 15
"Tired? Switch to half reps from the top position. Maximum stretch, maximum growth.",              # 16
# C mid back (17-26)
"Part two: the middle and upper back. Thickness and power.",                                      # 17
"A wide back catches the eye. A thick back gives depth. Traps, rhomboids and rear delts make that 3D look.",  # 18
"And here's the big mistake. People row like it's a speed contest. Jerking the body, swinging the weight.",  # 19
"The secret of a strong back is control, not momentum.",                                         # 20
"Seated row: lean forward ten to fifteen degrees. Pull to your lower chest, elbows close to your body.",  # 21
"At the end, squeeze your shoulder blades like you're cracking a nut between them. Hold for one second.",  # 22
"Lower the weight slowly and feel the stretch. No machine? Use dumbbells or water bottles.",       # 23
"Want it harder? Chest-supported rows on an incline bench. Zero cheating, zero momentum.",         # 24
"In a few weeks your posture changes. People notice before you do.",                             # 25
# D traps rear delts (26-33)
"Part three: traps and rear delts, the finishing touch. They make you look wider and more solid.",  # 26
"Start with face pulls or band pull-aparts. Pull toward your face, elbows high, squeeze your shoulder blades.",  # 27
"Go slow and smooth. That's where the real activation is.",                                       # 28
"Then dumbbell shrugs. The usual mistake: fast up, fast down. Do the opposite.",                   # 29
"Pause at the top, lower slowly, and lean slightly forward so the traps work deeper.",             # 30
"Then reverse flyes. No swinging, every rep under control.",                                     # 31
"Want to feel real growth? Add small pulses after failure. Tiny squeezes of the shoulder blades.",  # 32
# E mind muscle (33-39)
"The mind-muscle connection. You can train for years and look the same. Not because you're lazy, but because there's no connection.",  # 33
"The back is the hardest muscle to control. You can't see it, so you rush, pull with your arms, and move weight without feeling it.",  # 34
"The fix is simple: slow down and focus. Pull with your elbows. Feel your lats spread. Keep your core tight.",  # 35
"On the last set, close your eyes. Focus on your breathing and the movement.",                   # 36
"That's when training stops being just physical. It becomes practice in control.",               # 37
# F outro (38-41)
"Every pull-up, every row, every shrug is not just a movement. It's discipline, repeated hundreds of times.",  # 38
"You're not only building a body. You're building character.",                                  # 39
"And one day you'll look in the mirror and realize it was never about the back. It was about who you became while building it.",  # 40
"If this helped, like, subscribe, and tell me which back exercise you'll start with.",           # 41
]

SEG = []
_t = 0.0
for s in _L:
    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45
DUR = round(_t + 1.5, 1)
