label tld_endingselect:

#This code is an absolute mess
#(Added later) And ungodly inefficient!
#I'm so, so sorry that you have to look at this horrid code management


if kol_tld_martinaccepted == True: #Initiates A, B and C

    if kol_tld_remytherapy == True: #Branches between A and B

        if kol_tld_remytherapycounter <= 1: #Checks if Remy opening up scene failed; plays short Ending E

            jump tld_EndingE

        elif kol_tld_remysleep1 and kol_tld_remysleep2 and kol_tld_remyvideogames == True: #Checks for Ending A

            jump tld_EndingA

        else: #Branches to Ending B

            jump tld_EndingB


    else: #No therapy? Ending C for you!

        jump tld_EndingC



#Why is this code so inefficient?!

elif kol_tld_remysleep1 == False: #Checks for Long Ending E

    if kol_tld_remysleep2 == False:

        if kol_tld_remyvideogames == False:

            if kol_tld_remytherapy == False:

                jump tld_EndingE

            elif kol_tld_remytherapycounter <= 1: #Checks if Remy opening up scene failed; plays short Ending E

                jump tld_EndingE


#Why am I just copy pasting the jump to Ending D here instead of making an actual efficient checklist? Idk...
            else:
                jump tld_EndingD

        else:
            jump tld_EndingD

    else:
        jump tld_EndingD

else:

    jump tld_EndingD












label tld_EndingA:

#Introducing to you: The single most wholesome Remy thing probably ever!
#This, at least in my case, will purify your soul from the horrors of this world.
#Enjoy!

$ save_name = (_("TLD - Ending A"))

$ renpy.pause (2.0)

m "It wasn’t long, however, before I woke up again."
An normal "[player_name]?"

scene kolmchousenight behind anna at Pan((0,80),(0,80),5.0) with dissolveslow

show anna sadlove with dissolve

An "[player_name], are you awake?"
c "I wonder how you came up with that."
An "I’m sorry for waking you up at this time. I heard the rain stopped for a bit, so I wanted to ask you something important."
c "Why? You know that we’re going to have a busy day tomorrow, so we should get as much sleep as we can."
An "I know, [player_name]."
An "It’s just that I have planned something for quite some time now, and I feel that now would be the best time to do that little something."
An face "Maybe this wasn’t the best time after all."

