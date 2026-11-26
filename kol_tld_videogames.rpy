label remy_videogames:

#Don't mind me; just gonna spend several hours winging it while writing this code as I have no idea how to do this...
#-Kolsavdür

$ renpy.pause (2.0)

menu:
    "Use a kick.":
        #Player's turn to attack
        $ kol_tld_success1 = renpy.random.randint(1, 10)
        $ renpy.pause (0.5)

        if kol_tld_success1 > 8:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mckickcrit
            m "I managed to land a successful kick on Anna."
            m "A critical hit!"
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True
                $ persistent.kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass

        elif kol_tld_success1 >= 4 and kol_tld_success1 <= 8:
                $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mckick
                m "I managed to land a successful kick on Anna while she was trying to start a combo."
                $ renpy.pause (1.0)

                if kol_tld_remyhealth <= 0:
                    $ kol_tld_secretending = True
                    $ persistent.kol_tld_secretending = True

                    stop music fadeout (2.0)
                    $ renpy.pause (3.0)
                    play music "mx/stride_kol.ogg" fadein 0.5

                    An face flip "I can’t believe this…"
                    An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                    c "I guess that it was just the muscle memory from my youth being revived."
                    c "Or maybe I’m secretly just {i}that{/i} good."
                    An smirk flip "Like in that café?"

                    jump videogames_end

                else:
                    pass

        else:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mckickfail
            m "I tried to land a kick on Anna."
            m "Sadly, she was able to block it."
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True
                $ persistent.kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass


        #Remy's turn to attack
        #Needs balancing
        $ kol_tld_remyattack = renpy.random.randint(1, 10)
        $ kol_tld_remysuccessspecial = renpy.random.randint(1, 10)
        $ kol_tld_mcdefense = renpy.random.randint(1, 10)

        if kol_tld_remyattack > 8:

            if kol_tld_mcdefense > 6:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remykickfail
                m "Anna tried to retaliate with a kick, but I managed to block it."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remykick
                m "Anna retaliated with a kick, landing a hefty blow on me."
                $ renpy.pause (1.0)

        elif kol_tld_remyattack >= 4 and kol_tld_remyattack <= 8:

            if kol_tld_mcdefense > 4:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remypunchfail
                m "Anna leapt in to punch me, but I managed to block it just before she hit me."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remypunch
                m "Anna took revenge on my attack with a punch, which connected flawlessly."
                $ renpy.pause (1.0)

        else:

            if kol_tld_remysuccessspecial > 7:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remyspecial
                m "Anna decided that enough was enough and charged a special move."
                m "It managed to hit, dealing significant damage to me."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remyspecialfail
                m "Anna decided that enough was enough and charged a special move."
                m "However, I managed to block it just in time and avoided most of the impact."
                $ renpy.pause (1.0)



    "Use a punch.":
        #Player's turn to attack
        $ kol_tld_success2 = renpy.random.randint(1, 10)
        $ renpy.pause (0.5)

        if kol_tld_success2 > 7:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mcpunchcrit
            m "I managed to land a successful punch on Anna."
            m "A critical hit!"
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True
                $ persistent.kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass

        elif kol_tld_success2 >= 3 and kol_tld_success2 <= 7:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mcpunch
            m "I managed to land a successful punch on Anna while she gave me an opening."
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True
                $ persistent.kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass

        else:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mcpunchfail
            m "I tried to land a punch on Anna."
            m "Sadly, she was able to block it."
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass


        #Remy's turn to attack
        #Needs balancing
        $ kol_tld_remyattack = renpy.random.randint(1, 10)
        $ kol_tld_remysuccessspecial = renpy.random.randint(1, 10)
        $ kol_tld_mcdefense = renpy.random.randint(1, 10)

        if kol_tld_remyattack > 8:

            if kol_tld_mcdefense > 6:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remykickfail
                m "Anna tried to retaliate with a kick, but I managed to block it."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remykick
                m "Anna retaliated with a kick, landing a hefty blow on me."
                $ renpy.pause (1.0)

        elif kol_tld_remyattack >= 4 and kol_tld_remyattack <= 8:

            if kol_tld_mcdefense > 4:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remypunchfail
                m "Anna leapt in to punch me, but I managed to block it just before she hit me."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remypunch
                m "Anna took revenge on my attack with a punch, which connected flawlessly."
                $ renpy.pause (1.0)

        else:

            if kol_tld_remysuccessspecial > 7:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remyspecial
                m "Anna decided that enough was enough and charged a special move."
                m "It managed to hit, dealing significant damage to me."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remyspecialfail
                m "Anna decided that enough was enough and charged a special move."
                m "However, I managed to block it just in time and avoided most of the impact."
                $ renpy.pause (1.0)



    "Peform a special move.":
        $ kol_tld_success3 = renpy.random.randint(1, 10)
        $ renpy.pause (0.5)

        if kol_tld_success3 > 9:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mcspecialcrit
            m "I tried to perform one of my special moves on Anna."
            m "A critical hit!"
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True
                $ persistent.kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass

        elif kol_tld_success3 >= 7 and kol_tld_success3 <= 9:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mcspecial
            m "I tried to perform one of my special moves on Anna."
            m "Luckily, it landed."
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass

        else:
            $ kol_tld_remyhealth = kol_tld_remyhealth - kol_tld_mcspecialfail
            m "I tried to perform one of my special moves on Anna."
            m "Sadly, Anna reacted just in time and blocked it."
            $ renpy.pause (1.0)

            if kol_tld_remyhealth <= 0:
                $ kol_tld_secretending = True
                $ persistent.kol_tld_secretending = True

                stop music fadeout (2.0)
                $ renpy.pause (3.0)
                play music "mx/stride_kol.ogg" fadein 0.5

                An face flip "I can’t believe this…"
                An "You’re marvelous! How were you even able to play that well if it’s been years since you last {i}touched{/i} a video game?"
                c "I guess that it was just the muscle memory from my youth being revived."
                c "Or maybe I’m secretly just {i}that{/i} good."
                An smirk flip "Like in that café?"

                jump videogames_end

            else:
                pass


        #Remy's turn to attack
        $ kol_tld_remyattack = renpy.random.randint(1, 10)
        $ kol_tld_remysuccessspecial = renpy.random.randint(1, 10)

        if kol_tld_remyattack > 8:
            $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remykick
            m "Anna retaliated with a kick, landing a hefty blow on me."
            $ renpy.pause (1.0)

        elif kol_tld_remyattack >= 4 and kol_tld_remyattack <= 8:
            $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remypunch
            m "Anna took revenge on my attack with a punch, which connected flawlessly."
            $ renpy.pause (1.0)

        else:

            if kol_tld_remysuccessspecial > 6:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remyspecial
                m "Anna decided that enough was enough and charged a special move."
                m "It managed to hit, dealing significant damage to me."
                $ renpy.pause (1.0)

            else:
                $ kol_tld_mchealth = kol_tld_mchealth - kol_tld_remyspecialfail
                m "Anna decided that enough was enough and charged a special move."
                m "However, I managed to block it just in time and avoided most of the damage."
                $ renpy.pause (1.0)

#Heh. Who even cared about code readability?


if kol_tld_mchealth <= 0:

    stop music fadeout (2.0)
    $ renpy.pause (3.0)
    play music "mx/stride_kol.ogg" fadein 0.5

    An smirk flip "It seems that winning isn't your strong point!"
    An normal flip "I’ll admit, I thought that I was going to lose there for a second."
    c "Come on, don’t lie to me. I know that you thought you were going to win this match right from the start."
    An smirk flip "Of course I {i}did{/i} believe that I was going to win."
    An normal flip "At least it’ll break you of the habit of playing childish games in conditions like these."
    c "All right, I admit I made a mistake."
    An smirk flip "I don't think it was such a big mistake this time. Nothing lifts the mood quite like a victory."

    jump videogames_end

else:
    m "Your total health remaining: [kol_tld_mchealth]%%. Anna's total health remaining: [kol_tld_remyhealth]%%."
    jump remy_videogames
