# SEO.md for the stories 19-37: python3 tools/seo_story.py  (chapters come from the section marks of videos/_scripts/*.txt)
import json,glob,os
D={
'19_resolution':('What If You Kept Your New Year\'s Resolution for a Whole Year?','What If You Did 10 Push-Ups Every Day for a Year?|The Version of You That Never Quit','Two versions of you wake up on January 1st. One starts with two hours in the gym. The other does ten push-ups. A year later they stand in front of the same mirror.','Real numbers: a new habit takes about 66 days on average, and missing one day does not break it. Never miss twice.','What\'s your ten push-ups?','new year resolution,habits,10 push ups a day,never miss twice,quitters day'),
'20_dog_race':('What If You Raced Your Dog Every Morning for 1 Year?','I Raced My Dog for 365 Days|What If Your Dog Was Your Running Coach?','You bet your dog a slice of bacon: first one to the old oak wins. On day 301 you finally beat him, and it is the worst morning of your life.','Real plan: run one minute, walk two, ten rounds, three times a week. Give it nine or ten weeks.','Who\'s your Biscuit?','running for beginners,run walk method,dog story,running with dog,couch to 5k'),
'21_beat_dad':('What If You Trained in Secret for 1 Year to Beat Your Dad?','I Trained 1 Year for One Arm Wrestling Match|What If Your Dad Was Training Too?','Fifteen Christmases, fifteen lost arm wrestling matches. This year you train in the garage at 5 a.m. You are not the only one with a secret.','Real advice: hang, carry, squeeze a towel two or three times a week. In arm wrestling keep your shoulder behind your hand.','Who do you still want to beat?','arm wrestling,grip strength,secret training,dad and son,pull ups'),
'22_floor_100':('What If You Lived on the 100th Floor and the Elevator Broke?','2,000 Stairs Every Day for 1 Year|What If You Climbed 100 Floors Every Day?','Two thousand steps up, every day, with groceries. By day 300 people come to the lobby to watch. But somebody on floor 57 has been watching all along.','Real numbers: about five flights a day is linked with roughly 20 percent less heart disease in a large study.','Which floor do you live on?','stairs workout,climbing stairs every day,stair climbing benefits,cardio at home,legs'),
'23_future_self':('What If Your Future Self Came Back to Train You Every Night?','My 70-Year-Old Self Made Me Squat|What If You Trained for the Person You\'ll Be at 70?','He is seventy, he has your eyes, and he is angry. Every night at midnight he falls out of your closet and says one word: again.','Real fact: in a well-known study people around ninety trained their legs for eight weeks and more than doubled their strength.','What would the 70-year-old you say?','future self,squats every day,strength training,longevity,exercise and aging'),
'24_one_more_pushup':('What If You Did 1 More Push-Up Every Day for a Year?','66,795 Push-Ups in 365 Days|Day 1: 1 Push-Up. Day 365: 365.','Day one, one push-up. Day 365, three hundred and sixty-five. On day 214 you cannot even stand up, and the number on the wall still goes up.','Real plan: three days a week, five sets, stop two before failure, and pull something for every push. Bodies need rest days.','How many can you do right now?','push ups every day,1 more push up every day,365 push ups,push up challenge,calisthenics'),
'25_birthday_letters':('What If Your Dad Left You a Workout for Every Birthday?','10 Boxes, 10 Letters, 1 Key|The Last Workout From My Dad','Ten boxes, one for every birthday from eight to seventeen. He is not here anymore, but every year on the same morning he is still your coach.','Real advice: kids and teenagers need about an hour of movement a day. Light, well-taught strength training is safe for them.','What would be in your box for an eight-year-old?','emotional story,dad story,workout for kids,pull ups,jump rope'),
'26_brother':('What If You Carried Your Little Brother to School for 10 Years?','3 Miles on My Back, Every Day for 10 Years|What If Your Brother Was Training Too?','Three miles over a hill, on your back. He is 40 pounds on day one and 130 in the last year. Then one night your leg breaks, and he is the only one there.','Real exercise: loaded carries. Two heavy bags, thirty seconds, a minute of rest, five times.','Who carried you?','farmers carry,loaded carries,brothers story,progressive overload,rucking'),
'27_bully':('What If the Scariest Guy in School Was Secretly Training You?','I Found His Notebook. My Name Was on Every Page|10 Years With the Scariest Guy in School','He takes your seat, so you run. He puts your bag on the roof, so you climb. Ten years later you find his notebook, and your name is on every page.','Bullying is not training. If somebody makes your life smaller every day, tell a parent, a teacher or someone you trust.','Who made room for you?','school story,anti bullying,running a mile,climbing,training motivation'),
'28_grandma':('What If Your Grandma Was Secretly Training You Your Whole Life?','Grandma Was a Captain|She Made Me Carry the Pumpkins','She drops her glasses forty times a day. The salt is on the third floor. The pumpkins do not like the cellar. Then one night eleven people are stuck on a mountain, and the whole village looks at your grandma.','Real test: how many times can you stand up from a chair in 30 seconds with your arms crossed? At sixty, twelve or more is good.','What did your grandma make you carry?','grandma,secret training,functional training,sit to stand test,mountain rescue'),
'29_phone_pushups':('What If Every Phone Unlock Cost You 10 Push-Ups?','140 Unlocks = 1,400 Push-Ups|What If Your Phone Made You Pay in Push-Ups?','You unlock your phone 140 times on day one. That is 1,400 push-ups, because you wanted to know what time it is.','Do not start with a thousand push-ups. One per unlock is enough. Short sets through the day, exercise snacks, really add up.','How many times did you unlock it today?','phone addiction,screen time,exercise snacks,push up challenge,digital detox'),
'30_dollar_pushup':('What If You Got $1 for Every Push-Up for 1 Year?','1 Push-Up = $1|How Much Money Could You Make With Push-Ups?','A yellow machine in the park pays one dollar for every push-up. By day 40 you have eleven thousand dollars, and you cannot hold a spoon.','Real advice: tendons get stronger much slower than muscles. Add a little every week and take two or three days off.','How many could you do today, for a dollar each?','push ups for money,1 dollar per push up,elbow tendon,push up challenge,rest days'),
'31_walk_friend':('What If You Walked 3,000 Miles to Say Sorry to Your Friend?','Walking Across America for One Sentence|He Was Walking Too','From one ocean to the other, six million steps, one bad map and one sentence you cannot get right. In a storm in Kansas somebody is walking towards you.','Real numbers: crossing America on foot takes most people five to seven months. Start with two miles and add a little every week.','Who\'s your Theo?','walking across america,walking every day,friendship story,long distance walking,10000 steps'),
'32_bull':('What If You Lifted a Calf Every Day Until It Was a Bull?','The Legend of Milo, Day by Day|Day 1: 70 lb. Day 100: 260 lb.','A calf is born at four in the morning, and you pick him up. Every day he is two pounds heavier. One day it has to stop.','Real rule: progressive overload works for months, not forever. When it stops, take an easier week or change the exercise.','What\'s the heaviest living thing you\'ve ever lifted?','milo of croton,progressive overload,lifting a bull,strength training,deadlift'),
'33_legs_quit':('What If You Skipped Leg Day for 10 Years and Your Legs Quit?','My Legs Left Me a Letter|520 Leg Days, Zero Attended','You wake up with the chest of a superhero and two empty pants. Your legs are already on a bus.','Real 15-minute leg day: squats 3x10, lunges 3x8 per side, glute bridges 3x15, calf raises. Twice a week.','When was your last leg day?','leg day,never skip leg day,leg workout at home,squats,funny gym story'),
'34_time_loop':('What If You Were Stuck in the Same Gym Day 1,000 Times?','Day 1,000 of My First Day at the Gym|What If Your Muscles Reset Every Morning?','Same song, same coffee, same guy who drops the same plate on the same foot. Every morning your muscles are gone. Only the skill stays.','Real fact: in the first weeks most of your strength gain comes from the nervous system, not from bigger muscles.','What was your most embarrassing first-day moment?','time loop,first day at the gym,gym anxiety,neuromuscular adaptation,squat technique'),
'35_swim_school':('What If You Had to Swim to School Every Day for 6 Years?','1 Mile of Cold Water, Every Morning|The Island With No Ferry','The ferry sank, the mayor says maybe next year, and the school is on the other side of the bay. Six years later there is a ship on the rocks.','Please do not try this. Learn to float first, never swim alone, look at the water before you go in, and throw something that floats instead of jumping.','Can you swim?','swimming every day,learn to swim,water safety,open water swimming,island story'),
'36_push_car':('What If You Pushed Your Broken Car to Work Every Day for 1 Year?','3,000 lb, 2 Miles, Every Morning|We Push at Six','Your car is called Brenda, and she is dead. So you put your hands on the back and push. First people laugh, then they film it, then they come to help.','Do not push a car on a public road. In the gym this is called a sled push. No sled? Walk fast up a hill, six times.','What\'s the name of your car?','sled push,pushing a car,leg strength,hill walking,community story'),
'37_firefighter':('What If You Failed the Firefighter Test 9 Times?','Test 10 Was Real|4 Seconds Too Slow','Eight stations, ten minutes and twenty seconds, fifty pounds on your back. Nine times the captain shakes his head. On the tenth time the alarm is real.','The test is real: it is called the CPAT. Never run into a burning building: get out, stay out and call for help. Check your smoke detectors tonight.','What did you fail, and go back for?','firefighter test,CPAT,firefighter training,stair climb weighted vest,never give up')}
for k,(t,alt,d,real,q,tags) in D.items():
    segs=json.load(open(f'videos/{k}/vo/segs.json')); i=0; ch=[]
    for l in open(f'videos/_scripts/{k}.txt'):
        l=l.strip()
        if not l: continue
        if l[0]=='#': ch.append([segs[min(i,len(segs)-1)][0],l[1:].strip()])
        else: i+=1
    ch[0]=[0,'What if']; out=[ch[0]]
    for c in ch[1:]:
        if c[0]-out[-1][0]>=10: out.append(c)
    f=lambda s:{'HONEST':'The honest part'}.get(s,s.capitalize())
    C='\n'.join(f'{int(a//60)}:{int(a%60):02d} {f(n)}' for a,n in out)
    assert len(t)<=100,(k,len(t))
    n=k[:2]
    open(f'videos/{k}/SEO.md','w').write(f"""# SEO: {k}

## Title
{t}

Alternatives:
- {alt.split('|')[0]}
- {alt.split('|')[1]}

## Description
```
{d}

Chapters:
{C}

{real}

{q} Tell me in the comments.

---
NeonFit: what-if training stories, animated.
Subscribe: https://www.youtube.com/@neonfitanime

This video is for education and entertainment, not medical advice. Check with a doctor before starting a new training program.
```

## Tags
```
what if,what if you,training animation,anime workout,{tags},motivation,neonfit
```

## Upload settings
Category: Sports. Language: English. Not made for kids. End screen: last 6 s. Audio tracks: ES, FR, AR (Audio ES|FR|AR/{n}).
""")