menu:
    "Yeah, we should get back to sleep.":
        $ renpy.pause (1.0)

        An sad "Alright, then. I’m sorry for waking you up."
        c "Don’t worry, Anna."
        c "Goodnight."
        An "Goodnight, [player_name]."

        scene black with fade
        $ renpy.pause (3.0)
        jump tld_Credits




    "No, it’s alright.":
        $ renpy.pause (1.0)

        An sadlove "Are you sure?"
        c "Well, there isn’t really any point in going back to sleep now."
        c "Besides, you made me curious with what you have planned."
        An smirk "I’m sure that you will be even curiouser when we will be outside."
        c "If that's an invitation for another date, then I'm all for it."

        hide anna with dissolve

        m "I switched from my nightwear to my regular clothing while Anna waited outside my room. Soon, I was ready for whatever she had planned at such late time."

        show anna normal with dissolve

        c "Alright, I’m finished. What do you have in store?"
        An "I figured that maybe we should explore the landscape together."
        An smirk "You still need to do your job as ambassador and show me around the environment, after all."
        c "Don’t you think that it’s a bit dangerous to go traveling now?"
        c "What if the storm suddenly returns, or what if one of us gets injured?"
        An face "Oh, come on, where’s your sense of adventure?"
        c "..."
        c "Lead the way, milady."
        An smirk "That’s the spirit."

        $ renpy.pause (1.0)
        scene kolcitynight at Pan ((0, 360), (0, 0), 4.0) with dissolve
        play music "mx/amb/night.ogg" fadein 2.0

        m "Me and Anna went into the cold yet idyllic night. The streets were still wet from the ongoing storm, yet it seemed that nothing had been damaged too seriously."
        m "After a long, quiet walk across the city and the surrounding desert, we stumbled upon a cave."

        scene koldesertcave at Pan ((0, 20), (0, 220), 4.5) with fade
        stop music fadeout (2.0)
        $ renpy.pause (3.0)

        m "And just in time. It’s starting to rain again."

        play music "mx/starlight_kol.ogg" fadein 1.5

        show anna normal with dissolve

        An smirk "Looks like we made it just in time again!"
        c "Well, at least I don’t have to worry about going around in wet clothes."
        An normal "Yup."
        An sad "Still, it’s a bit inconvenient now that we’re trapped here in this cave. I think that we may have to stay here for the night."

        if sebastianunplayed == False:

            c "At least I have some experience with sleeping in caves."
            An normal "You do?"
            c "Yeah. I once went on a camping trip with Sebastian, in which we spent the night in a cave."
            An smirk "I didn’t think you were such camping type."
            c "Well, you experience something new every day."
            An normal "Very true."

        else:
            pass



        $ renpy.pause (1.0)
        c "So, what are we going to do now?"
        An smirk "I think that we should just relax for a bit. I’m still a bit tired of walking that far, after all."
        c "That is a fair point. My legs are feeling very exhausted now."

        show anna sadlove with dissolve

        An "Can we cuddle a bit?"
        c "Of course, Anna."

        hide anna with dissolve

        m "We both lay down on the straw mat, which had likely been left there by ancient nomads."
        c "Comfortable?"

        show anna normal with dissolve

        An smirk "With you here, more than just comfortable."
        An love "I love you [player_name]."
        c "I love you too, Anna."




        if kol_tld_secretending == True: #Secret Ending Time!

            $ save_name = (_("TLD - Ending A Extended"))

            stop music fadeout (4.0)
            $ renpy.pause (3.0)

            play sound "fx/system3.wav"
            s "Victory against Anna detected."

            $ renpy.pause (1.5)

            play sound "fx/system3.wav"
            s "Now initialising Secret Extention..."


            scene koldesertcave at Pan ((0, 20), (0, 220), 4.5) with dissolveslow

            m "A few hours passed before I woke up again. Luckily, it seemed that the storm had mostly calmed down to the point where we could travel without getting wet."
            m "I woke up Anna to let her know that we should get back home before the sun rises."

            show anna face with dissolve

            An normal "Hi, [player_name]. Is it time already?"
            c "Pretty much. The storm has mostly calmed down with the exception of a little wind, so we should get going now before morning hits."
            An "All right."

            hide anna with dissolve

            m "Within an hour, we were back in the city."

            $ renpy.pause (1.5)
            scene kolcitygatenight with fade

            m "Suddenly, however, Anna heard a distantly familiar sound."

            $ renpy.pause (2.0)

            show anna scared with dissolve
            play music "mx/amb/night.ogg" fadein 2.0

            An "Wait, can you hear that?"
            m "I tried to listen for any unusual noises, but couldn’t hear anything."
            c "Sorry, but I can’t hear anything."
            An "It sounds familiar, yet I can’t exactly remember from where. {w}And it seems to come from Logan’s house."
            c "Should I go check it out, then?"
            An normal "Yes. I don't want to spoil such a beautiful night by arguing with some fat grouch like Logan."
            c "Understandable. In that case, I’ll meet you back at our house."
            An smirk "Alright. See you, [player_name]."

            hide anna with dissolve
            scene black with fade
            play sound "fx/steps/rough_gravel.wav"

            m "I started to walk to Logan’s house while Anna continued her path to my house. As I got closer and closer, I could hear some noises coming from inside Logan’s house."

            stop music fadeout (1.0)
            scene kolloganoutnight at Pan ((0, 0), (0, 250), 5.0) with dissolveslow

            m "Eventually, I could distinctly make out what those noises were as I reached Logan’s front door. Luckily for me, it seemed to be unlocked."

            play music "mx/warp_kol.ogg" fadein 1.0

            scene kolloganhousenight at Pan ((0, 220), (0,360), 3.0) with dissolveslow
            $ renpy.pause (4.0)
            scene kollogantvnight at Pan ((0, 200), (0,200), 3.0) with dissolve

            m "After some looking around, I found Logan busy with his repaired television. His hearing was far better than mine and immediately turned the television off when he heard my footsteps enter the room."

            stop music

            show logan tsurprised dk with dissolve

            Lg "[player_name]? What on earth are you doing here at this time?"
            c "I heard some noises and decided that I should investigate."
            Lg tnormal dk "Well, there’s absolutely nothing to worry about. All I did was..."

            $ renpy.pause (1.0)

            Lg tannoyed dk "Uh..."

            $ renpy.pause (1.0)

            Lg "Hmmm..."

            $ renpy.pause (1.0)

            Lg tsmiling dk "Ah. Fix some old speakers and test them out!"
            c "And with what did you test them out?"
            Lg tannoyed dk "Uh..."

            $ renpy.pause (1.0)

            Lg tsmiling dk "A radio, of course!"
            c "So, you’re telling me that you managed to catch a non-existent radio signal late at night and decided that you should broadcast it to the surrounding area?"

            show logan tserious dk with dissolve
            $ renpy.pause (3.0)

            Lg "*sigh*"
            Lg "I’m not good at lying, am I?"
            Lg "Alright, I played some video games and decided to put the audio output extra loud."
            Lg "Surprisingly, this has apparent consequences." #Wow, who would have guessed?
            Lg "Please don’t go and share this information with anybody. I’d hate to hide the fact that I’m procrastinating on work by playing video games."
            c "On one condition."
            c "You'll have to win a single match against me."
            Lg tannoyed dk "This ought to be quite the challenge."

            play music "mx/warp_kol.ogg" fadein 1.0

            Lg tsmiling dk "I'm in."
            Lg "You'll find me much harder to beat than your dragon girlfriend."
            c "Your funeral, Logan."
            Lg tnormal dk "Heh. Talk about hubris."
            Lg "But enough talking. Let's start."
            c "Bring it!"

            $ renpy.pause (1.5)
            scene black with dissolveslow
            $ renpy.pause (3.5)


            $ _game_menu_screen = None
            $ renpy.block_rollback()

            show extra2 at Pan ((450, 0), (540,0), 25.0)
            show koltldcredits1 at right
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at right with dissolvemed
            show koltldcredits2 at right
            with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed

            show rezabitten at Pan ((-500, 56), (-200,0), 24.0)
            show credits1 at left
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at left with dissolvemed

            show credits2 at left with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed

            show remyapt at Pan ((0, 170), (600, 0), 24.0)
            show credits3 at right
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at right with dissolvemed

            show credits4 at right with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed




            show meetinglorem at Pan ((-250, 326), (430, 0), 25.0)
            show credits5 at left
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at left with dissolvemed

            show credits6 at left with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed




            show cgvara at Pan ((0, 326), (1580, 0), 25)
            show credits7 at right
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at right with dissolvemed

            show credits8 at right with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed



            show cganna at Position(xpos=0.8, xanchor='center')
            show credits9 at left
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at left with dissolvemed

            show credits10 at left with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed

            scene logo with dissolvemed

            $ renpy.pause (9.0)

            scene black with dissolvemed

            stop music fadeout 2.0

            $ renpy.pause (4.0)


            $ persistent.kol_tld_endinga = True
            $ persistent.kol_tld_ending_achieved = True
            $ persistent.kol_tld_secretending = True


            play sound "fx/system3.wav"
            s "Ending achieved: Extended [[A]quiring new Hope, or The Secret Ending for short."

            play sound "fx/system.wav"
            s "Congratulations! You have seen the best possible ending in The Last Runner, as well as the secret extension! Looks like randomness has favoured you!"

            play sound "fx/system3.wav"
            s "Feel free to try and get another ending, or just savour this moment."

            jump ml_main_menu


        else:


            $ _game_menu_screen = None
            $ renpy.block_rollback()

            show extra2 at Pan ((450, 0), (540,0), 25.0)
            show koltldcredits1 at right
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at right with dissolvemed
            show koltldcredits2 at right
            with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed

            show rezabitten at Pan ((-500, 56), (-200,0), 24.0)
            show credits1 at left
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at left with dissolvemed

            show credits2 at left with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed

            show remyapt at Pan ((0, 170), (600, 0), 24.0)
            show credits3 at right
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at right with dissolvemed

            show credits4 at right with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed




            show meetinglorem at Pan ((-250, 326), (430, 0), 25.0)
            show credits5 at left
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at left with dissolvemed

            show credits6 at left with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed




            show cgvara at Pan ((0, 326), (1580, 0), 25)
            show credits7 at right
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at right with dissolvemed

            show credits8 at right with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed



            show cganna at Position(xpos=0.8, xanchor='center')
            show credits9 at left
            with dissolvemed

            $ renpy.pause (10.0)

            show black2 at left with dissolvemed

            show credits10 at left with dissolvemed

            $ renpy.pause (10.0)

            scene black with dissolvemed

            scene logo with dissolvemed

            $ renpy.pause (9.0)

            scene black with dissolvemed

            stop music fadeout 2.0

            $ renpy.pause (4.0)



            $ persistent.kol_tld_endinga = True
            $ persistent.kol_tld_ending_achieved = True


            play sound "fx/system3.wav"
            s "Ending achieved: [[A]quiring New Hope, or Ending A for short."

            play sound "fx/system.wav"
            s "Congratulations! You have seen the best possible ending in The Last Runner!"

            play sound "fx/system3.wav"
            s "Feel free to try and get another ending, or just savour this moment."

            jump ml_main_menu







