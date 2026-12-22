# who says what: phrase -> [(speaker, text), ...]; everything else is the narrator. Words and their order must stay as in script_en.py (captions)
CAST = {
 8: [('N', "He fixes the zipper on your old red backpack, and says:"), ('G', "Wear it. Every day. No matter what.")],
 20: [('N', "The bus driver lifts your bag for you, and almost falls over!"), ('D', "What do you have in there?!"), ('N', "You say:"), ('H', "Books.")],
 29: [('N', "That evening, grandpa asks how your day was."), ('H', "Normal,"), ('N', "you say. He writes something down, and coughs to hide a smile.")],
 38: [('H', "Why do I have to wear this stupid thing?!")],
 39: [('N', "Grandpa is quiet for a long time. Then he says:"), ('G', "Two more years. After that, I'll buy you a new one.")],
 59: [('G', "Day one. He lost to his cousin. He tried not to cry. Never again.")],
 60: [('G', "Day one thousand, eight hundred and twelve. He outran the bus! I laughed all night.")],
 61: [('G', "Day two thousand, nine hundred. He wanted to quit. He came back. He's already strong. He just doesn't know it yet.")],
 62: [('N', "And on the last page:"), ('G', "Day three thousand, six hundred and fifty. Now he knows.")],
 63: [('N', "You ask him:"), ('H', "Why didn't you just tell me?")],
 64: [('N', "And he says:"), ('G', "If I told you it was eighty pounds, you would never have put it on.")],
}
REF = dict(N='am_fenrir', G='am_onyx', H='am_puck', D='am_adam')
RECORDED = True                                          # narrator = Alistair Ashford (Magnific), one recording
TEMPO = dict(N=1.09, G=1.02, H=1.06, D=1.10)          # speed-up without changing the pitch
SLOW = {4: .97, 42: .92, 41: .96, 47: .95, 52: .96, 56: .97}   # emotional phrases, multiplier
GAP = 0.16                                              # pause after a phrase
PAUSE = {0: .28, 4: .32, 5: .45, 11: .4, 17: .4, 23: .4, 26: .4, 27: .35, 29: .45, 34: .45, 37: .4, 38: .4, 40: .35, 41: .45, 42: .5, 43: .5, 46: .4, 48: .3, 49: .25, 53: .3, 54: .5, 55: .4, 56: .55,
         59: .35, 60: .35, 61: .45, 62: .55, 63: .45, 64: .8, 69: .3, 70: .4, 71: .3}
INNER = 0.14                                            # pause between speakers inside a phrase
