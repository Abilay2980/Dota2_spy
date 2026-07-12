from random import shuffle
a = ["Axe","Bristleback","Centaur Warrunner","Winter Wywern","Largo","Chaos Knight","Dawnbreaker","Kez","Doom","Dragon Knight","Earth Spirit","Earthshaker","Huskar","Kunkka","Legion Commander","Lifestealer","Mars","Night Stalker","Ogre Magi","Omniknight","Primal Beast","Pudge","Slardar","Spirit Breaker","Sven","Tidehunter","Timbersaw","Tiny","Treant Protector","Tusk","Underlord","Undying","Wraith King","Anti-Mage","Arc Warden","Bloodseeker","Bounty Hunter","Broodmother","Clinkz","Drow Ranger","Ember Spirit","Faceless Void","Gyrocopter","Hoodwink","Juggernaut","Luna","Medusa","Meepo","Mirana","Monkey King","Morphling","Naga Siren","Nyx Assassin","Pangolier","Phantom Assassin","Phantom Lancer","Razor","Riki","Shadow Fiend","Slark","Sniper","Spectre","Templar Assassin","Terrorblade","Troll Warlord","Ursa","Vengeful Spirit","Venomancer","Viper","Weaver","Ancient Apparition","Bane","Batrider","Chen","Crystal Maiden","Dark Seer","Dark Willow","Dazzle","Death Prophet","Disruptor","Enchantress","Enigma","Grimstroke","Invoker","Jakiro","Keeper of the Light","Leshrac","Lich","Lina","Lion","Muerta","Nature's Prophet","Necrophos","Oracle","Outworld Destroyer","Puck","Pugna","Queen of Pain","Rubick","Shadow Demon","Shadow Shaman","Silencer","Skywrath Mage","Storm Spirit","Tinker","Visage","Void Spirit","Warlock","Windranger","Witch Doctor","Zeus","Abaddon","Alchemist","Beastmaster","Brewmaster","Clockwerk","Io","Lone Druid","Lycan","Magnus","Marci","Phoenix","Sand King","Snapfire","Techies","Ringmaster"]
shuffle(a)
c = ["Импостер"]
n= 7
for i in range(n):
    c.append(a[0])
shuffle(c)
for i in range(n*2):
    b = int(input())
    if b == 1:
        print(c[0])
        c=c[1:]
    if b == 2:
        for j in range(20):
            print("\n")