label tld_EndingB:

$ save_name = (_("TLD - Ending B"))

$ renpy.pause (3.0)
scene kolmchouseday at Pan ((300, 80), (0,80), 5.0) with dissolveslow
play music "mx/dash.ogg" fadein 1.0

m "I woke up fairly late in the morning. As I looked outside of my window, I saw that there weren’t any clouds in the skies anymore."
m "I turned to my side and noticed that Anna was still asleep. I decided that it was best to leave her be, however, especially after the events of last evening."
m "I started preparing myself for the day ahead of me. Much to my surprise, however, I found a small note under the front door."
c "{i}Meet me at the city centre at your own pace. And bring Anna with you, of course.{/i}"
c "{i}-Logan{/i}"
c "(What is he up to now?)"
m "I put the note down and started to make breakfast. It didn’t take long for Anna to enter the living room as I started cooking."

show anna normal with dissolve

An "Good morning, [player_name]."
c "Morning, Anna. I see that you decided to sleep in today."
An sad "Wait, I did?"
c "Well, both of us did. Don’t worry about it, though. I’m making breakfast for us, and supposedly, we’re going to the city centre at our own pace."
An "How come?"
c "Apparently Logan left a note saying that we should take our time this morning and meet him at the city centre."
An face "I wonder what he’s up to now."

