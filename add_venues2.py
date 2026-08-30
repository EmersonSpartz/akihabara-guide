# -*- coding: utf-8 -*-
"""Third sweep: official collab bars, vampire/android concafes, male-dress cafes, curry."""
import json, time, urllib.parse, urllib.request

CR="https://shop.caferun.jp/shop_search/area_1/mid_area_1/sub_area_1/"
NEW=[
("モンハン酒場 東京秋葉原 HUNTERS BAR","Monster Hunter Sakaba (HUNTERS BAR)","Themed venue",
 "The official Capcom Monster Hunter restaurant, moved here from Shinjuku. Timber hunters-guild hall hung with weapons and monster parts, dishes plated as the in-game meals, and private karaoke rooms attached. Table charge ¥700 weekdays / ¥900 weekends, includes a badge.",
 "東京都千代田区外神田1-1-10 パセラリゾーツAKIBA 3F","Weekdays 12:00–23:00 / Sat-Sun-hol 10:45–23:00 (90-min seatings)",1,1,0,1,
 "https://paselabo.pasela.co.jp/hunters-bar/"),
("グッドスマイル×アニメイトカフェ 秋葉原","Good Smile x Animate Cafe","Themed venue",
 "Permanent licensed collab cafe run jointly by Good Smile Company and Animate. The series changes every few weeks and the whole room is redressed for it, so it is different every visit. Usually reservation-only when a popular title is running.",
 "東京都千代田区外神田1-7-6 AKIBAカルチャーズZONE 5F","Varies by collab; often reservation-only. Check the site before going.",1,0,0,1,
 "https://cafe.animate.co.jp/shop/akihabara/"),
("吸血鬼メイド喫茶 メメント・モリと死の舞踏","Memento Mori (Vampire Maid Cafe)","Concept cafe",
 "Vampire maid cafe, named for the danse macabre. Coffin furniture, blood-red drinks, cast in Victorian mourning dress. Opens at 2pm, which is early for a theme this heavy.",
 "東京都千代田区外神田3-14-4 国際ビル2F-A","14:00–24:00",1,1,0,1,CR),
("プラスティックラブ","Plastic Love (Android)","Concept cafe",
 "Androids. The cast play manufactured companions, the menu is written as maintenance, and the room is white-panel and clinical. One of the few concafes here with a genuinely cold aesthetic.",
 "東京都千代田区外神田4-4-8 A-FRONT 2F","18:00–23:00",1,1,0,1,CR),
("〜男装コンカフェ〜イケメンパラドックス 秋葉原","Ikemen Paradox (Male-dress Prison)","Male staff & butler",
 "Danso (women in men's dress) concept cafe on a handsome-prisoner theme. Aimed at women. Cells, uniforms, and a cast who stay in character.",
 "東京都千代田区外神田3-14-6 千住ビル7 B1F","17:00–25:00",1,1,0,1,
 "https://ikepa.tokyo/"),
("AnDia","AnDia (Angels & Demons)","Concept cafe",
 "The room is split between heaven and hell and you pick a side; the cast are angels or demons accordingly. Runs 7pm to 1am.",
 "東京都千代田区神田松永町1 河本ビル5F","19:00–01:00",1,1,0,0,CR),
("シャンテ・ノワール","Chante Noir (Antique Dolls)","Concept cafe",
 "Antique doll parlour: glass cabinets, bisque dolls, dark velvet. Sister shop to White Birth one floor below.",
 "東京都千代田区外神田1-3-5 第二中村ビル3F","Weekdays 17:00–23:00 / Sat-Sun-hol 15:00–23:00",1,1,0,0,CR),
("ホワイトバース","White Birth (Post-apocalyptic Android)","Concept cafe",
 "Androids waking up after the end of the world. Concrete-and-white fit-out, cast in ruined lab dress. One floor up from Chante Noir, same operator, opposite mood.",
 "東京都千代田区外神田1-3-5 第二中村ビル4F","Weekdays 17:00–23:00 / Sat-Sun-hol 15:00–23:00",1,1,0,1,CR),
("LOOP秋葉原 メイド&ダーツバー","LOOP (Maid & Darts Bar)","Anisong & game bar",
 "Maid cafe crossed with a darts bar — you play, they play, and it is a bar rather than table service. Rare format even for Akiba.",
 "東京都千代田区外神田3-1-2 明治ビル2F","Weekdays 18:00–24:00 / Sat-Sun-hol 17:00–24:00",1,1,0,1,CR),
("秋葉原トリプルセブン","Akihabara Triple Seven","Concept cafe",
 "Casino/jackpot theme. Weeknights are short but Friday and Saturday run to 4:30am, making it one of the last places standing.",
 "東京都千代田区外神田3-1-2 明治ビル3F","Weekdays 19:00–23:30 / Fri-Sat 18:00–04:30",1,1,0,0,CR),
("ミルクティアーズ","Milk Tears","Concept cafe",
 "Sold as the most heartbreaking character-development system in Akiba: the cast play out an ongoing story you follow across visits.",
 "東京都千代田区外神田4-4-9","18:00–23:00",1,1,0,0,CR),
("リゾートカフェ マニス","Resort Cafe MANIS","Concept cafe",
 "Tropical resort theme — palms, rattan, holiday drinks. A deliberate break from the dungeon-and-castle end of the street.",
 "東京都千代田区神田佐久間町1-16-1","16:00–24:00",1,1,0,0,CR),
("みるくめいど","Milk Maid","Maid cafe",
 "Straight-down-the-middle maid cafe, open year-round to 1am.",
 "東京都千代田区外神田4-4-7","16:00–25:00. Open year-round.",1,1,0,0,CR),
("高スペックプリンセス","High-Spec Princess","Concept cafe",
 "Princess theme played as a social salon rather than a cafe. Premium end of the pricing.",
 "東京都千代田区外神田3-13-5","Evening; check shop listing",1,1,0,0,CR),
("キュートイヤー","Cuteier","Concept cafe",
 "Budget idol-style concafe up in Soto-Kanda 6, away from the main strip.",
 "東京都千代田区外神田6-15-11","18:00–23:00",1,1,0,0,CR),
("日乃屋カレー 神田本店","Hinoya Curry (Kanda main)","Curry & local food",
 "Won the Kanda Curry Grand Prix in 2013 and spawned a chain off the back of it. Sweet-then-sharp Japanese curry, katsu on top, eaten fast at a counter.",
 "東京都千代田区鍛冶町2-11-16","Lunch through evening; check on the day",1,0,0,1,
 "https://hinoya.jp/shops/kanda-2/"),
("欧風カレー ボンディ 神保町本店","Bondy (Kanda Jimbocho)","Curry & local food",
 "The 1978 shop that started Jimbocho's whole European-curry style, and the first-ever Kanda Curry Grand Prix winner. Comes with two boiled potatoes and a lot of butter. Up in a second-floor bookshop building, 15 min from Akiba.",
 "東京都千代田区神田神保町2-3 神田古書センター2F","Roughly 11:00–22:00; queues at lunch",1,1,0,1,
 "https://kanda-curry.com/"),
]
FIELDS=("n","en","cat","theme","addr","hours","food","booze","shisha","pick","url")
def geocode(a):
    q=a.split(" ")[0]
    u="https://msearch.gsi.go.jp/address-search/AddressSearch?q="+urllib.parse.quote(q)
    with urllib.request.urlopen(u,timeout=20) as r: j=json.load(r)
    if not j: return None,None,q
    c=j[0]["geometry"]["coordinates"]; return round(c[1],6),round(c[0],6),q

