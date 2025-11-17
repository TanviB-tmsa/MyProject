# Starting point
name = input("Enter your name: ")
print("Greetings " + name + ". So you and a couple of friends went trick or treating and your friend said 'Let's go into the hanuted forest!' ")

#Questions
forest = "Are you sure you want to go in the forest? (yes or no): "
sound = "You hear a loud noise from inside the forest. Do you go investigate or go back home? (investigate or home): "
escape = "You realize it's coming from behind you. Do you turn around or run? (turn or run): "
division= "You keep walking and you see a creature tied up in chains. It's frothing from the mouth. On the other hand, you see a lake that's glowing. Are you going to help the monster or walk towards the glowing lake? (help or lake): "
words = "You want to see if they monster is still there. Do you yell or explore? (yell or explore): "
wild = "While exploring, you come across a bear. It's growling ferocioulsy at you. Do you want to lie down or run away? (lie down or run): "
wish = "The genie will grant you one of three wishes. Do you want unlimited candy, unlimited money, or unlimited time? (time, money, or candy): "
and_two = "Do you choose to go to the lake or straight home? (lake or home):"
crest = "Do you choose to go to the creature or straight home? (creature or home): "
greed = "You see a homeless man on the side of the street. Do you help him or ignore him? (help or ignore): "
gold = "Do you reach for it or use a net? (net or reach): "
#Placeholder Sentences
lie_down = "You quickly get on the ground and play dead. The bear comes up very close to you. It sniffs you, but then walks away. "
creature = "You walk towards the creature and cautiously help the creature. It turns into a genie. "
lake = "You peer into deep waters of the lake. Suddenly, you see something shiny. "
monies = "It starts to rain money, You become so rich, richest on earth, richest in the entire universe. "
nose = "While waking home, you hear a loud noise. "
away = "You run for what feels like forever. "
scream = "You yell and yell. Suddenly, you hear something step on a branch. "
emerald = "You fished it of the lake with the net and out comes the emerald. It's so shiny you can see your reflection in it. You notice that the creature still needs help. "
#Endings
runaway = "You run and successfully make it home. You then devour all your halloween candy while watching a movie. Chill ending."
chase = "You try to run and fast and you can but the bear chases up to you. It rips your flesh and you died. Bear ending."
death = "You turn around and a monster jumps at you. You died. Monster ending."
candies = "It starts to rain candy, You catch handfuls and play with it! You will remember this for the rest of your life! Candy ending."
nets = "You take the emerald you found home and you become very popular and loved by anyone. Emerald ending. "
timing = "You have unlimited time. You enjoy the rest of your life. Time ending. "
generous = "You give the old man some money and he thanks you. Kind ending."
mean = "You ignore him and you realized that money has changed you. Mean ending."
grab = "You try to grab the shiny jewel but something grabs your arm. Pulling you deeper and deeper in the lake. You try to swim up but you fail. Drown ending."
end = "You go home and eat all your candy! Happy ending."
#Code
def total():
    forested=input(forest)
    if forested == "yes":
        def hear():
            sing=input(sound)
            if sing == "investigate":
                def noisy():
                    noise=input(escape)
                    if noise == "run":
                        def xxx():
                            yex=input(away+words)
                            if yex == "explore":
                                def bears():
                                    beary=input(wild)
                                    if beary=="lie down":
                                        print(lie_down)
                                        def divide():
                                            divident=input(division)
                                            if divident=="lake":
                                                def lakes():
                                                    lakesy=input(lake+gold)
                                                    if lakesy=="net":
                                                        def jade():
                                                            jaded=input(emerald+crest)
                                                            if jaded=="creature":
                                                                def genies():
                                                                    genetics=input(creature+wish)
                                                                    if genetics=="time":
                                                                        print(timing)
                                                                    elif genetics=="candy":
                                                                        print(candies)
                                                                    elif genetics=="money":
                                                                        def nicey():
                                                                            giver=input(monies+greed)
                                                                            if giver=="help":
                                                                                print(generous)
                                                                            elif giver=="ignore":
                                                                                print(mean)
                                                                            else:
                                                                                while giver != "help" and "ignore":
                                                                                    nicey()
                                                                                    if giver == "help" and "ignore":
                                                                                        break
                                                                        nicey()
                                                                    else:
                                                                        while genetics != "time" and "candy" and "money":
                                                                            genies()
                                                                            if genetics == "time" and "candy" and "money":
                                                                                break
                                                                genies()
                                                            elif jaded=="home":
                                                                print(nets)
                                                            else:
                                                                while jaded != "creature" and "home":
                                                                    jade()
                                                                    if jaded == "creature" and "home":
                                                                        break
                                                        jade()
                                                    elif lakesy=="reach":
                                                        print(grab)
                                                    else:
                                                        while lakesy != "net" and "reach":
                                                            lakes()
                                                            if lakesy == "lake" and "helps":
                                                                break
                                                lakes()
                                            elif divident=="help":
                                                def genies():
                                                    genetics=input(creature+wish)
                                                    if genetics=="time":
                                                        print(timing)
                                                    elif genetics=="candy":
                                                        print(candies)
                                                    elif genetics=="money":
                                                        def nicey():
                                                            giver=input(monies+greed)
                                                            if giver=="help":
                                                                print(generous)
                                                            elif giver=="ignore":
                                                                print(mean)
                                                            else:
                                                                while giver != "help" and "ignore":
                                                                    nicey()
                                                                    if giver == "help" and "ignore":
                                                                        break
                                                        nicey()
                                                    else:
                                                        while genetics != "time" and "candy" and "money":
                                                            genies()
                                                            if genetics =="time" and "candy" and "money":
                                                                break
                                                genies()
                                            else:
                                                while divident != "lake" and "help":
                                                    divide()
                                                    if divident == "lake" and "help":
                                                        break
                                        divide()
                                    elif beary=="run":
                                        print(chase)
                                    else:
                                        while beary != "lie down" and "run":
                                            bears()
                                            if beary == "lie down" and "run":
                                                break
                                bears()
                            elif yex == "yell":
                                while yex != "explore" and "yell":
                                    xxx()
                                    if yex == "explore" and "run":
                                        break
                        xxx()
                    elif noise == "turn":
                        print(death)
                    else:
                        while noise != "turn" and "run":
                            noisy()
                            if noise == "turn" and "run":
                                break
                noisy()
            elif sing == "home":
                print(end)
            else:
                while sing != "investigate" and "home":
                    hear()
                    if sing == "investigate" and "home":
                        break
        hear()
    elif forested == "no":
        def noisy():
            noise=input(nose+escape)
            if noise == "run":
                print(runaway)
            elif noise == "turn":
                print(death)
            else:
                while noise != "turn" and "run":
                    noisy()
                    if noise == "turn" and "run":
                        break
        noisy()
    else:
        while forested != "yes" and "no":
            total()
            if forested == "yes" or "no":
               break
total()
print(" ")
#print("Mrs. Cobanli, Thank you for playing my game. This effort is due to Riddhi sitting next to me, by the way. :)")