menu:
    "My thoughts exactly.":
        $ renpy.pause (0.5)

        An sad "Is that so?"
        An smirk "It looks like we think in a very similar way, then."
        c "Let’s be honest here: Logan is so unpredictable in his ways that he has become fairly predictable overall."


    "Let’s worry about it later.":
        $ renpy.pause (0.5)

        An normal "Agreed."
        An "For now, let’s focus on the breakfast."


$ renpy.pause (0.5)
show anna sad with dissolve

An normal "So, what are you making for us?"
c "It isn’t the most original or appetising, but I’m making some baked beans and sausages."
An smirk "Sounds pretty good!"

hide anna with dissolve

m "Anna patiently waited for me as I finished up with the cooking. Soon, the food was ready."

show anna normal with dissolve

c "Here you go, Anna. Hopefully it doesn’t taste {i}too{/i} bad."
An smirk "I’ll judge it soon."
m "We slowly ate our breakfast in silence, with only a few glances being exchanged between us. When we were eventually finished, Anna gave me a slightly concerning look."

show anna sad with dissolve

An "Well, that was..."

$ renpy.pause (0.3)

An "Original."
c "I know. I really need to learn how to make my food not taste like shit at some point."
An normal "Come on, [player_name], I didn't think that it was {i}that{/i} bad."
c "But it could be better."
An smirk "Not better than mine cooking for sure."
An normal "Well, now that we’re finished, do you think that we should go and see what Logan has in store for us?"
c "We don’t have much of a choice, to be honest."
An "Then, let’s go."

hide anna with dissolve

$ renpy.pause (1.0)
scene city at Pan ((0, 360), (0, 0), 5.0) with dissolve
$ renpy.pause (7.0)

scene kolcitycentre at Pan ((0,180),(0,180), 3.0) with dissolve
$ renpy.pause (2.0)
stop music fadeout (2.0)

m "We went to the city centre while having a pleasant conversation with each other. Upon arriving, I was surprised to see Martin also there, standing next to Logan."

