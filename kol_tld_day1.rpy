label tld_day1:

$ save_name = (_("TLD - Day 1"))

$ remydead = True
$ adinedead = True
$ brycedead = True
$ loremdead = True


scene black with fade
stop music fadeout (2.0)
$ renpy.pause (2.0)

scene city at Pan ((0, 360), (0, 0), 4.0) with dissolve
play music "mx/judgement.ogg" fadein 0.5

show anna sad flip at left with dissolve

m "Unfortunately, Reza managed to shoot Anna in the leg and me in the armpit. With a large bite wound on his side, he succeeded in escaping through the portal, while I was searching the adjacent rooms for a first-aid kit."
m "After a few minutes of searching, a human soldier appeared behind me, telling me that he knew everything and that he would help us. While another human soldier was telling her the same thing, the first one led me toward the portal, promising that both civilizations would be saved."
m "They placed an oxygen mask on my face, but within a few minutes, it put me into a coma; then I woke up in my city - completely deserted. A few days later, Anna found me and told me everything that had happened while I was in a coma."
m "I began to suspect that something was wrong. When we tried to return to the dragon era through the portal, we discovered that it wasn't possible. It was as if that world had ceased to exist."
m "Not long after, Izumi appeared and told us that the dragon world had been destroyed by that gigantic comet, and that it was necessary to return to the very first day I had set foot in the dragon world. Anna, however, could not come with us, which broke my heart."
c "I need to stay and protect Anna. She can’t be left alone in a world as desolate as this. She won’t survive!"
As "Do you think I’ll let you do what you want when everything has already been destroyed by the comet? If you refuse, nothing will be changed and the dragons will be gone forever."
An face flip "Please, [player_name]. Leave. You need to go and save them all."
c "Anna, I’m not prepared to go through the portal and leave you behind. It would be extremely cruel of me to ruin any sense of hope you may have after everything you went through."

show anna ntdespair flip at left with dissolve

An "This isn’t just about me or what I want! I am dying anyway! If my sacrifice leads to the salvation of both civilizations, I am willing to stay here." with Shake ((0, 0, 0, 0), 3, dist=20)
As "She has a point. It would be wise of you to listen. Besides, you’ll forget most of the things you do now when you step through the portal."
c "(There just has to be another way...)"
m "Suddenly, I remembered Lorem and Ipsum’s theories on time travel and different timelines. Maybe there was still a glimmer of hope left."
c "Wait. What if only one of us traveled back in time instead of us both? Wouldn’t that simply cause another timeline to be created?"
As "..."
As "Are you suggesting that I should be the only one to go through the portal?"
c "Yes. If what I believe about time travel seems to be correct, then you should be able to work with the version of me that appears in the newly created timeline."
c "Remember, if both of us went, then that would most likely drain the last reserves of energy left for Anna to use."
c "Thousands upon thousands have gone from the city through the portal. Add that to the energy already used by me while I was put in a coma by the other humans, and you have enough energy to activate the portal one more time at best."
An sad flip "..."
c "As long as simply one of us goes through, we can try again while Anna can survive in this harsh world."
An face flip "This is starting to get confusing…"
As "You really do not wish to listen, do you?"

$ renpy.pause (2.0)

As "*sigh*"
As "Very well. I’ll step through the portal and let you have your way. Only remember that you have doomed yourself and your companion in this timeline."

stop music fadeout (2.0)
play sound "fx/tel.wav"
$ renpy.pause (5.5)
hide anna with dissolve

m "Izumi activated the portal and stepped through it. After a flash of blinding light she disappeared, presumably back to the day of my arrival."
m "I looked at Anna. She seemed to have a confused yet grateful expression on her face."

stop sound fadeout (2.0)
play music "mx/anna4.ogg" fadein 1.0 #Wait, is this even a fitting track for the scene? idk...

show anna cry with dissolve

An "I don’t understand…"
c "What’s wrong, Anna?"

An face "Why would you do all of this? Why do you want to throw a better life away for me of all people? "

menu:
    "I care about you a lot.":
        $ renpy.pause (0.5)
        c "Because I’ve liked you since the first day we met."
        c "I know I can't cure you, but if you are going to die, then I want to be by your side until the very end."
        An sad "But you could have helped save the version of me from that newly created timeline."

    "I don't want anybody to tell me what to do.":
        $ renpy.pause (0.5)
        c "I don’t want anybody forcing me to do something that I don’t want. After all, why should I go when I can stay here?"
        An cry "I understand. Even I have hated being controlled or manipulated by others my whole life."
        An face "Being in the grip of that bastard Damion was absolute hell."

    "No reason in particular.":
        $ renpy.pause (0.5)
        An sad "..."
        An scared "And here I hoped that you would still have a bit of sense in you."
        c "But I do. You’ll just need to wait and see."
        An sad "I hope you're right, [player_name]."

