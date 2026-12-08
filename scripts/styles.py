import json,re,sys
P='www/recettes.json'
R=json.load(open(P))
CR,FR,IT,AS,AM,ME,EX='Créole & Réunion','Française','Italienne','Asiatique & curry','Américaine & tex-mex','Méditerranée & Orient','Exotique'
rules=[
 (CR,r'rougail|cari-|chili-creole|a-la-creole|patate-reunionnais|riz-au-lait-de-coco|bananes-flambees|ti-punch|punch-coco|planteur|rhum|combava|letchi-vanille|goyavier|bibasse|banane-et-vanille|cafe-vanille|passion-citron-vert-et-baies|mangue-jose|ananas-victoria|lontan|coco-et-vanille|goyave-rose$|sirop-de-canne'),
 (AS,r'cantonais|porc-au-caramel|thai|yam-sapparod|sichuan|curry|curcuma|saumon-laque|effiloche'),
 (IT,r'spaghetti|torsades|lasagnes|risotto|gnocchi|panna-cotta|burrata|carpaccio|mozza|ricotta|pesto|jambon-cru|jambon-de-pays|tomates-sechees'),
 (AM,r'burrito|cookies|cheesecake|cesar|picanha|wrap-poulet|wrap-saumon|pancakes|cosmopolitan|sex-on-the-beach|moscow|steak-burrata'),
 (ME,r'gazpacho|feta|pasteque|pois-chiches|couscous|taboule|quinoa|feves|ratatouille|tian|soleil|basquaise|aubergine'),
 (EX,r'mangue|passion|ananas|letchi|goyave|coco|exotique|banane|smoothie|mojito|pina-colada|daiquiri'),
]
FRANCE=r'quiche|tarte|tatin|cake|crumble|gratin|puree|filet-mignon|paupiettes|steak|roti|magret|colin|parmentier|ravioles|blinis|croque|omelette|lentilles|carottes-rapees|concombres|endives|chevre|oeuf|pommes-de-terre|petits-pois|gateau|canneles|meringues|crepes|moelleux|clafoutis|madeleines|mousse|creme|petits-pots|riz-au-lait|fromage-blanc|compote|haricots-verts|betterave|chou-rouge|courgette|epinards|carottes|mais|patate-douce|peches|poireaux|fraise|framboise|citron|sorbet|veloute|champignons|asperges|legumes|abricot'
out={}
for r in R:
    i=r['id'];g=[]
    for tag,rx in rules:
        if re.search(rx,i): g.append(tag)
    if not g and re.search(FRANCE,i): g.append(FR)
    if r['c']=='Boissons' and not g: g.append(EX if 'smoothie' in i else CR if 'sirop' in i else '')
    OV={'tartare-de-tomates-facon-cheesecake-truite-fumee-et-chevre':[FR],'quiche-courgettes-feta-et-lardons':[FR,ME],'salade-de-lentilles-lardons-et-feta':[FR],'creme-brulee-a-la-vanille-bourbon':[FR],'pasteque-citron-vert-et-menthe':[EX],'smoothie-pasteque-fraise':[EX],'avocat-aux-crevettes-vinaigrette':[FR],'salade-saumon-avocat-et-melon-sauce-a-l-oeuf':[FR],'salade-melon-feta-a-la-menthe':[ME],'gazpacho-melon-concombre-abricots-rotis-au-romarin':[ME],'poulet-basquaise':[FR,ME],'pois-chiches-basquaise':[ME],'tian-provencal':[FR,ME],'ratatouille':[FR,ME]}
    if i in OV: g=OV[i]
    if r['c']=='Boissons' and (CR in g or r.get('s','').endswith('Rhums arrangés')): g=[CR]
    g=[x for x in g if x][:2]
    r['g']=g
    for x in g: out.setdefault(x,[]).append(r['t'])
    if not g: out.setdefault('AUCUN',[]).append(i)
json.dump(R,open(P,'w'),ensure_ascii=False,indent=0)
for k,v in out.items(): print('\n##',k,len(v),':',' | '.join(v))