show anna normal flip at Position(xpos = 0.10) with dissolve
show logan normal at Position(xpos = 0.75) with dissolve
show martin normal at Position(xpos = 0.90) with dissolve
play music "mx/hydrangea.ogg" fadein 2.0 #Yes, I also decided to copy Bryce3. I cannot come up with an original idea for the life of me...

Lg smiling "Ah, welcome you two. I want to say that it took you long enough to get here, but that little note of mine already said otherwise."
Mt happy "Good morning [player_name]! And an especially good morning to you, Anna!"
c "Morning, Logan. Morning, Martin."
c "How are you two doing?"
Lg normal "Believe it or not, but I actually got a good night’s sleep for once. Turns out having an intense storm break out does wonders to your sleep."
Lg smiling "Looks like our little weatherboy made the right predictions."
Mt serious "Please don’t call me that, Logan."
Mt normal "Now, to answer your question, [player_name], I’m doing fairly well. A bit under the weather, but otherwise, I’m doing good."

show logan serious with dissolve
$ renpy.pause (1.0)

Lg "..."
Lg "Damn it, Martin."
Mt confused "What did I do wrong?"
Lg annoyed "Wait? You didn't notice?"
Mt "Notice what? I’m sorry if I’m sounding a bit oblivious, but I’m genuinely confused."

show logan serious with dissolve
$ renpy.pause (1.0)

Lg "*sigh*"
Lg "Nevermind."
c " I’m sorry to interrupt here, but what are we going to do today? This seems like a strange place to do anything useful."
Lg "You really want to know, huh?"
Lg "Alright, here’s the answer:"
Lg smiling "Nothing!"
An face flip "Are you kidding us? Why did we come here, then?"
Mt normal "To celebrate the storm passing safely, Logan decided that we should take the day off and have a good ol’ fashioned barbeque."
Lg normal "That’s right! I mean, what better way is there to celebrate surviving a near cataclysmic event by cooking meat over an open fire?"
c "I’ll admit, this is really unusual. {w}Even for you, Logan."
Lg "Well, we didn’t have a proper chance to catch up yet, especially with all the things that have been going on."
Lg annoyed "Like, you know, the generators, Anna and Martin joining us, the repairs-{w=1.5}{nw}"
Mt serious "I think that [player_name] gets it, Logan."

menu:
    "Yeah. No need to make a comprehensive list.":
        $ renpy.pause (0.5)

        Lg normal "Suit yourself, then."
        Lg "Remember, lists help you to keep track of your schedules and remind you of what to do."
        Lg annoyed "Or so they taught me at university."


    "Really? But there were still some things that needed explaining.":
        $ renpy.pause (0.5)

        Mt "Alright, even {i}I{/i} could see that what you just said was sarcasm."
        An smirk flip "Looks like you’ve gotten better."
        Mt normal "Spending some time with Logan did help quite a lot."
        An normal flip "Go figure."
        Lg serious "You do realise that I’m still here, right?"
        An smirk flip "Yup."

        $ renpy.pause (0.5)

        Lg "..."



$ renpy.pause (1.0)

Lg normal "In any case, I have some meat and veggies right here."
Lg "Did you bring the matches like I asked you to, Martin?"
Mt normal "Yeah. They should be right here."
m "Martin searched inside his pockets for some time, but couldn’t find what he was looking for."

$ renpy.pause (0.5)


Mt serious "Or still at the house."
Mt "Oops."
Lg serious "So much for bringing everything."
An normal flip "I think I have a solution."
Mt normal "Oh? What’s your idea, Anna?"
An smirk flip "I will do the fire."
An "You should all just stand back, just in case something goes wrong."
c "Seems fair enough."
Mt "Well, just give it your best shot."

$ renpy.pause (1.0)

Lg "Again? Really?"
c "For somebody who hates puns, you sure do seem to pick them up quite quickly."
Lg normal "Oh, shush."

hide anna with dissolve
hide logan with dissolve
hide martin with dissolve

m "Everybody took a few steps back to give Anna some space. She quickly sprayed the firewood, make it burn immediately."

play sound "fx/firex.ogg"

show anna normal flip at Position(xpos = 0.10) with dissolve
show logan normal at Position(xpos = 0.75) with dissolve
show martin normal at Position(xpos = 0.90) with dissolve