An normal "I guess what’s done is done. What should we do now?"
c "Now, I guess I have to introduce you to what’s left of my world. Normally, this is the part where I would show you around the city, but I assume that you must be tired after so long path."
An "It’s no problem. I could have gone for much longer if necessary. We dragons have…"
An cry "...had a lot of energy compared to what I’ve seen in humans."
An normal "Still, I think that a bit of rest would be beneficial."
c "I could always show you my home, or what’s left of it. Much of it has now degraded, especially since I originally went through the portal."
c "There’s only so much I can do with such a limited amount of resources left, after all."
An smirk "..."
An "Fortunately, there is something that could help us a lot, [player_name]."
c "I wonder what that would be."
An "It is something of great value, especially in this dilapidated world."
c "And what specifically? There aren’t any generators to keep the city from falling apart."
c "Besides, the portal generator can only do so much before we run into some problems."
An "Quite the opposite, you silly thing. We have three generators here. I brought them along with your PDA."
An face "I figured that since your energy would be depleted, I brought some generators so that we can use one to power the portal enough for you to come back."
An "I brought the other two just in case you needed them after you awoke from your coma."
An sad "That was before I heard about that fucking comet, though."

menu:
    "Where did you even get those generators?":
        $ renpy.pause (0.5)
        An normal "The first two are from my and your apartment."
        An "The third one was given to me by the council."
        An "As for the PDA, the council decided to lend it to me so I could find you as quickly as possible."
        c "Wouldn’t the generator you took from my apartment count as stealing?"
        An disgust "Stealing? Is handing a generator over to its owner stealing?"

    "You're a hero, Anna!":
        $ renpy.pause (0.5)
        c "Anna, you just gave us actual hope for survival. You’re a hero!"
        An smirk "Shut up."
        An love "You are the first man who has treated me kindly without any ulterior motives."
        An sadlove "Well, if I am not counting Maverick."

    "How did you get those generators here?":
        $ renpy.pause (0.5)
        c "How did you even bring the generators here? Surely there must have been a guard or two who might have spotted you carrying them."
        c "Besides, aren’t the generators too big to easily sneak around with?"
        An normal "There were a lot of guards around the portal, but it seemed that they tended to be more in the underground building than around the portal itself."
        An smirk "The only person I ran into in front of the portal was my lawyer Shaula, who was guarding it and who wouldn't have even thought to suspect me of anything horrible."
        An normal "As for the generators, the ones I brought were the newer models designed to be extremely portable in larger bags."

c "What about that part you mentioned to fix the portal?"
An normal "Well, the council gave it to me after the humans described a certain problem that caused it to work in a rather strange way."
An "All I did was install that part into the controls of the portal here and tried to activate it."
c "And the generators? Where are they now?"
An smirk "They are in one of the buildings nearby. Wait here, I am running for them."
c "Wait. What about your leg? Are you sure you can run?"
An normal "Luckily, that bastard didn't hit me square in the leg; his bullet just grazed the surface."
c "Glad to hear it."

hide anna with dissolve

m "Anna ran into the distance towards one of the buildings along the outskirts of the city."
m "A while later, she returned with two large bags in her claws."

$ renpy.pause (1.0)

show anna normal with dissolve

An "Here are the generators and your PDA."
m "I picked the generators up from the bags and studied them. They seemed to be slightly larger than the one offered in the production facility, but far lighter. "
m "Now it made sense how could Anna carry these through the portal in these bags. A sense of hope now washed over me."
c 'What a miracle...'
c "We might stand a chance at rebuilding this city now."
An smirk "With our brilliant brains, it won't be a problem at all."

scene kolcityevening at Pan((0,0),(0,0),0.0) with fade
$ renpy.pause (1.0)

m "We continued to talk for hours, catching up on what happened while I was in my coma."
m "Eventually, we realised just how long we talked for."

show anna normal with dissolve


c "Well, looks like the time caught us off guard. Let’s go home before it gets too late."
An "Agreed."

scene black with fade
$ renpy.pause (1.0)
stop music fadeout (2.0)
scene kolmchouseevening at Pan ((300, 80), (0,80), 5.0) with dissolveslow

# Time to copy Remy 2!

play music "mx/soul.ogg" fadein 1.0

