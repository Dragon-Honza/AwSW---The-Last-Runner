label tld_day4:

$ save_name = (_("TLD - Day 4"))

$ renpy.pause (3.0)
scene kolmchouseday at Pan ((300, 80), (0,80), 5.0) with dissolveslow

$ renpy.pause (2.0)
play music "mx/couch_kol.ogg" fadein 1.5 #Vibin' - The Music Track

m "I woke up slowly, trying to adjust to the shining rays of sunlight that had a tendency to shine directly in my eyes in the morning. I proceeded to get myself ready for the day by going to the kitchen."
m "Much to my surprise, I saw that Logan was already at my house cooking some breakfast. Anna also seemed to be awake, but still looked quite tired from yesterday’s events."

show logan normal at Position(xpos = 0.75) with dissolve
show anna normal flip at left with dissolve

Lg "And you’re awake. Good. I was wondering if you’d fallen into another coma with how late you were sleeping."
c "But it’s only eight in the morning..."
Lg "Thus proving my point."
Lg "Here. I figured that you may want this."
m "He handed me a plate of food, as well as a pepper shaker on the side."
c "Thanks."
Lg "Anything to make you get up faster."
Lg smiling "Heck, you took so long that Anna finished eating before you even woke up."
An disgust flip "Because you barged in here like an uninvited guest, and even had the nerve to wake me up."
An face flip "It would have been nice if I could have slept for a while longer."
Lg normal "Looks like we have two lazy slackers instead of one."
Lg smiling "You two really are a match made in heaven."
An rage flip "What did you mean by that, Logan?!"

menu:
    "I wouldn’t go far as to say that we’re slackers.":
        $ renpy.pause (0.5)
        Lg serious "But it’s the truth."
        Lg "We can’t afford to do nothing if we want to survive."
        c "Says the person who’s favourite hobby is sleep deprivation." #One of my most favourite non-Remy lines
        Lg normal "Touché, [player_name]."
        Lg serious "Still, work has to be done, and you know that."


    "Can't you at least act like a gentleman?":
        $ renpy.pause (0.5)
        Lg "I come from the working class. That class doesn't even know such a word."
        Lg "Work has always been the most sacred thing to us."
        Lg annoyed "Thanks to this, we have always been among the most successful."
        Lg normal "Am I not right, Anna?"


    "No need to call us like that!":
        $ renpy.pause (0.5)
        Lg serious "Wait..."
        Lg "Were you referring to the slacking part or the matchmaking part?"
        c "If you don't want to get hurt, I advise you not to keep provoking."
        $ renpy.pause (2.0)
        Lg "..."


$ renpy.pause (1.5)

Lg normal "Anyways, the plan is simple for today."

if kol_tld_martinaccepted == True:

    jump tld_day4good



label tld_day4end:


$ renpy.pause (4.0)
scene kolmchousestorm at Pan ((300, 80), (0,80), 5.0) with dissolveslow
$ renpy.pause (1.5)

m "Me and Anna hurried back home. Luckily for us, the first raindrops started to fall just as we closed the door."

play music "fx/rainloop_kol.ogg" fadein 1.0

m "Soon, we could hear the rain starting to pour down."

show anna normal with dissolve
$ renpy.pause (1.5)

An face "Looks like we made it just in time."
An sad "I’m pretty sure that you wouldn’t appreciate walking around in soggy clothes, especially with this weather. You’d probably even catch a cold out there."
c "Yeah. Wet clothes aren’t exactly the most comfortable, as you can imagine."
An normal "That’s understandable. Should I make something to eat, or are you not hungry?"
c "I think that I’ll have something later. Strangely enough, I think that today’s work made me lose my appetite."
An "Same here."

show anna sad with dissolve

m "Anna looked at me with a sad smile, as if she wanted to say something."

$ renpy.pause (1.5)

An "..."

$ renpy.pause (0.5)

An sadlove "[player_name], could we have a word? I have a lot on my mind, and I don’t think that I’m able to keep it to myself anymore."

