# -*- coding: utf-8 -*-
import json
R={
"アニソンバー ギルド 秋葉原店":"Half concept cafe, half karaoke box: costumed staff sit with you and sing along rather than leaving you to it, so it never has the dead-air problem of a normal karaoke room. The easiest door to walk through if you want to actually sing.",
"アニソンDJ BAR あるけみすと":"A small, bright DJ bar playing current anisong and Vocaloid rather than the nostalgic canon — younger crowd, standing room, none of the intimidation of a proper club.",
"アニソンDJ-club 雷神":"A genuine three-floor club rather than a bar, running 40+ anime and subculture DJ events a month, each with its own crowd and dress code. Check what night you're walking into.",
"アニソンカフェ すた～ず@AKIBA":"Costumed staff break off between drinks to perform — song, dance, comedy bits — so the room keeps turning into a tiny stage show and back again. Late night.",
"アニソンカラオケバー&ダイニング ロンドベル":"Fitted out as an underground secret base, all low ceiling and military-command staging, and unusually for an anisong bar there is a real kitchen behind it.",
"アニソンバー もふる 秋葉原店":"Built for people who want anisong playing but do not want to be handed a microphone: cast in ordinary clothes, low lighting, conversation-level volume, no performance expected of you.",
"eXeField Akiba":"A proper esports arena inside Akihabara UDX — tiered seating, big screens, and a cafe you can drink in while a tournament runs in front of you. Play area bookable by the hour.",
"TCG/BOARD GAME Cafe & Bar FUN":"A dim bar lined with board games and card boxes where the bartender will improvise you a cocktail based on a trading card you hand over — colour, flavour and all. 1 min from Okachimachi.",
"GAME BAR A-Button":"A small dark barcade run on quality over quantity, with a regular crowd who will actually take you on rather than ignore you. Consoles old and new. Closes irregularly, so check the X account.",
"C.STAND 秋葉原店":"An eighth-floor room with city windows, sofas and very late hours — more lounge than den, and cheap enough to sit in for hours. Full food menu, open to 5am.",
"Shisha Bar まどい 秋葉原":"A small bar-format shisha room: counter seating, bartender-style service, closer to a drinking spot than a lounge to sink into.",
"AKIBA Smokers":"A plain neighbourhood shisha lounge on the quieter Suehirocho side, away from the Electric Town crowds.",
"Bunny Palace":"Bunny-costume concept cafe that also does shisha, tucked in an upper floor off Kanda Sakumacho.",
"Love Selection":"A big, bright, classic maid room with a large cast rotating through, so it stays busy and easy to get into on a night when the small shops are full.",
"RoyalDrop":"Royal-court theme in a room that is genuinely new — clean paint, new fittings, none of the worn edges most Akiba concafes have.",
"Classy Princess":"Princess-court theme on an upper floor, open until 1am.",
"みるくめいど":"A straight, unfussy maid room with none of the high-concept staging of its neighbours. Open year-round to 1am.",
"EMPEROR":"Male-cast concept bar staged as an imperial court, on the same block as several of the women-cast rooms.",
"minette":"Deliberately small and quiet, built around conversation rather than performance — no shouting, no chants, no stage bits. The one to pick when a loud concafe is the last thing you want.",
"The Premium Maid Cafe Akihabara":"The maid format done as a lounge instead of a party: proper table service, cocktails, low light, and none of the chanting or call-and-response. For the concept without the cheerleading.",
"アキバ絶対領域":"Isekai framing — the cast play cats reincarnated in girl form to repay a human kindness — and unusually it sits at street level with a visible shopfront rather than up a lift, which makes it far and away the easiest door in Akiba to try cold. English menu.",
}
d=json.load(open('data.json',encoding='utf-8'));n=0
for v in d:
    if v['n'] in R: v['theme']=R[v['n']];n+=1
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(f"pass 2: rewrote {n}/{len(R)}")