m "We entered my home. Upon looking around, I noticed a new crack that had formed since yesterday."
c "(I should really try and do some repairs to this place when I get the time.)"
m "I asked Anna to sit down on an old couch."

show anna normal with dissolve

c "Welcome to my home! Sorry that there aren’t any lights or things not falling apart."
An "Don’t worry about it. This is simply going to be part of our survival."
c "Would you like something to eat? I imagine that you must be starving by now."
An "Even though I had a hearty breakfast, I could still eat something. What do you have available?"
c "Not much, I’m afraid. I have some canned food, as well as some pieces of dried meat. It seems that the humans only left me with food that has a long shelf life."
An smirk "That won't be such a problem. I don't expect anything fancy, like steaks, from this household."

menu:
    "Steaks? Let me check.":
        $ renpy.pause (0.5)
        An normal "Okay."

        hide anna with dissolve

        m "I looked around the house and saw two sealed packets of dried steak chunks conveniently stored underneath the counter in an old cooler. "
        m "I started to wonder if these were still edible, but then I saw that the expiration date is still a few months away."
        c "(I should see if I could find a better way to preserve food for longer.)"
        c "(Just more work for later, I guess.)"
        c "Looks like there are two sealed packets of dried steak chunks left for us. Is that alright with you?"
        An "Of course, thank you."
        c "Well, no need to thank me if I haven’t even started cooking yet."
        m "I could hear Anna chuckle a bit after I said that."

    "One steak-filled dinner coming up!":
        $ renpy.pause (0.5)
        An smirk "I see you can be romantic even under these circumstances. I’m curious how they’ll taste compared to the mouflon I served you back in my era."
        c "I am even curiouser about your assessment."
        An face "Not again."


    "It’s a pity there are no mouflons grazing nearby.":
        $ renpy.pause (0.5)
        An "I see you can't forget that date of ours under that night sky."
        c "How could I forget our dinner? With cooking as good as yours, it’s really hard to forget."
        An "Shut up."
        c "I mean it, really."
        An normal "Now, are we going to just sit here and talk or are we going to eat something?"
        c "Sorry. Please wait a moment while I cook."

hide anna with dissolve

play sound "fx/veggies.ogg"

m "I prepared the meat by cutting it into more manageable pieces, as well as adding some spices. I then started to cook by emptying a can of mixed vegetables into a pot and letting it boil while the chunks were searing."

stop sound fadeout (1.0)
play sound "fx/fry.ogg"

m "An intense smell filled the room that reminded me a lot of the steakhouses we used to have before the solar flare."
m "Soon, the food was ready to be served."

stop sound fadeout (1.0)
show anna normal with dissolve

c "Here you go, Anna. I hope that this is enough for you."
An "Both portions look big enough for us to have a meal."
c "Regardless, I do hope that you like it. My cooking isn’t really the best."
An smirk "No one can match my cooking [player_name]."
c "Right."
m "I started to eat the food I had prepared, and while it didn’t taste nearly as well as Anna’s cooking, it definitely tasted better than I thought it would."
c "So, how do you like your first taste of human food?"
An normal "It’s surprisingly good. It tastes shockingly similar to the meals we had back home."
c "Sadly, this is as good as it gets around here."
c "However, maybe we could change that. With the generators, we could restart food production if we somehow get the facilities up and running again."
An face "Don’t you think that we should maybe save those ideas for tomorrow? I need some time to wrap my head around everything that has happened today."
An sad "I still haven’t accepted the fact that everything I knew even though I hated most of it, is gone."