d=json.load(open("data.json",encoding="utf-8"))
have={v["n"] for v in d}
added,failed=0,[]
for row in NEW:
    v=dict(zip(FIELDS,row))
    if v["n"] in have: print("dup:",v["n"]); continue
    lat,lng,q=geocode(v["addr"])
    if lat is None: failed.append(v["n"]); continue
    v["lat"],v["lng"],v["geoq"]=lat,lng,q; d.append(v); added+=1
    time.sleep(0.25)

# better addresses discovered this sweep
FIX={"マーメイド秋葉原":("東京都千代田区外神田4-4-7 MTビル9F","16:00–25:00"),
     "cafe & bar WANTED":None,
     "Fantasia Bell":("東京都千代田区内神田3-13-3 タチバナビル5F",None),
     "帝國迎賓館":("東京都千代田区外神田3-14-4 国際ビル302",None),
     "Cherie bell":("東京都千代田区外神田3-13-5 松井ビル3F",None),
     "Aimeechou":("東京都千代田区外神田1-8-6 渡辺ビル3F",None),
     "Love Selection":("東京都千代田区外神田3-8-7 一光ビル4F",None)}
for v in d:
    f=FIX.get(v["n"])
    if not f: continue
    a,h=f
    if a: v["addr"]=a
    if h: v["hours"]=h
json.dump(d,open("data.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(f"added {added}, total {len(d)}")
if failed: print("FAILED:",failed)