An smirk flip "Easy."
Lg annoyed "I wonder how dragon fire would affect the meat."
Mt "If I had to guess, the meat would probably taste the same, as the heat and smoke from the fire doesn’t feel too different from your standard fires."
c "I assure you that you will like it."

hide anna with dissolve
hide logan with dissolve
hide martin with dissolve

m "We talked about random nonsense as we waited for the meat to cook. Martin, it seemed, was a master at cooking meat over an open fire, making sure that the meat never overcooked while also making sure every piece received a fair bit of smoke to add to the flavour."
m "Soon, the food was ready."

show anna normal flip at Position(xpos = 0.10) with dissolve
show logan normal at Position(xpos = 0.75) with dissolve
show martin normal at Position(xpos = 0.90) with dissolve

Mt happy "Alright, food’s done. Who wants what piece?"
Lg "I’ll take the pork chops."
An "I will have those chicken wings."
Mt "I’ll hand the chicken wings to her while I claim ownership of these ribs."
Mt "What do you want, [player_name]?"

menu:
    "Pork chops":
        $ renpy.pause (0.5)

        Lg smiling "A man of culture, I see?"
        Lg "Welcome to the club."
        c "Thanks, I guess."


    "Chicken wings":
        $ renpy.pause (0.5)

        An love flip "Did you take them just because I did?"
        c "I’ll leave that answer for myself."
        An smirk flip "Right!"


    "Ribs":
        $ renpy.pause (0.5)

        Mt happy "Feeling messy today, aren’t we?"
        c "I just like eating ribs, that’s all."
        Mt normal "I’m glad that we see eye to eye on what the best option at a barbeque is."


    "Sausage": # ;)
        $ renpy.pause (0.5)

        Lg smiling "An interesting choice, to be sure."
        Mt happy "I see that [player_name] is feeling a bit adventurous today."
        c "What are you all implying?"
        Lg "Oh, nothing."
        Mt "We’re just seeing that you want some “meat”, that’s all."
        An smirk flip "Just ignore them. They're like teenagers."
        c "Oh..."
        Lg normal "And looks like you ruined it, Martin."
        Mt normal "Well, it was fun while it lasted."


    "Veggie skewers":
        $ renpy.pause (0.5)

        Mt "Going vegetarian, are we?"
        Lg annoyed "Wait, I always thought that you ate meat. Since when did that change?"
        c "Sometimes, it’s just nice to have a meat-free meal."
        Lg serious "Oh, you’re one of {i}those{/i}, aren’t you?"
        Mt confused "Those being?"
        Lg normal "Nevermind. Just an inside reference."


$ renpy.pause (1.0)

Mt normal "Well, now that we all have our food, I suggest that we dig in."
Lg normal "Agreed. I haven’t had anything to eat yet today, so I’m pretty damn hungry."

hide anna with dissolve
hide logan with dissolve
hide martin with dissolve

m "We all started to eat our meals, with everybody showing an expression of satisfaction. It wasn’t long before all our plates were empty."

show anna normal flip at Position(xpos = 0.10) with dissolve
show logan normal at Position(xpos = 0.75) with dissolve
show martin normal at Position(xpos = 0.90) with dissolve

c "Damn, that was good. Where did you learn to cook that well?" #Looks like everyone is a good cook except for MC...
Mt "I knew somebody back in my city that used to hold these amazing barbeque competitions."
Mt happy "All I did was learn from all the contenders."
Mt normal "Though, truth be told, I think the taste also had something to do with Anna’s fire, even if I did say otherwise beforehand."
Lg "Agreed. Not too dry with just the correct amount of smokey flavour. All in all, perfection."
Lg annoyed "Now that I think about it, these pork chops remind me of something that I used to do back in my university days."
An "How so?"
Lg normal "Well, me and my friends would always go to the local ice cream parlour after we had some smoked pork chops. It was kind of our tradition, so to speak."
Lg "I remember that I always used to get a nice bowl of spaghettieis for dessert, with my friends always getting some mango and cherry ice cream."
c "Wait, what? You ate spaghetti as a dessert?"
Lg serious "Are you seriously telling me that you mistook {i}spaghettieis{/i} for {i}spaghetti{/i} just now?"
Mt "I think I know what you’re talking about, Logan."
Mt happy "You’re referring to that one ice cream that looks like spaghetti, correct?"
Lg smiling "The one and only."
An smirk flip "Now I remember! There once was a dragon that actually sold some spaghettieis back home."
An normal flip "It was very tasty with the coffee glaze on top."
Mt normal "So, dragons also had ice cream. Interesting."