menu:
    "You're right. We should leave this for tomorrow.":

        $ renpy.pause (2.0)
        show kolmchousenight behind anna at Pan((0,80),(0,80),5.0)
        show anna sad dk
        with dissolve
        $ renpy.pause (2.0)

        An normal dk "It is getting really late now, and I would still love to get a good night’s rest."
        An sad dk "I know this might sound weird, but do you mind if I sleep with you tonight? I don’t really feel comfortable in your world yet. And with my diagnosis, it’s by no means easier."

        menu:
            "[[Accept]":
                c "Any time, Anna. I understand that you might feel a bit unsafe here. Letting you sleep with me is the least I could do."
                An "Thank you, [player_name]. This means a lot to me."
                An smirk "Don't even think about any stupid ideas, though."
                c "Never fear."

                hide anna with dissolve

                if remystatus == "neutral":
                    m "We went to my bedroom, where I changed into my nightwear and climbed into my bed. Anna followed soon."

                else:
                    m "We went to my bedroom, where I changed into my nightwear and climbed into my bed. Anna followed soon. Her scales felt very soft as she snuggled next to me." #SNUGGLES!

                show anna normal with dissolve

                c "Good night, Anna."
                An "Good night, [player_name]."

                scene black with fade
                stop music fadeout (2.0)
                $ renpy.pause (2.0)

                $ kol_tld_remysleep1 = True

            "[[Decline]": # :(
                An sad "I see. Well, I will sleep on the couch I suppose."
                An normal "Good night, [player_name]."
                c "Good night, Anna."

                hide anna with dissolve

                m "I walked to my room where I changed into my nightwear and climbed in my bed."
                c "(Ah, the wonders of sleeping in your own bed for once.)"
                m "I closed my eyes, waiting to be transported into a world of dreams."

                scene black with fade
                stop music fadeout (2.0)
                $ renpy.pause (2.0)

    "At least we're still here together.":


        An normal "I suppose it’s all that we have left for now."
        An sad "To be honest, I don’t know what I would have done if you weren’t here with me in this strangely familiar world, and for that I’m really grateful, despite I still disagree with your decision to stay here."
        c "Well, regardless of what I decided, any struggles we will face are struggles we will face together, no matter what."
        c "Remember, I’ll always be there for you, even if you feel otherwise."
        An "Likewise."
        An normal "Now, should I help you clean the dishes, or are you going to take care of it?"
        c "I'll take care of it, if you don't mind."
        An "All right."

        $ renpy.pause (2.0)
        show kolmchousenight behind anna at Pan((0,80),(0,80),5.0) with dissolve
        $ renpy.pause (1.0)
        hide anna with dissolve
        $ renpy.pause (2.0)

        m "I took away the dishes and cleaned them while I got lost in thought. Upon finishing them, I saw that Anna had fallen asleep on the couch."

        menu:
            "[[Pray for her health.]":
                m "I decided to quietly pray for her right before going to sleep. I wished for the cancer to disappear from her body."

                scene black with fade
                stop music fadeout (2.0)
                $ renpy.pause (2.0)

                $ kol_tld_remysleep1 = True

            "[[Go to your room.]":
                m "Not wanting to disturb Anna, I quietly went to my room and changed into my nightwear. As I started to settle down, a feeling of comfort washed over me as I remembered how good it felt to sleep in my own bed."

                scene black with fade
                stop music fadeout (2.0)
                $ renpy.pause (2.0)

    "Maybe some dessert would help?":

        An "I’m not in the mood for something sweet right now, sorry."
        An normal "It does make me a bit curious, though: What kind of desserts do humans have? I didn’t have too much time to study your PDA yet, so I might as well ask you now."
        c "We share a lot of deserts. Of course, there are the obvious ones like cake or pie, but then there are some more obscure ones like éclairs or strudels."
        An "I think I know what an éclair is, but what’s a strudel?"
        c "In short, a strudel is a type of pastry with a sweet filling. Fruits like apples are most commonly used."
        An "I see."

        $ renpy.pause (2.0)
        show kolmchousenight behind anna at Pan((0,80),(0,80),5.0)
        show anna sad
        with dissolve
        $ renpy.pause (2.0)

        An face "..."
        An sad "It's gotten really late now. This might sound a bit awkward, but would you mind if I sleep with you tonight? I don’t really feel safe in this world yet. And with my diagnosis, it’s by no means easier."

        menu:
            "[[Accept]":
                c "Any time, Anna. I understand that you might feel a bit unsafe here. Letting you sleep with me is the least I could do."
                An "Thank you, [player_name]. This means a lot to me."
                An smirk "Don't even think about any stupid ideas, though."
                c "Never fear."

                hide anna with dissolve

                if remystatus == "neutral":
                    m "We went to my bedroom, where I changed into my nightwear and climbed into my bed. Anna followed soon."

                else:
                    m "We went to my bedroom, where I changed into my nightwear and climbed into my bed. Anna followed soon. Her scales felt very soft as she snuggled next to me." #SNUGGLES!

                c "Good night, Anna."
                An normal "Good night, [player_name]."

                scene black with fade
                stop music fadeout (2.0)
                $ renpy.pause (2.0)

                $ kol_tld_remysleep1 = True

            "[[Decline]":
                An "I see. Well, I will sleep on the couch I suppose."
                An normal "Good night, [player_name]."
                c "Good night, Anna."

                hide anna with dissolve

                m "I walked to my room where I changed into my nightwear and climbed in my bed."
                c "(Ah, the wonders of sleeping in your own bed for once.)"
                m "I closed my eyes, waiting to be transported into a world of dreams."

                scene black with fade
                stop music fadeout (2.0)
                $ renpy.pause (2.0)


jump tld_day2
