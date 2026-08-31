# -*- coding: utf-8 -*-
"""Rewrite descriptions to lead with theme and atmosphere rather than food or dates."""
import json
R = {
# ---------- HISTORIC KANDA: the building IS the theme ----------
"かんだやぶそば":"You come through a walled garden into a low wooden room, and the thing that hits you is the sound: every order is called across the floor in a singsong chant, staff in kimono answering each other over your head. It has run that way for a century and the whole room moves to it.",
"神田まつや":"A 1925 wooden room that came through both the earthquake and the firebombing, still run on communal tables — you get sat down opposite strangers and that is the point. Loud, fast, thick with men drinking sake at three in the afternoon.",
"いせ源":"A 1937 wooden house where you sit on tatami around a charcoal pot on the floor. In winter the entire building smells of monkfish stock. One of four pre-war houses on the same Kanda corner, all designated historic buildings — the densest surviving pocket of 1930s Tokyo anywhere central.",
"ぼたん":"Paper screens, tatami, an iron pan of charcoal set on your table, and a woman in kimono who cooks the whole thing herself and will not let you touch it. No menu, no choices. It feels like eating in 1930 because structurally you are.",
"竹むら":"A three-storey wooden sweets house from 1930 with an irimoya roof that reads as four stacked layers from the street, bamboo and plum carved into the first-floor railing by hand, and wooden lanterns hung under the eaves. Bamboo turns up again in the ceiling and the window frames. One of the most photographed buildings in central Tokyo, and inside it is still just a very quiet afternoon room.",
"明神下 神田川本店":"Shoes off, tatami rooms, charcoal smoke, and a complete absence of theatre — the atmosphere here is that nothing has been added since 1805. Same family throughout. Booking, and dress like you mean it.",
"天野屋":"A wooden shopfront at the foot of the Kanda Myojin shrine steps with fermentation cellars still working under the floorboards. You sit in a small tatami tea room off the shop, next to the shrine gate. Reads as a shrine outbuilding, which is more or less what it is. Daytime only.",
"松栄亭":"Tiny, plain and family-run, and pointedly not restored: laminate, a counter, a few tables, an old till. The mood is Showa office lunch rather than heritage dining, which is exactly why it is worth the walk.",
# ---------- CURRY: honest about having no atmosphere ----------
"秋葉原 カリガリ 総本店":"Worth being straight with you: this is a food stop, not an experience — a small counter room with no theme at all. It earns its place because it is open 11am to 11pm without a break, so it is the fallback when every atmospheric place in Kanda is shut between services.",
"日乃屋カレー 神田本店":"A stand-and-eat counter with zero atmosphere, listed only because Akihabara and Kanda are a serious curry district and this is the shop that won it and turned into a chain. Fast, cheap, in and out.",
"欧風カレー ボンディ 神保町本店":"The one curry shop here with a room worth sitting in: up a staircase inside a second-hand bookshop building in Jimbocho, so you eat surrounded by the book district's particular dusty quiet. Dim, wood-panelled, no rush. 15 min from Akiba.",
# ---------- ARCHES ----------
"常陸野ブルーイング・ラボ 神田万世橋":"You drink inside the brick arches of the 1912 Manseibashi station with the Chuo line running directly overhead — you feel the trains through the floor before you hear them. Bare red brick, iron fittings, and a deck out over the Kanda river.",
"常陸野ブルーイング 秋葉原":"Under the SEEKBASE arches with a working still standing in the room, so you are drinking next to the distilling gear rather than a photo of it.",
"mAAch ecute 神田万世橋":"A 1912 station converted instead of demolished. The original red brick arches are intact, the old platform staircase still climbs to a viewing deck set between two live tracks, and there is a river deck below. Trains pass on both sides while you sit. The nicest place in the whole area to be outside with a drink.",
"2k540 AKI-OKA ARTISAN":"A long white-painted viaduct with daylight falling between the pillars and fifty craft workshops built into the arches, cafes scattered among them. Almost no tourists, very quiet, and you watch people actually making things. Daytime only.",
# ---------- ANIMAL: what the room is like ----------
"Owl Cafe アキバフクロウ":"Lights down, no music, near-silence, and about 40 owls on perches at eye level all around you. Reservation-only in small groups so it never gets loud or crowded. Much closer to a quiet aviary than to a cafe.",
"猫カフェ MOCHA 秋葉原店":"Bright timber, plants, big windows and high walkways so the cats can get away from you whenever they like. The room is designed like a good apartment rather than a holding pen, which is the whole difference.",
"猫喫茶 空陸家 秋葉原店":"Older, dimmer and plainer than MOCHA — a lived-in room rather than a styled one. Calmer for it.",
"うさぎといっしょ / ハリネズミパラダイス 秋葉原":"Small functional rooms inside a pet-shop building. No atmosphere to speak of; you are here for the hedgehogs and rabbits, not the setting.",
"東京道楽":"Vivariums along every wall and staff who will hand you a snake. Reptile room first, cafe a distant second. Closed Mon-Wed, so plan around it.",
# ---------- THEMED ----------
"忍者喫茶 不忍カフェ 秋葉原万世城":"A ninja castle over three floors, and the staff never break character: shuriken throwing, sword catching, board breaking, a poi light show in the dark, matcha whisked at your table. The closest thing in Akiba to an actual attraction you happen to eat inside.",
"鉄道居酒屋 LittleTGV":"The room is a rail carriage — real railway hardware bolted everywhere, seats and fittings pulled from actual trains, staff working as 'attendants' and running station-announcement gags over a PA. Train-otaku through and through, and running since 2004.",
"FINAL FANTASY EORZEA CAFE":"Built as the Carline Canopy tavern from Gridania, so you are sitting inside a specific room from the game rather than a generic tie-in. Staff in character, in-world menu, alchemist-potion drinks. Booking basically required.",
"TOKYO VIDEO GAMERS":"A bar built into the railway arches with cabinets and consoles you can actually play while you drink, officially licensed by SNK, Sega and Arc System Works. Dark, low, arcade-lit. Opens at 11am, so it works in daylight too.",
"カジノクエスト":"A full casino floor — blackjack, poker, roulette, real chips and no cash payout — dealt by croupiers in maid uniform. The joke is that it is played completely straight.",
"アキバギルド":"Big casino-and-arcade hybrid done as an adventurers' guild. Opens at 11:00 on weekends, one of very few themed rooms here you can walk into in the morning.",
"MOGRA":"A basement club, not a concafe: proper sound system, real DJs, and a policy of playing only anime songs, game music, doujin and Niconico tracks. Weeknights it runs quietly as a bar; Friday and Saturday it is a club until 5am.",
"モンハン酒場 東京秋葉原 HUNTERS BAR":"A timber hunters' guild hall hung with weapons and monster parts, dressed as the in-game tavern and licensed by Capcom to do it. Dishes arrive plated as the meals from the games, and there are private karaoke rooms off the back.",
"グッドスマイル×アニメイトカフェ 秋葉原":"A licensed collab cafe that redresses the entire room for a different series every few weeks, so it is a genuinely different space each visit. Reservation-only when a popular title is running.",
"高まり研究所":"Anime-song and Vocaloid karaoke staged as a fake research institute: lab coats, clipboards, your song choices solemnly logged as data. Runs to 5am Fri and Sat.",
# ---------- IDOL ----------
"秋葉原ディアステージ":"A cramped, loud, low-ceilinged room where the person who just brought your drink gets on the stage twenty minutes later, and the crowd knows all the calls. Stage on the ground floor, bars above. Dempagumi.inc came out of this room, which tells you the level of the trainees serving you.",
}
d=json.load(open('data.json',encoding='utf-8'))
n=0
for v in d:
    if v['n'] in R: v['theme']=R[v['n']]; n+=1
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(f"rewrote {n} of {len(R)} targeted; total {len(d)}")
missing=[k for k in R if k not in {x['n'] for x in d}]
print("NOT FOUND:",missing) if missing else print("all matched")