$ renpy.pause (1.5)

c "Now that I think about it, where did you even get all this food? There aren’t really any livestock left here, so it can't have been easy to get all this variety."
Lg normal "You can all thank Martin and his group for the food, as everybody somehow managed to bring quite a lot of supplies with him."
Lg "And thanks to the superior preservation technology they still had at Martin’s city, fresh meat could be stored for far, far longer time periods than normal."
c "Martin’s city really seemed like a paradise compared to what we have."
Mt serious "It was. It’s pretty sad to see it all gone, but what else is there that we can do now, except for trying to create a new home here?"
Lg serious "And to think that I almost shot all of you because I thought that you were all raiders in disguise. I shouldn’t have made such a rash decision without thinking it through first."
Mt normal "Don’t worry too much about it. I probably would have done something similar if our roles were switched around."
Mt serious "Still, pointing a gun at our faces was kind of a prick move."
Lg "Yeah, I know. My most sincere apologies about that. I guess that I’ll just have to work on my reactions a bit."
An "Speaking of work: What are we going to do now after we cleaned up the mess?"

if kol_tld_wtpchosen == True:
    Lg "Well, we’re going back to the water treatment plant, of course. No point in just wasting such a beautiful day like this."

else:
    Lg "Well, we’re going back to the factory, of course. No point in just wasting such a beautiful day like this."


An sad flip "True."
Lg normal "I’m just kidding, Anna. Do what you want! I figured that we have kind of been overworking ourselves recently, so a day off wouldn't hurt {i}that{/i} much."
c "You wouldn’t still have that video game system somewhere, do you?"
Lg smiling "It’s still where you last saw it. Knock yourself out."
Mt confused "Wait, what are you talking about?"
Lg normal "I’ll explain later."
Mt serious "Just another thing to add to the list..."

if kol_tld_remyvideogames == True:
    An smirk flip "You're really never going to grow up, are you, [player_name]?"
    c "A part of me will always remain a kid, Anna."
    An normal flip "Since I'm getting a cancer shot today, I wouldn't mind a rematch."

else:
    An face flip "You too? I thought we’d never do childish things again, like that trivia game at the café."
    c "Please! Today you'll get an injection against cancer."
    An smirk flip "Fine, but I’m warning you. I used to play video games too, and no one was better at them than me."



scene black with dissolveslow
$ renpy.pause (7.0)


$ _game_menu_screen = None
$ renpy.block_rollback()

show extra2 at Pan ((450, 0), (540,0), 25.0)
show koltldcredits1 at right
with dissolvemed

$ renpy.pause (10.0)

show black2 at right with dissolvemed
show koltldcredits2 at right
with dissolvemed

$ renpy.pause (10.0)

scene black with dissolvemed

show rezabitten at Pan ((-500, 56), (-200,0), 24.0)
show credits1 at left
with dissolvemed

$ renpy.pause (10.0)

show black2 at left with dissolvemed

show credits2 at left with dissolvemed

$ renpy.pause (10.0)

scene black with dissolvemed

show remyapt at Pan ((0, 170), (600, 0), 24.0)
show credits3 at right
with dissolvemed

$ renpy.pause (10.0)

show black2 at right with dissolvemed

show credits4 at right with dissolvemed

$ renpy.pause (10.0)

scene black with dissolvemed




show meetinglorem at Pan ((-250, 326), (430, 0), 25.0)
show credits5 at left
with dissolvemed

$ renpy.pause (10.0)

show black2 at left with dissolvemed

show credits6 at left with dissolvemed

$ renpy.pause (10.0)

scene black with dissolvemed




show cgvara at Pan ((0, 326), (1580, 0), 25)
show credits7 at right
with dissolvemed

$ renpy.pause (10.0)

show black2 at right with dissolvemed

show credits8 at right with dissolvemed

$ renpy.pause (10.0)

scene black with dissolvemed



show cganna at Position(xpos=0.8, xanchor='center')
show credits9 at left
with dissolvemed

$ renpy.pause (10.0)

show black2 at left with dissolvemed

show credits10 at left with dissolvemed

$ renpy.pause (10.0)

