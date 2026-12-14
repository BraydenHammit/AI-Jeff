def base_vars():
    #Adjectives:
    adjectives = ['green','ugly','handsome','pretty','juicy','sentient','purple','fat','skinny','orange','red','demonic','high','low','slippery','rough','vibrant','large','massive','Scottish','disgusting','vile','godlike','good','bad','evil','pricey',
                  'smart','dumb','eligant','stupid','idiotic','intelligent','official','artificial','natural','German','dead','alive','goth','emo','egotistical','unrealistic','tasty','feminine','masculine','girly','manly','special','lonely','killer',
                  'intruiging','zesty','illegal','ethical','unethical','legal','religous','non-religous','colorful','Atheist','British','French','English','American','Dutch','Czech','cheesy','wet','nasty','sticky','clean','rich','fancy','shiny','unintelligent',
                  'confused','slow','fast','sorry','gold','blue','yellow','pink','grey','brown','rainbow','clear','supportive','helpful','honest','dishonest','trustworthy','untrustworthy','loyal','universal','spiteful','helpless','bald','sour','bitter',
                  'humane','inhumane','toxic','poisonous','strange','dark','light','black','white','monotone','bouncy','empty','mixed','complete','crispy','tender','vegetative','underage','immature','mature','spicy','vigorous','magnetic','ferrous','non-ferrous',
                  'mettalic','acidic','colorlous','odorlous','popular','chunky','lame','disabled','enabled','obtuse','obese','overweight','underweight','acute','right','wrong','demented','clothed','naked','scared','afraid','daunting','burnt','cooked',
                 'cursed','common','rare','uncommon','epic','legendary','mythical','exotic','heroic','real','fake','faulty','functioning','threatening','sleepy','tired','caffeinated','precious','brutal','deadly','rabid','narcissistic','unborn','airborne',
                 'dangerous','perfect','imperfect','young','old','broken','organic']
    amount = ['zero','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty one','forty one','sixty seven','sixty nine','seventy three','one hundred',
              'seven hundred seventy seven','two thousand eleven',
              'at least five','some','a couple of','a few','all of the','most of the','an unknown amount of']
    amountO = amount.copy()
    amountO.remove('at least five')
    amountO.remove('some')
    amountO.remove('a couple of')
    amountO.remove('a few')
    amountO.remove('all of the')
    amountO.remove('most of the')
    amountO.remove('an unknown amount of')
    amountO.append('unknown amount of')
    

    #Nouns:
    nouns = ['cheese','basketball','football','McDonalds','cat','computer','AI','robot','dog','fox','snake','emu','table','emo','eclipse','famine','disease','thing','idea','BitCoin','doohickey','gadget','potato','dollar bill','Barbie doll','bread',
             'penny','t-shirt','dinosaur','turtle','killer','human','fish','feline','Atheist','rat','pumpkin','quarter','nickel','egg','tariff','chicken','bee','salad','desk','mouse','chair','moose','cactus','plant','tree','banana','chair','bum',
             'man','woman','boy','girl','child','fungus','infection','virus','bacteria','amoeba','mushroom','ghost','skeleton','mummy','zombie','candy','pickle','apple','minion','dish','penguin','canine','pencil','cabinet','alien','cow','pig','gallon of milk',
             'stick of butter','cup of yogurt','cream','coconut','chocolate','chip','crisp','fry','okra','vegetable','watermelon','blueberry','blackberry','raspberry','orange','flamingo','job','clanker','crucifix','tesseract','prophet','prophecy',
             'Korok','mother','father','son','daughter','niece','nephew','brother','sister','aunt','uncle','grandmother','grandfather','burger','hamburger','hat','gentleman','Roomba','refrigerator','biography','autobiography','book','wall','ceiling','floor',
             'fetus','carcass','corpse','conspiracy']
    the_nouns = ['the cat','the government','the cheeseburger','the law','the future','the present','the past','the president','the moon landing','the King','the Lord','the devil','the Earth','the One Ring','the Chosen One','the wall','the prophecy','the Dictionary',
                 'the Queen','the judge','the jury','the Bible','the New Testament','the Old Testament','the Constitution','the Bill of Rights','the Declaration of Independence','the CIA','the FBI','the FDA','the Secret Service','everything','the moon','the ceiling',
                'the floor','the population','the Executive Branch','the Legislative Branch','the Judicial Branch','the Cabinet','the Senate','the Supreme Court','the Dark Lord','the Demon King','the Doom Slayer','the Crucible','the Tesseract','the Pope',
                'the air','the atmosphere','everyone','the heir','the universe','the multiverse','the asteroid belt','the Roaring Knight','the Hollow Knight','the Eternal Bob','the laws of physics','the fourth wall','the Empire State Building','the Grim Reaper',
                'the First Amendment','the Second Amendment','the Fifth Amendment','the Fourth Amendment','the Eighth Amendment'] #the people
    plur_nouns = ['cats','rats','snakes','cheeses','foxes','fish','tables','people','citizens','ideas','laws','taxes','potatoes','robots','things','gadgets','Atheists','humans','families','pumpkins','tariffs','eggs','dogs','computers','chickens','dinosaurs',
                  'bees','mice','geese','desks','chairs','bananas','plants','trees','cacti','mooses','bums','men','women','boys','girls','children','fungi','infections','viruses','bacteria','amoebae','mushrooms','ghosts','skeletons','mummies','zombies',
                  'candies','pickles','apples','human rights','minions','dishes','penguins','canines','pencils','cabinets','aliens','cows','pigs','coconuts','chocolates','chips','crisps','fries','vegetables','watermelons','blueberries','blackberries',
                  'raspberries','oranges','flamingos','jobs','clankers','crucifixes','tesseracts','prophets','prophecies','Koroks','mothers','fathers','sons','daughters','nieces','nephews','brothers','sisters','aunts','uncles','grandmothers','grandfathers',
                  'burgers','cheesburgers','hamburgers','hats','gentlemen','Roombas','refrigerators','biographies','autobiographies','books','walls','fetuses','carcasses','corpses','conspiracies']

    #Verbs
    past_verb = ['hated','loved','ate','murdered','owned','sold','tortured','built','ignored','killed','hung','hunted','sought','renamed','banned','raided','burned','melted','fixed','finished','crucified','cursed','enslaved','mind controlled','prophesied',
                 'broke','roused','awoken','fulfilled','dreaded','distinguished']
    pva = past_verb.copy()
    pva.remove('ate')
    pva.append('eaten')
    for value in pva:
        adjectives.append(value)
    verb = ['hate','love','see','eat','murder','own','ignore','sell','torture','kill','hang','hunt','seek out','rename','ban','raid','burn','melt','fix','finish','curse','crucify','enslave','mind control','threaten','break','awake','rouse','prophesize']
    verbS = ['hates','loves','eats','murders','owns','ignores','admires','cooks','sells','tortures','kills','hangs','hunts','seeks','renames','bans','raids','burns','melts','fixes','finishes','curses','crucifies','enslaves','mind controls','threatens','breaks',
             'awakens','rouses','prophesizes']
    verbing = ['killing','murdering','hanging','removing','executing','hunting','torturing','eating','ignoring','threatening','breaking','seeing','waking','rousing','prophesizing']
    gverb = ['explode','die','dissapear','disintegrate','leave','apologize','cry','weep','rejoice','awaken','sleep','sneeze','cough','yawn','smile','frown','grimace','faint','break','perish','vanish','collapse','depart','celebrate','blunder']

    #Proper Nouns:
    people = ['Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','Jeff','the one and only Jeff','Jeff the Killer',     'Obama','Heisenberg','Rick','Morty','Harry Potter','Elon Musk',
                'some random guy','McDonalds','Sheldon1436','Satan','God','GreenTurtleFrog','Cpj2020','Verity','Jib','Notch','Mojang','Voldemort','He-Who-Must-Not-Be-Named','You-Know-Who','Kermit the Frog','Tony Stark','Microsoft','Tom Holland','Spiderman',
                'Technoblade','Dream','CamMan18','Preston','KTaylor Gaming','Odin','Zeus','Poseidon','Thor','Magnus Chase','Percy Jackson','Desk Chair','Steve Jobs','Steve','Alex','Gandalf','Frodo','Dumbledore','Ron','Hagrid','Hermione','Iron Man','Zendaya',
                'the Hulk','Bruce Banner','some dude','Dr. Seuss','Dr. Strange','Darth Vader','Luke Skywalker','Obi-Wan Kenobi','Gru','that guy','Sauron','Jesus Christ','Doomguy','Master Chief','Moonlight','Starlight','Bob','El Goblino','Beetlejuice','Mario',
                'Luigi','Yoshi','Sonic','DougDoug','Douglas Scott Wreden','CaseOh','IShowSpeed','Dr. Doofenshmirtz','Sans','Papyrus','Flowery','Agent P.','Perry the Platypus','Candice','Phineas','Ferb','Abraham Lincoln','Creak','KreekCraft','Figure','Seek',
                'George Washington','Rob','Sbeve','Terry','Larry','Guide','Mortis','Dave','Gordon Ramsey','Santa Claus','Mrs. Claus','John Halloween','John Pork','Honcho','Ganon','Ganondorf','Zelda','Link','Sir Abraham Creakstopher II','David Baszucki',
                'Mark Zuckerberg','Grimace','Ronald McDonald','Taylor Swift','Michael Phelps','Usain Bolt','Tom Brady','Serena Williams','LeBron James','Cristiano Ronaldo','Lionel Messi', 'John Doe','Jane Doe','Bill Gates','James Bond','John Smith']
    locations = ['China','the United States of America','Texas','Germany','France','the Nether','Hell','Heaven','Helheim','Limbo','the United Kingdom','Scotland','Australia','the shadow realm','Area 51','the End','the Hotel','the Matrix','the Stairwell',
                'the Overworld','the Sift','Mother Russia','Georgia','South Park','Czechia','the Backrooms','Jupiter','Mercury','the Milky Way','Venus','Earth','Mars','Saturn','Uranus','Neptune','Pluto','the Backdoor']
    locationsss = ['the Netherlands','the depths','the Mines','the Outdoors','the indoors','the Archives','the Rooms','the Roblox Headquarters','the Catacombs','the Great Plains','the Bahamas','Lazarus Labs','the Whispering Woods','the sewers','the trenches',
                   'the streets']
    propnoun_own = []
    for v1, v2, v3, v4 in zip(people, locations, locationsss, the_nouns):
        for v in [v1,v2,v3,v4]:
            if v[-1] == 's':
                propnoun_own.append(v+"'")
            else:
                propnoun_own.append(v+"'s")

    #Other:
    anss = ['yes','no','maybe','probably','probably not','possibly','possibly not']
    conjunction = ['for','and','yet','so','because','or']
    punct = ['.','.','.','.','.','.','.','.','.','.','.',    '...','!']
    own = ['his','her','my','your','their','its','our']
    pre = ['perhaps','perhaps','perhaps','perhaps',    'maybe']

    #Attributive Nouns:
    adjANDattnouns = adjectives.copy()
    for val in nouns:
        adjANDattnouns.append(val)



    #Structure:
    are_am_is = ['verbing','verbing','verbing',   'AMadjective','AMadjective','AMadjective',   'a','amount','the noun','locations','locationsS','from','going to','peopleX','pronounX','PNownerships','PNownershipE','ownerships','ownershipE',     'qare','qwill','qis','qwas']
    stem = ['ext','ext','ext',   'pronoun','pronounI','pronounA','pronoun is','people','adjective PNAs','plur noun are','the noun is','a _','amount START','location is','locationsS are','answer','ownership','PNownership']
    ext = stem.copy()
    ext.remove('answer')
    while 'ext' in ext:
        ext.remove('ext')
    stem2 = stem.copy()
    stem2.remove('answer')
    end = ['punct','punct','punct','com']

    return {
        'ext': pre,
        'ext2': pre,
        'ownership': own,
        'PNownership': propnoun_own,
        'ownershipE': own,
        'PNownershipE': propnoun_own,
        'ownerships': ['mine','mine','mine','mine',  'yours','yours','yours','yours',        'his','hers','theirs','ours'],
        'PNownerships': propnoun_own,
        'pronoun': ['I'],
        'pronounI': ['he','she','it'],
        'pronounA': ['you','they','we'],
        'pronounX': ['me','me','me','you','you','you','us','us',        'him','her','them','it'],
        "pronoun is": ["I'm","I'm not","you're","you're not","he's","he's not","she's","she's not","they're","they're not","we're","we're not","it's","it's not"],
        "pronounW": ["I'll","I'll not","you'll","you'll not","he'll","he'll not","she'll","she'll not","they'll","they'll not","we'll","we'll not","it'll","it'll not"],
        'people': people,
        'peopleX': people,
        'verb': verb,
        'verbS': verbS,
        'past verb': past_verb,
        'gverb': gverb,
        'verbing': verbing,
        'locations': locations,
        'locationsS': locationsss,
        'locationsS are': locationsss,
        'location is': locations,
        'amount': amount,
        'amount START': amount,
        'amount owned': amountO,
        'going to': ['going to'],
        'go to': ['go to'],
        'am': ['am','am not'],
        'are': ['are','are not',"aren't"],
        'were': ['were','were not',"weren't"],
        'is': ['is','is not',"isn't"],
        'was': ['was','was not',"wasn't"],
        'be': ['be'],
        'from': ['from'],
        'will': ['will','will not',"won't"],
        'a': ['a'],
        'a _': ['a'],
        'answer': anss,
        'noun': nouns,
        'noun is': nouns,
        'nounO': nouns,
        'the noun': the_nouns,
        'the noun is': the_nouns,
        'plur nounO': plur_nouns,
        'plur noun': plur_nouns,
        'plur noun are': plur_nouns,
        'adjective': adjANDattnouns,
        'adjectiveO': adjANDattnouns,
        'adjectiveOS': adjANDattnouns,
        'adjectiveQ': adjANDattnouns,
        'AMadjective': adjectives,
        'adjective PNA': adjANDattnouns,
        'adjective PNAs': adjANDattnouns,
        'punct': punct,
        'com': [','],
        'conjunction': conjunction,
        
        'qare': ['are',"aren't"],
        'qis': ['is',"isn't"],
        'qwill': ['will',"won't"],
        'qwas': ['was',"wasn't"],
        'qpunct': ['?'],
        'who': ['who'],
        'what': ['what'],
        'when': ['when'],
        'where': ['where'],
        'why': ['why']
    }, {
        'start': stem,
        'qpunct': stem,
        'ext': ext,
        'pronoun': ['verb','am','was','past verb','will'],
        'pronounI': ['verbS','is','was','past verb','will'],
        'pronounA': ['verb','are','were','past verb','will'],
        'people': ['verbS','is','was','past verb','will'],
        'peopleX': end,
        'am': are_am_is,
        'is': are_am_is,
        'pronoun is': are_am_is,
        'noun is': ['is','was','verbS','past verb','will'],
        'pronounW': ['verb','gverb'],
        'verb': ['plur noun','adjective','the noun','locations','locationsS','pronounX','ownershipE','PNownershipE'],
        'verbing': ['plur noun','a','adjective','the noun','locations','locationsS','pronounX','ownershipE','PNownershipE'],
        'verbS': ['plur noun','pronounX','the noun','locations','locationsS','ownershipE','PNownershipE'],
        'gverb': end,
        'past verb': ['plur noun','pronounX','the noun','locations','locationsS','a','ownershipE','PNownershipE','adjective'],
        'pronounX': end,
        'are': are_am_is,
        'was': are_am_is,
        'were': are_am_is,
        'noun': end,
        'the noun': end,
        'the noun is': ['is','was','verbS','past verb','will'],
        'location is': ['is','was','verbS','past verb','will'],
        'locationsS are': ['are','were','verb','past verb','will'],
        'plur noun are': ['are','were','past verb','verb','will'],
        'plur noun': end,
        'adjective': ['plur noun'],
        'from': ['locations','locationsS'],
        'go to': ['locations','locationsS'],
        'will': ['verb','gverb','go to','be'],
        'going to': ['locations','locationsS','gverb','verb','be','go to'],
        'locations': end,
        'locationsS': end,
        'AMadjective': end,
        'adjective PNA': ['noun is'],
        'adjective PNAs': ['plur noun are'],
        'be': ['AMadjective','a','ownerships','PNownerships'],
        'com': ['conjunction'],
        'conjunction': stem2,
        'adjectiveQ': ['noun'],
        'punct': stem,
        'a': ['adjectiveQ','noun'],
        'a _': ['adjective PNA','noun is'],
        'a': ['adjectiveQ','noun'],
        'amount START': ['adjective PNAs','plur noun are'],
        'amount': ['adjective','plur noun'],
        'answer': end,
        'ownerships': end,
        'ownership': ['adjectiveO','nounO','plur nounO','adjectiveOS','amount owned'],
        'PNownerships': end,
        'PNownership': ['adjectiveO','nounO','plur nounO','adjectiveOS','amount owned'],
        'amount owned': ['plur nounO','adjectiveOS'],
        'adjectiveO': ['nounO'],
        'adjectiveOS': ['plur nounO'],
        'nounO': ['is','was','verbS','past verb'],
        'plur nounO': ['are','were','verb','past verb'],
        'ownershipE': ['adjectiveQ','noun'],
        'PNownershipE': ['adjectiveQ','noun'],

        'qare': ['qpunct'],
        'qis': ['qpunct'],
        'qwill': ['qpunct'],
        'qwas': ['qpunct']
    }