menu:
    "Of course you can.":
    #Time to copy Remy3! Now with extra depression!
    #Says the person who can't even write depression...
    #Damn, just realised that this entire section is cringe
    #Won't change it though. Too lazy.
    #Wait, is this entire mod just in writer purgatory then?
    #Hmmmmm...
        $ renpy.pause (2.5)

        c "Any time, Anna. After all, I’m always here to hear you out and to help you, regardless of what happens to us."
        An face "Thank you, [player_name]."
        An sadlove "I feel that what I’m about to say will probably change the way in which you think of me."
        c "Nothing will be able to change the way in which I feel about you, Anna."
        An "I'm not so sure about that."
        An "I realised something a while ago that has been crushing me ever since I came to that conclusion."
        c "What is it?"

        stop music fadeout (1.5)
        $ renpy.pause (2.0)

        An cry "I-{w=1.0}{nw}"

        show anna cryface with dissolve
        play music "mx/gravity_kol.ogg" fadein 1.0

        An "I am the reason why my world had been destroyed by that fucking comet."

        menu:
            "How so?":
                pass


            "No, you aren’t.":
                $ renpy.pause (0.5)

                $ kol_tld_remytherapycounter += 1

                An "I am, [player_name]."
                An "You wouldn't believe it."



        An cry "By bringing the generators and the PDA here to you, I took away valuable power that could have been used to redirect the comet."
        An "If it wasn’t for my own selfish interests, then everybody would still be alive."

        menu:
            "It didn’t matter if you took those generators.":
                $ renpy.pause (0.5)

                $ kol_tld_remytherapycounter += 1

                An face "Can you give me a reasonable explanation for that?"
                c "The rest of the humans that came to your world wouldn’t have let the dragons use the huge generator in the underground facility to redirect the comet."
                c "They were far too greedy for their own good."
                An cry "So us trying to make peace with them never even mattered in the first place..."


            "You did take them to help me, didn’t you?":
                $ renpy.pause (0.5)

                An face "Yes, but by doing so I left everyone to die a horrible death."
                c "You did what you could, though."
                An cryface "But in the end, it wasn’t enough."
                An cry "It never was."


        $ renpy.pause (0.5)
        An face "I can’t even begin to imagine all the fear and pain everybody felt in those last few moments before the comet hit."
        An cryface "Everybody hoped for me to return with you to try and negotiate with the humans."
        An "All those who were disappointed in me for not returning; thinking that I abandoned them all..."
        An cry "I can hear them cursing my name for letting everybody down."
        c "But what about those that maybe still cared about you in some way? Like Maverick."
        An despair "There’s no one left in my damned world. Not anymore."
        An cry "I know I hated most dragons, including Damion, but even that piece of shit didn't deserve to be wiped out like this."
        An cryface "Dragonkind did not deserve to go extinct."

        menu:
            "They probably understood the situation.":
                $ renpy.pause (0.5)

                $ kol_tld_remytherapycounter += 1

                c "Well, they probably understood how desperate the mission was."
                c "I don’t think that they fully believed that you could find me and bring me back to negotiate with the other humans."
                c "And if they did, chances are, they also believed that I wouldn’t be able to convince the humans to sign a peace treaty."
                c "Not after what happened with Reza."

                show anna rage with dissolve

                An "Reza is the only being who deserved that cruel end!"  with Shake ((0, 0, 0, 0), 2.5, dist=15)

                show anna cry with dissolvemed

                An "But not the rest of those waiting for us."
                An "They entrusted all their hopes and dreams onto me."
                An cryface "And I failed them all."


            "Maybe their deaths weren’t as bad as you may think.":
                $ renpy.pause (0.5)

                An disgust "Are we lying to ourselves now?"
                An face "We both know that everybody died a horrendous death because of my neglect."
                An cry "To be burned alive along with the others..."

                $ renpy.pause (1.5)

                An cryface "That is even worse than dying of cancer."


        $ renpy.pause (1.5)

        An sad "To be honest, I don’t even know why I’m here."
        An face "Why did I escape the fate that everybody else shared?"
        An cry "Nobody deserved it. Except for Reza."
        c "It’s because you volunteered to try and make things right."
        An despair "Without any results."

        $ renpy.pause (0.5)

        An face "..."
        An "Now, I’m all that’s left of my world."
        An "My world has been reduced to a smoldering crater."

        $ renpy.pause (0.5)

        An cry "..."
        An cryface "Nothing even mattered in the first place, did it?"

        menu:
            "Don’t tell that to yourself.":
                $ renpy.pause (0.5)

                c "Please, don’t say such things. You know that it’s not true."
                An cry "..."
                An face "I wanted to save thousands, if not millions, of innocent lives."
                An cry "And all this just so that, in the end, all generations of dragons would perish in that apocalypse."

                $ renpy.pause (1.5)

                An despair "What was the point of even trying?"
                c "The point is to live and thrive. We need to experience new things and spend time with the ones we love."
                c "That’s why we need to try."
                An sad "I guess."


            "We all have to create our own meaning.":
                $ renpy.pause (0.5)

                $ kol_tld_remytherapycounter += 1

                c "It doesn’t matter whether something meant anything or not. We all need to find something that gives us meaning."
                c "That’s all how we could go on without feeling any purpose in life."
                An cry "Like spending time with someone you care about?"
                c "Among other things."
                An sad "I see."



        $ renpy.pause (0.5)
        An cry "Still, how could I ever live with myself now even if I will be cured?"
        An "I had placed a sample of my DNA into a dragon egg, hoping the hatchling inside would develop antibodies capable of destroying cancer cells."
        An "However, since it wasn't my egg, I had to get rid of it, or rather, leave it at the orphanage doorstep, so that I could work on my research without hindrance."
        An "The result is a dragon hatchling without a family and my own still dying body."

        menu:
            "You didn't do it with malicious intent.":
                $ renpy.pause (0.5)

                An "That doesn't excuse me."

                if remystatus == "neutral":
                    An "You could have gone so far if it weren’t for this horrible excuse of a friend."

                else:
                    An "You could have gone so far if it weren’t for this horrible excuse of a partner."

                An sad "Maybe even..."

                $ renpy.pause (1.0)

                An cry "You could have succeeded where I failed and saved everybody."


            "And yet I'm still here with you.":
                $ renpy.pause (0.5)

                $ kol_tld_remytherapycounter += 1

                An "But why? Why would you voluntarily want me dragging you down?"
                c "Because you have a good heart. Yes, you used morally controversial methods, but ultimately, you never intended to hurt anyone."
                c "Your intention was to ensure that, in the near future, no one would ever again have to fear dying of cancer."
                c "And even despite all the obstacles, including the cancer itself and a selfish assistant, you continued the research that would surely have led to the creation of the first serum."

                if kol_tld_martinaccepted == True:

                    c "Once you are cured, you will be able to continue your research alongside that doctor from Martin's group."


                An sad "Thanks, [player_name]."


        $ renpy.pause (0.5)

        An cry "..."
        An sad "I just realised something new from our conversation."
        c "What is it, Anna?"

        if kol_tld_martinaccepted == True:

            An "With Martin and his group here, I realised that there are so many people here that depend on my help."
            An cry "I can see how everybody helps each other, trying to survive in this hostile world."
            An sad "Then there’s me, who will only disappoint yet another group of people that need my help."
            An cry "Sure, it’s great to have a second chance now, but..."
            An sad "What if I end up hurting even more people than I already have?"

            menu:
                "I doubt that they’ll take any offence.":

                    c "I don’t think that it will be quite easy to hurt them, especially after all they went through."
                    c "Besides, I think that the chances are greater that they’ll be offended by Logan far more than everything that you could say."
                    An "But so many of them are afraid of me and are always making an effort to stay out of my way."
                    An "I’ll just scare them away and ruin the potential help this city may receive."
                    c "Nonsence."


                "Then I’ll be here to help you.":

                    $ kol_tld_remytherapycounter += 1

                    c "Remember that I’m an ambassador, Anna. If something were to go seriously wrong, then I’ll be here to help you."
                    An face "Thus wasting your precious time that you could have spent doing something more helpful?"
                    c "Not if the helpful thing {i}is{/i} to try and resolve any conflict between you and the rest of Martin’s group."
                    An cry "I see."



        An emotional "Although, maybe there is still a way to fix my mistakes."
        An "Maybe there is even a chance that I could see-{w=1.0}{nw}"

        $ renpy.pause (1.0)

        c "What are you talking about Anna?"
        c "Wait. {w}Don’t tell me-{w=0.5}{nw}"
        An normal "The portal."
        An "That strange woman did mention that it could be used for time travel, correct?"
        An "With it, I could go back in time and try harder to prevent the comet from hitting."

        menu:
            "It isn’t worth the risk.":

                c "Don’t make such a rash decision. We don’t know what the consequences would be if you were to go back in time."
                c "The risk is far too great."
                An despair "I need to at least {i}try{/i}, though."
                c "I know, Anna. The thing is, we don’t know what would happen if you were to arrive at the other side."
                c "If I had to guess, meeting yourself could probably cause a time paradox if you’re not careful enough."
                c "Maybe something even worse entirely."
                An cry "So even that is a lost hope, then."


            "Running away won’t fix your trauma.":

                $ kol_tld_remytherapycounter += 1

                c "Going through the portal won’t fix your trauma here, Anna."
                c "Remember, if what I understand about time travel is correct, then an entire new timeline will be created."
                c "Sure, you’d be able to prevent the comet from hitting, but only in that specific timeline."
                c "This one will remain unaffected."
                c "You wouldn’t escape from your trauma. In fact, the chances are much higher that you’d only create more."

                $ renpy.pause (1.0)

                An scared "..."
                An cry "I understand."



        $ renpy.pause (2.0)

        An sadlove "Can I ask you an unusual question, [player_name]?"
        c "Go right ahead."
        An "What would you do if I suddenly disappeared?"

        menu:
            "I would immediately go and look for you.":
                $ renpy.pause (0.5)

                $ kol_tld_remytherapycounter += 2

                An emotional "I see."


        c "Why would you ask such ridicilous question?"
        An cry "I don’t know, [player_name]."
        c "..."

        $ renpy.pause (3.0)



        if kol_tld_remytherapycounter > 1:

            An sad "Still, there’s one thing left to tell you now."
            An sadlove "Thank you, [player_name]."
            c "There’s no need to thank me, Anna. I’m always available to help you."
            An love "I know. It just feels so weird to know that somebody cares about me enough to listen to what I have to say."
            An "I haven’t had somebody like that since..."
            An cry "..."
            c "Maverick?"
            An "Yes. Maverick."
            c "Don’t worry, Anna. It’s alright. I’m here for you. {w}Always."
            An cryface "I truly don’t deserve any kindness from you, [player_name]."
            c "You’re the most valuable person I know. Don’t you dare forget that."
            An sadlove "I won’t."

            hide anna with dissolve
            show kolmchousenight behind anna at Pan((0,80),(0,80),5.0) with fade
            $ renpy.pause (2.0)

            m "Anna gave a large yawn, with me following shortly after. I looked at the time and saw that it was quite late into the night."

            show anna sad with dissolve

            c "Well, it seems that it has gotten quite late. I think that we should get ready for bed now."
            c "Would you like to sleep with me tonight?"
            An emotional "Yes, please."
            c "Then follow me."

            hide anna with dissolve

            m "We both prepared for bed while we continued to talk with each other. After we were finished, I climbed into my bed, with Anna climbing in after me."

            if remystatus == "neutral":

                pass

            else:

                m "Anna, however, started to hug me as soon as she got comfortable in the bed, pulling me closer to her."
                m "She gave me a small kiss on the cheek."


            show anna emotional with dissolve

            An "Goodnight, [player_name]."
            c "Goodnight, Anna. Do try and have a good night’s rest."
            An "I’ll try."

            hide anna with dissolve

            m "Just before I drifted to sleep, I felt something wet rolling down on my neck."

            $ renpy.pause (2.0)

            m "A tear."

            scene black with fade
            stop music fadeout (2.0)
            $ renpy.pause (4.0)

            $ kol_tld_remytherapy = True


            jump tld_endingselect