scene black with dissolvemed

scene logo with dissolvemed

$ renpy.pause (9.0)

scene black with dissolvemed

stop music fadeout 2.0

$ renpy.pause (4.0)


$ persistent.kol_tld_endingb = True
$ persistent.kol_tld_ending_achieved = True



play sound "fx/system3.wav"
s "Ending achieved: [[B]ounded by Service, or Ending B for short."

play sound "fx/system.wav"
s "Congratulations! You have seen The Last Runner's good ending! See, Martin could be trusted after all!"

play sound "fx/system3.wav"
s "Feel free to try and get another ending, or just savour this moment."

jump ml_main_menu



#Ya know what? Screw it. I'm copy pasting this code in each individual ending because I can't figure out how to get the ending message to display correctly
#I'll just leave the following code as a comment in case I may need it for later

#label tld_Credits:
#Remember to start with a pause here

#scene black with dissolveslow
#
#$ renpy.pause (5.0)
#
#$ _game_menu_screen = None
#$ renpy.block_rollback()
#
#show extra1 at Pan ((450, 0), (540,0), 25.0)
#show kolcredits1 at right
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#show black2 at right with dissolvemed
#show kolcredits2 at right
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#scene black with dissolvemed
#
#show rezabitten at Pan ((-500, 56), (-200,0), 24.0)
#show credits1 at left
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#show black2 at left with dissolvemed
#
#show credits2 at left with dissolvemed
#
#$ renpy.pause (10.0)
#
#scene black with dissolvemed
#
#show remyapt at Pan ((0, 170), (600, 0), 24.0)
#show credits3 at right
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#show black2 at right with dissolvemed
#
#show credits4 at right with dissolvemed
#
#$ renpy.pause (10.0)
#
#scene black with dissolvemed
#
#
#
#
#show remysad at Pan ((-250, 326), (430, 0), 25.0)
#show credits5 at left
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#show black2 at left with dissolvemed
#
#show credits6 at left with dissolvemed
#
#$ renpy.pause (10.0)
#
#scene black with dissolvemed
#
#
#
#
#show cgvara at Pan ((0, 326), (1580, 0), 25)
#show credits7 at right
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#show black2 at right with dissolvemed
#
#show credits8 at right with dissolvemed
#
#$ renpy.pause (10.0)
#
#scene black with dissolvemed
#
#
#
#show cg1 at Position(xpos=0.8, xanchor='center')
#show credits9 at left
#with dissolvemed
#
#$ renpy.pause (10.0)
#
#show black2 at left with dissolvemed
#
#show credits10 at left with dissolvemed
#
#$ renpy.pause (10.0)
#
#scene black with dissolvemed
#
#scene logo with dissolvemed
#
#$ renpy.pause (9.0)
#
#scene black with dissolvemed
#
#stop music fadeout 2.0
#
#$ renpy.pause (4.0)
#
#
#if kol_tld_endinga == True:
#
#    play sound "fx/system3.wav"
#    s "Ending achieved: [[A]quiring New Hope, or Ending A for short."
#
#    play sound "fx/system.wav"
#    s "Congratulations! You have seen the best possible ending in The Last Runner! I have a feeling that this won't be the last time that he'll want to fly with you..."
#
#    play sound "fx/system3.wav"
#    s "Feel free to try and get another ending, or just savour this moment."
#
#    jump mainmenu
#
#elif kol_tld_secretending == True:
#
#    play sound "fx/system3.wav"
#    s "Ending achieved: Extended [[A]quiring new Hope, or The Secret Ending for short."
#
#    play sound "fx/system.wav"
#    s "Congratulations! You have seen the best possible ending in The Last Runner, as well as the secret extension! Looks like randomness has favoured you!"
#
#    play sound "fx/system3.wav"
#    s "Feel free to try and get another ending, or just savour this moment."
#
#    jump mainmenu
#
#
#elif kol_tld_endingb == True:
#
#    play sound "fx/system3.wav"
#    s "Ending achieved: [[B]ounded by Service, or Ending B for short."
#
#    play sound "fx/system.wav"
#    s "Congratulations! You have seen The Last Runner's good ending! See, Martin could be trusted after all!"
#
#    play sound "fx/system3.wav"
#    s "Feel free to try and get another ending, or just savour this moment."
#
#    jump mainmenu


