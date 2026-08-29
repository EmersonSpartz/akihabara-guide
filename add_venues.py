# -*- coding: utf-8 -*-
"""Adds the second research sweep of venues to data.json, geocoding via GSI."""
import json, time, urllib.parse, urllib.request

CR = "https://shop.caferun.jp/shop_search/area_1/mid_area_1/sub_area_1/"

# n, en, cat, theme, addr, hours, food, booze, shisha, pick, url
NEW = [
# ---------------- MAID CAFE (classic maid, the signs he can't read) ----------------
("アキバ絶対領域", "Akiba Zettai Ryouiki", "Maid cafe",
 "Isekai maid cafe: the story is that cats repaying a human kindness have been reincarnated in girl form. Ground-floor shopfront rather than an upstairs room, which makes it the least intimidating door in Akiba to walk through cold. English menu.",
 "東京都千代田区外神田3-1-1 大林ビル1F", "12:00–22:00 daily", 1,1,0,1, "https://akibazettai.com/english/"),
("The Premium Maid Cafe Akihabara", "The Premium Maid Cafe", "Maid cafe",
 "The upmarket end of the maid format: lounge fit-out, table service, cocktails, no shouting. Aimed at people who want the concept without the cheerleading.",
 "東京都千代田区外神田3-8-3", "Weekdays 15:00–25:00 / Sat-Sun-hol 12:00–25:00", 1,1,0,0, CR),
("秋葉原レトロコンカフェ タイムリープ", "Time Leap (Showa Retro)", "Maid cafe",
 "Showa-era time-travel theme. Room is dressed as a 1960s-70s Japanese living room, cast in period clothes, retro menu. A genuinely different look from every pastel concafe around it.",
 "東京都千代田区外神田4-4-7", "17:00–25:00", 1,1,0,1, CR),
("Love Selection", "Love Selection", "Maid cafe",
 "Large classic maid cafe, big cast roster, long hours. One of the easiest to get a seat in on a busy night.",
 "東京都千代田区外神田3-8-7", "Weekdays 15:00–23:00 / Sat-Sun-hol 12:00–23:00", 1,1,0,0, CR),
("クイーンズコート ~女神の中庭~", "Queen's Court", "Maid cafe",
 "Goddess-garden theme, and unusually it opens at 11:00 — one of very few places here you can do as a daytime stop rather than an evening one.",
 "東京都千代田区外神田1-8-3", "11:00–23:00", 1,1,0,0, CR),
("マシュメロ", "Marshmallow", "Maid cafe",
 "Dream/marshmallow theme, all-pastel room. Opens early afternoon and runs late.",
 "東京都千代田区外神田1-9-11", "14:00–23:30", 1,1,0,0, CR),
("And Lovely", "And Lovely", "Maid cafe",
 "Fashion-forward maid cafe, closer to a girls-bar look than a frilly one. Runs to 1am on weekends.",
 "東京都千代田区外神田1-9-11", "Weekdays 15:00–24:00 / Sat-Sun-hol 13:00–25:00", 1,1,0,0, CR),
("Freedom Clever", "Freedom Clever", "Maid cafe",
 "The gimmick is that the cast are explicitly NOT servile — the concept is selfish, blunt girls who please themselves. An inversion of the whole maid premise.",
 "東京都千代田区外神田3-8-7", "Weekdays 15:00–23:00 / Sat-Sun-hol 12:00–23:00", 1,1,0,1, CR),
("RoyalDrop", "RoyalDrop", "Maid cafe",
 "Royal-court theme, opened recently, so the fit-out is new and clean.",
 "東京都千代田区外神田4-6-10", "Weekdays 17:00–24:00 / Sat-Sun 15:00–24:00", 1,1,0,0, CR),
("Classy Princess", "Classy Princess", "Maid cafe",
 "Princess theme, open until 1am.", "東京都千代田区外神田4-4-7 MTビル5F", "16:00–25:00", 1,1,0,0, CR),
("minette", "minette", "Maid cafe",
 "Small, quiet, conversation-led room. Good if a loud concafe is not what you want.",
 "東京都千代田区外神田3-15-6", "16:30–23:00", 1,1,0,0, CR),
("曖昧 - ai♡mai", "Ai-Mai (Ambiguous)", "Maid cafe",
 "'Mellow x cute' theme, and it opens at noon — another rare daytime option.",
 "東京都千代田区外神田3-10-5", "12:00–22:00", 1,1,0,0, CR),

# ---------------- CONCEPT CAFE (strong, legible themes) ----------------
("あるこほりっく 秋葉原院", "Alcoholic (Hospital)", "Concept cafe",
 "Hospital. Cast are nurses, the menu is the treatment, and the private rooms are branded as the ICU. There is an all-you-can-drink 'drip'. The most committed medical bit in Akiba.",
 "東京都千代田区外神田4-4-7 MTビル8F", "16:00–25:00", 1,1,0,1, "https://www.alcoholic-cafe.com/"),
("DEVIL CLINIC", "Devil Clinic", "Concept cafe",
 "The other clinic: little-devil nurses instead of straight nurses. Horns, tails, red-and-black room. Opens early afternoon.",
 "東京都千代田区外神田3-1-15", "14:00–23:00", 1,1,0,0, CR),
("探偵酒場Re:quest", "Detective Bar Re:quest", "Concept cafe",
 "Detective agency. You are the client, the cast are investigators, and it runs 9pm to 4:30am — this is the deep-night option once everything else has shut.",
 "東京都千代田区外神田3-10-5", "21:00–04:30", 1,1,0,1, CR),
("ゆめかわ銭湯コンカフェ カランコロン", "Karan Koron (Dreamy Bathhouse)", "Concept cafe",
 "A Japanese public bathhouse, rebuilt as a pastel dream version — tiled walls, bath stools, wall mural, the works. Nobody actually bathes. Runs to 5am.",
 "東京都千代田区外神田3-16-13", "19:00–05:00", 1,1,0,1, CR),
("Colorful Lovepotion", "Colorful Lovepotion", "Concept cafe",
 "Magic laboratory. Drinks are mixed in front of you as potions, with colour-change reactions. Closed Thursdays.",
 "東京都千代田区外神田3-14-7 東雲堂ビル2F", "Weekdays 15:00–23:00 / Sat-Sun-hol 14:00–23:00. Closed Thu.", 1,1,0,1, CR),
("幻想和ロリィタコンカフェ 華麗堂", "Kareido (Wa-Lolita Fantasy)", "Concept cafe",
 "Japanese-gothic Lolita: kimono fabrics cut into Victorian silhouettes, dark wood and lantern room. Visually the most striking costume work in the district.",
 "東京都千代田区外神田3-16-13", "16:00–24:00", 1,1,0,1, CR),
("アキバリウム", "Akibarium", "Concept cafe",
 "Aquarium-and-angels hybrid. Cafe by day, bar after 7pm, and it is one of the very few here with proper box seating for a group rather than a counter.",
 "東京都千代田区神田練塀町70", "19:00–27:00 (to 3am)", 1,1,0,0, "https://akibarium.com/"),
("シスターカフェ MistyVeil", "Sister Cafe Misty Veil", "Concept cafe",
 "Convent-and-secret-laboratory mash-up: nun habits, church furniture, alchemy props. Closed Mondays.",
 "東京都千代田区外神田4-6-2", "Weekdays 18:00–23:00 / Sat-Sun-hol 17:00–23:00. Closed Mon.", 1,1,0,0, CR),
("シスターカフェ クラリスベール", "Sister Cafe Clarisbelle", "Concept cafe",
 "Straight church theme — stained glass, pews, choir robes. Quiet and slow-paced by concafe standards.",
 "東京都千代田区外神田3-2-13 橋爪ビル3F", "18:00–23:00", 1,1,0,0, CR),
("猫耳シスターカフェ リディアベール", "Lydiabelle (Cat-Ear Sisters)", "Concept cafe",
 "Same convent idea with cat ears added. Sister venue to Clarisbelle, same building.",
 "東京都千代田区外神田3-2-13", "18:00–23:00", 1,1,0,0, CR),
("MERRY HILLS", "Merry Hills", "Concept cafe",
 "Storybook castle. Turrets, thrones, banquet-hall fit-out. Open from 1pm to 1am, one of the widest windows on this list.",
 "東京都千代田区外神田1-6-1", "13:00–25:00", 1,1,0,0, CR),
("星のお姫様", "Star Princess", "Concept cafe",
 "Night-sky and constellation theme, fibre-optic ceiling. Closed Mondays.",
 "東京都千代田区外神田3-14-5", "Tue-Fri from 18:00 / Sat-Sun from 15:00. Closed Mon.", 1,1,0,0, CR),
("つきのうらがわ", "The Far Side of the Moon", "Concept cafe",
 "Lunar theme played melancholy rather than cute — dim, blue, slow. A deliberate counterweight to the pastel places.",
 "東京都千代田区外神田3-8-8", "Weekdays 18:00–24:00 / Sat-Sun-hol 16:00–24:00", 1,1,0,0, CR),
("みざりー", "Misery", "Concept cafe",
 "Yandere theme: the cast play obsessive, unwell characters. Bandages, hospital gowns, a deliberately uncomfortable bit. Not a gentle one.",
 "東京都千代田区神田松永町1", "Weekdays & Sun 18:00–24:00 / Fri-Sat later", 1,1,0,1, CR),
("Candeedoll", "Candeedoll", "Concept cafe",
 "Ball-jointed-doll theme dressed as a secret candy party. Heavy doll makeup on the cast.",
 "東京都千代田区外神田3-1-3", "Weekdays 15:00–24:00 / Sat-Sun-hol 13:00–24:00", 1,1,0,0, CR),
("超☆新☆星", "Chou Shin Sei (Supernova)", "Concept cafe",
 "Glitter-and-space idol theme, open from noon.", "東京都千代田区外神田3-8-3 針谷ビル3F", "12:00–23:00", 1,1,0,0, CR),
("Cherie bell", "Cherie Bell", "Concept cafe",
 "Butterfly and flower garden room, heavy on the floral set dressing.",
 "東京都千代田区外神田3-13-5", "Weekdays 15:00–22:00 / Sat-Sun-hol 13:00–22:00", 1,1,0,0, CR),
("推しへの愛は深く", "Oshi e no Ai wa Fukaku", "Concept cafe",
 "Built around hard drinking and fandom devotion — a 'galaxy militia' bit, and the drinking is the point rather than the parfaits. Open to 1am Fri/Sat.",
 "東京都千代田区外神田4-13-7", "Mon-Thu & Sun 17:00–23:30 / Fri-Sat-hol 17:00–25:00", 1,1,0,0, CR),
("推しは推せるときに推せっ！TOKYO 秋葉原店", "Oshi wa Oseru Toki ni Ose", "Concept cafe",
 "Named for the fandom proverb 'support your favourite while you still can'. Idol-support theme, walls covered in fan boards.",
 "東京都千代田区神田松永町1", "17:00–23:00", 1,1,0,0, CR),
("＆me", "&me", "Concept cafe",
 "Deliberately low-key: no costume gimmick, cast in normal clothes, conversation-led. The soft landing if the full concafe thing feels like a lot.",
 "東京都千代田区外神田3-1-3", "16:00–24:00", 1,1,0,0, CR),
("pinkie", "Pinkie", "Concept cafe",
 "Fluffy-animal pastel room, open from noon — good daytime filler between shops.",
 "東京都千代田区外神田3-5-5 末広町ハイム105", "12:00–22:00", 1,1,0,0, CR),
("Fantasia Bell", "Fantasia Bell", "Concept cafe",
 "Anime cosplay cabaret rather than a cafe: the cast are in character costumes from named series, and it runs as an evening drinking room.",
 "東京都千代田区内神田3-13-3", "Weekdays 19:00–24:00 / Sat-Sun-hol 18:00–24:00", 1,1,0,0, CR),
("RABBIT CASTLE", "Rabbit Castle", "Concept cafe",
 "Bunny-girl castle theme. Check the X account for hours, they move.",
 "東京都千代田区外神田4-4-8", "Evening; check X account", 1,1,0,0, CR),

# ---------------- ANIMAL-THEMED CONCAFE (staff in animal roles, not real animals) ----------------
("アキバわんわん帝国", "Akiba Wanwan Empire (Dog)", "Concept cafe",
 "Dog x maid: the cast play puppies, complete with ears, tails and being scolded. No actual dogs.",
 "東京都千代田区外神田3-14-5", "Weekdays 17:00–23:00 / Sat-Sun-hol 15:00–23:00", 1,1,0,0, CR),
("みゃおみゃお", "Myao Myao (Kitten)", "Concept cafe",
 "The cat version of the same idea — cast as kittens, you as the owner. Classic brown-wood room.",
 "東京都千代田区神田佐久間町1-16-1", "Mon-Fri 16:00–24:00 / Sat-Sun 14:00–24:00", 1,1,0,0, CR),
("みけねこカフェ 2nd stage", "Mikeneko Cafe 2nd Stage", "Concept cafe",
 "Calico-cat theme, runs to 1am.", "東京都千代田区外神田3-8-17", "18:00–01:00", 1,1,0,0, CR),
("にゃんたー×にゃんたー", "Nyanter x Nyanter", "Concept cafe",
 "Darker take on the cat-maid theme — black-and-red room rather than pastel. Opens at noon.",
 "東京都千代田区神田佐久間町1-16-1", "12:00–23:00", 1,1,0,0, CR),
("ぷりしーにゃ", "Puri-Shi-Nya (Police Cats)", "Concept cafe",
 "Police cats. Uniforms, cat ears, mock arrests. Late on Fri/Sat.",
 "東京都千代田区外神田3-8-5", "16:30–23:00 (to 25:00 Fri/Sat/hol)", 1,1,0,0, CR),
("すい〜ときゃっと", "Sweet Cat", "Concept cafe",
 "Dessert-led cat theme, parfait menu is the main event.",
 "東京都千代田区外神田4-4-8", "Weekdays 17:00–23:00 / Sat-Sun-hol 15:00–23:00", 1,1,0,0, CR),

# ---------------- MALE STAFF / BUTLER / OTOKONOKO ----------------
("男の娘メイドカフェ&バー NEWTYPE", "NEWTYPE (Otokonoko Maid Cafe & Bar)", "Male staff & butler",
 "The original otokonoko ('male daughter') maid cafe, running since 2009. Every member of staff is male and in maid dress. Open until 5am Fri/Sat.",
 "東京都千代田区外神田3-7-12 イサミヤ第8ビル3F", "Daily 18:00–23:00 / Fri-Sat 18:00–05:00", 1,1,0,1, "https://newtype.ms/"),
("お菓子と煙の男装執事喫茶 ユーカリプタス", "Eucalyptus (Cross-dressing Butler + Shisha)", "Male staff & butler",
 "Butler cafe where the butlers are women in men's dress, crossed with a shisha lounge and homemade cake counter — 50+ shisha flavours. Open since 2018 and genuinely one-of-a-kind: nothing else combines these three things.",
 "東京都千代田区外神田3-7-8 インタスビル602", "Afternoon–late; check the shop site", 1,1,1,1, "http://eucalyptus.akiba-white.com/"),
("帝國迎賓館", "Teikoku Geihinkan (Imperial Guest House)", "Male staff & butler",
 "Garçon cafe: male cast in formal service dress, imperial-palace fit-out. Aimed at women and couples rather than the usual concafe crowd.",
 "東京都千代田区外神田3-14-4", "Evening; check shop listing", 1,1,0,0, CR),
("私立輝羅星学院プリンス部", "Kirahoshi Academy Prince Club", "Male staff & butler",
 "Fictional private academy staffed by 'princes'. You are a transfer student. Uniforms, class bell, the lot.",
 "東京都千代田区外神田3-1-3", "Weekdays 16:00–23:00 / Sat-Sun 15:00–23:00", 1,1,0,0, CR),
("プリズンカフェ 秋葉原 メンズ", "Prison Cafe Akihabara (Men's floor)", "Male staff & butler",
 "The male-cast counterpart of the prison cafe — same cells and inmate bit, male inmates.",
 "東京都千代田区神田松永町1", "18:00–25:00", 1,1,0,0, CR),
("EMPEROR", "Emperor", "Male staff & butler",
 "Male-cast concept bar on an emperor/court theme.", "東京都千代田区外神田4-6-10", "16:00–23:00", 1,1,0,0, CR),

# ---------------- ANISONG & GAME BARS ----------------
("アニソンDJ BAR あるけみすと", "Anisong DJ Bar Alchemist", "Anisong & game bar",
 "Small DJ bar playing current anisong and Vocaloid rather than the classics. Younger, cheaper and much less intimidating than a club.",
 "東京都千代田区神田佐久間町2-11 AOIビル2F", "Evening–late; event nights vary", 0,1,0,0, "https://otaku-bar.com/8922"),
("アニソンDJ-club 雷神", "Anisong DJ-club Raijin", "Anisong & game bar",
 "Three floors, 40+ anime and subculture DJ events a month. A real club rather than a bar — check what's on before going.",
 "東京都千代田区神田佐久間町2-10", "Event nights, typically 22:00–late", 0,1,0,0, "https://otaku-bar.com/8922"),
("アニソンバー ギルド 秋葉原店", "Anisong Bar Guild", "Anisong & game bar",
 "The biggest anisong karaoke bar chain in Japan. Half concept cafe, half karaoke box — costumed staff sing with you. The easiest entry point if you want to sing.",
 "東京都千代田区外神田1-10-11 森ビルB1F", "Evening–late", 1,1,0,0, "https://otaku-bar.com/8922"),
("アニソンカラオケBAR 高まり研究所", "Takamari Laboratory (Anisong Karaoke)", "Anisong & game bar",
 "'Excitement research institute' — anisong and Vocaloid karaoke in a lab-coat bit. Runs to 5am Fri/Sat.",
 "東京都千代田区外神田3-6-17 菊池ビル1F", "18:00–23:00 / Fri-Sat-hol 18:00–05:00", 1,1,0,0, "https://otaku-bar.com/8922"),
("アニソンカフェ すた～ず@AKIBA", "Anisong Cafe Stars @AKIBA", "Anisong & game bar",
 "Costumed staff perform otaku 'arts' — song, dance, bits — between drinks. Late-night.",
 "東京都千代田区神田須田町2-23 野村第一ビル1F/B1", "Evening–late night", 1,1,0,0, "https://otaku-bar.com/8922"),
("アニソンカラオケバー&ダイニング ロンドベル", "Londo Bell (Anisong Karaoke & Dining)", "Anisong & game bar",
 "Underground 'secret base' fit-out with an actual food menu, which most anisong bars do not have. Staff know their series.",
 "東京都千代田区神田平河町2 大興ビルB1", "Evening–late", 1,1,0,0, "https://otaku-bar.com/8922"),
("アニソンバー もふる 秋葉原店", "Mofuru", "Anisong & game bar",
 "For people who want to hear anisong but not sing it. Cast in normal clothes, low-key, no karaoke pressure.",
 "東京都千代田区外神田3-8-5", "Evening–late", 0,1,0,0, "https://mofru.com/akihabara/"),
("アニカラ★アーミーズ", "Anikara Armies (Military)", "Anisong & game bar",
 "Military-themed anime karaoke. Cast hold ranks and wear uniforms that switch seasonally between army and naval dress. Free soft-drink refills and a snack bar.",
 "東京都千代田区外神田1-5-7 宝ビル5F", "Weekdays 16:00–22:00 / Sat-Sun 13:00–22:00", 1,1,0,1, CR),
("GAME BAR A-Button", "Game Bar A-Button", "Anisong & game bar",
 "Long-running barcade. Consoles old and new, quality over quantity, and a crowd that will actually play you. Closes irregularly — check the X account.",
 "東京都台東区台東1-13-9 第五光生ビル1F", "Mon-Sat & hol 18:00–23:00 / Sun 17:00–23:00. Irregular closures.", 1,1,0,1, "http://a-button.jp/"),
("eXeField Akiba", "eXeField Akiba (esports)", "Anisong & game bar",
 "NTT's esports venue inside Akihabara UDX. Cafe area with beer and food, play area by the hour, and frequent tournaments you can watch.",
 "東京都千代田区外神田4-14-1 秋葉原UDX 4F", "11:00–22:00. Closed Tue.", 1,1,0,0, "https://en.akihabara-bc.jp/akihabara-gamingbar/"),
("TCG/BOARD GAME Cafe & Bar FUN", "TCG / Board Game Cafe & Bar FUN", "Anisong & game bar",
 "Board game and trading-card bar where the bartender will build you a cocktail based on a card you hand over. 10 min from Akiba, 1 min from Okachimachi.",
 "東京都台東区上野5-23-8 八重垣ビルB1F", "Evening–23:30, reservations advised. ¥500 cover.", 1,1,0,1, "https://www.tablecheck.com/en/tcg-cafebar"),

# ---------------- IDOL ----------------
("秋葉原ディアステージ", "Dear Stage", "Idol venue",
 "Live bar where the staff are trainee idols who serve you and then get on stage. Dempagumi.inc came out of this room. Ground floor is the stage (cover ~¥1,000 with a drink), bars upstairs. The most historically important venue on this list.",
 "東京都千代田区外神田3-10-9 DEMPAビル", "Mon-Fri 18:00–22:00 / Sat-Sun-hol 17:00–22:00", 1,1,0,1, "https://akiba.or.jp/wp_en/store/s187/"),

# ---------------- SHISHA ----------------
("お菓子と煙 サキュバスシーシャ リリス", "Succubus Shisha LILITH", "Shisha",
 "Succubus-themed shisha concafe — cast in horns and wings prepare the pipe. Newest of the concafe-shisha crossovers in Akiba.",
 "東京都千代田区外神田3-16-13", "Evening–late; check X account", 0,1,1,1, "https://con-cafe.jp/"),
("Chill Chill AKIBA", "Chill Chill Akiba", "Shisha",
 "Straight, comfortable shisha lounge with no concept-cafe element. Open from 1pm, which is unusual.",
 "東京都千代田区外神田4-6-1 4F", "13:00–24:00", 0,1,1,0, "https://www.japanshishatimes.jp/feature/shishamatome-akiba"),
("AKIBA Smokers", "Akiba Smokers", "Shisha",
 "Neighbourhood shisha lounge on the Suehirocho side.", "東京都千代田区外神田3-8-17", "Afternoon–late; check shop", 0,1,1,0, "https://www.japanshishatimes.jp/feature/shishamatome-akiba"),
("Forrest Mansion", "Forrest Mansion", "Shisha",
 "Forest-lodge fit-out over two floors near Kanda Sudacho. Quieter and greener than the Electric Town shisha rooms.",
 "東京都千代田区神田須田町2-23-23 広瀬ビル1F/B1F", "Afternoon–late; check shop", 0,1,1,0, "https://www.japanshishatimes.jp/feature/shishamatome-akiba"),
("Bunny Palace", "Bunny Palace", "Shisha",
 "Bunny-costume concafe with shisha service.", "東京都千代田区神田佐久間町1-16-17 大橋ビル701", "Evening; check X account", 0,1,1,0, "https://www.japanshishatimes.jp/feature/shishamatome-akiba"),

# ---------------- ANIMAL CAFES (real animals) ----------------
("猫カフェ MOCHA 秋葉原店", "Cat Cafe MOCHA Akihabara", "Animal cafe",
 "The design-led cat cafe chain — bright timber, plants, cats with room to escape you. Much nicer room than the older cat cafes.",
 "東京都千代田区外神田4-4-3 秋葉原SILビル2F", "Typically 10:00–20:00", 0,0,0,0, "https://catmocha.jp/en/shop/akihabara/"),
("猫喫茶 空陸家 秋葉原店", "Nekokissa Coorikuya Akihabara", "Animal cafe",
 "Older-style Japanese cat cafe, calmer and less styled than MOCHA. 5 min from the station.",
 "東京都千代田区外神田4-4-10 3F", "Typically 11:00–20:00", 0,0,0,0, "https://www.coorikuya.com/shop/akihabara/"),
("東京道楽", "Tokyo Doraku (Reptile Cafe)", "Animal cafe",
 "Reptile cafe: snakes, lizards and tortoises you can handle. Closed Mon/Tue/Wed, so plan around it.",
 "東京都千代田区神田須田町1-4-23", "Weekdays 12:00–20:00 / Sat-Sun 12:00–19:00. Closed Mon-Wed.", 0,0,0,1, "https://akihabara-bc.jp/akihabara-animal-cafe/"),

# ---------------- HISTORIC KANDA ----------------
("明神下 神田川本店", "Myojinshita Kandagawa", "Historic Kanda",
 "Grilled eel, founded 1805. Rebuilt after the earthquake and the firebombing, still in the family. Tatami rooms, charcoal, no menu theatre — the oldest restaurant on this list by a wide margin.",
 "東京都千代田区外神田2-5-11", "Lunch and dinner; closed Sun. Booking advised.", 1,1,0,1, "https://www.norenkai.net/portfolio-item/明神下-神田川本店/"),
("天野屋", "Amanoya", "Historic Kanda",
 "Amazake shop founded 1846, at the foot of the Kanda Myojin shrine steps. The koji is still fermented in cellars under the building. Daytime only, closed Tuesdays. In summer they do an amazake shaved ice.",
 "東京都千代田区外神田2-18-15", "Cafe 10:00–16:00, shop to 17:00. Closed Tue.", 1,1,0,1, "https://visit-chiyoda.tokyo/app/spot/detail/506"),
("松栄亭", "Shoeitei", "Historic Kanda",
 "Western-style Japanese diner founded 1907. The signature dish, a savoury kakiage fritter, was invented at the request of the novelist Natsume Soseki. Lunchtime, closed weekends.",
 "東京都千代田区神田淡路町2-8", "Lunch–early evening; closed Sun & hol.", 1,1,0,1, "http://shinise.tv/shoeitei/"),

# ---------------- CURRY & LOCAL FOOD ----------------
("秋葉原 カリガリ 総本店", "Akihabara Caligari", "Curry & local food",
 "Won the Kanda Curry Grand Prix in 2019 and placed second in 2023. The house curry is a coconut-heavy Thai-Japanese hybrid that started as an off-menu dish at a Ginza club. Open 11am to 11pm straight through, which almost nothing here does.",
 "東京都千代田区外神田3-6-9 沖村ビル1F", "11:00–23:00 daily, no break", 1,1,0,1, "https://www.caligari.jp/"),

# ---------------- ARCHES / CRAFT ----------------
("mAAch ecute 神田万世橋", "mAAch ecute Kanda Manseibashi", "Bar / craft",
 "The 1912 Manseibashi station, converted. Original red brick arches and the old platform stairs are still there, and there is a deck over the Kanda river. Cafes, a bakery and bars inside — the nicest place in the area to sit outside with a drink.",
 "東京都千代田区神田須田町1-25-4", "Shops typically 11:00–21:00 (restaurants later)", 1,1,0,1, "https://www.ecute.jp/maach"),
("2k540 AKI-OKA ARTISAN", "2k540 AKI-OKA ARTISAN", "Bar / craft",
 "Fifty craft workshops built into the railway viaduct between Akihabara and Okachimachi, with cafes among them. Daytime, and most tenants close Wednesdays.",
 "東京都台東区上野5-9", "Typically 11:00–19:00. Many shops closed Wed.", 1,0,0,0, "https://www.jrtk.jp/2k540/"),
]

FIELDS = ("n","en","cat","theme","addr","hours","food","booze","shisha","pick","url")

def geocode(addr):
    q = addr.split(" ")[0]  # strip building name; GSI wants the numeric address
    u = "https://msearch.gsi.go.jp/address-search/AddressSearch?q=" + urllib.parse.quote(q)
    with urllib.request.urlopen(u, timeout=20) as r:
        j = json.load(r)
    if not j:
        return None, None, q
    c = j[0]["geometry"]["coordinates"]
    return round(c[1], 6), round(c[0], 6), q

d = json.load(open("data.json", encoding="utf-8"))
have = {v["n"] for v in d}
added, failed = 0, []
for row in NEW:
    v = dict(zip(FIELDS, row))
    if v["n"] in have:
        print("skip dup:", v["n"]); continue
    lat, lng, q = geocode(v["addr"])
    if lat is None:
        failed.append(v["n"]); continue
    v["lat"], v["lng"], v["geoq"] = lat, lng, q
    d.append(v); have.add(v["n"]); added += 1
    time.sleep(0.25)

json.dump(d, open("data.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"added {added}, total {len(d)}")
if failed: print("GEOCODE FAILED:", failed)
