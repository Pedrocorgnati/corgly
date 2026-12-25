"""Builds layout/imagegen-manifest.yaml for the ebook (Codex CLI imagegen)."""
import textwrap

STYLE_R1 = (
    "Editorial digital gouache illustration for an adult language-learning book. "
    "Soft visible brushwork, gentle paper grain, warm late-afternoon light, muted desaturated palette: "
    "deep petrol blue (#192d34), teal (#17645d), terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. "
    "Everyday urban Brazil, realistic adult proportions, natural relaxed poses, calm friendly mood. "
    "Simple uncluttered background with clear empty areas where text labels will be added later. "
    "Same painterly style as the book cover reference."
)
STYLE_R2 = (
    "Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. "
    "Centered, three-quarter view, the object fills about 70% of the frame, transparent background, "
    "soft diffused studio light from the upper left, only a very soft contact shadow directly under the object, "
    "rounded friendly forms, matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), "
    "terracotta (#994938) and cream (#f6f3ed). Same visual style as the Corgly reference objects "
    "(presunto, borracha, janela, cadeira, rua, pão)."
)
NO_TEXT = (
    "Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, "
    "logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank."
)
NEG = (
    "Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, "
    "photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags."
)

CAST = {
    "lucia": "Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in a low bun, "
             "small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm expression",
    "thiago": "Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue polo shirt, "
              "grey trousers, relaxed friendly smile",
    "cida": "Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair, glasses on a chain, "
            "sage-green apron over a white blouse, kind and practical",
    "jorge": "Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap, "
             "striped short-sleeved button shirt, calm and polite",
}

E = []  # entries


def add(id_, file, reg, size, scene, alt, chars=(), overlay="", bank=None, refs=None):
    E.append(dict(id=id_, file=file, reg=reg, size=size, scene=scene, alt=alt,
                  chars=list(chars), overlay=overlay, bank=bank, refs=refs))


G = "assets/img/generated/"

# ---------- Character sheets (generate FIRST, approve, then use as references) ----------
for key, slug in [("lucia", "lucia"), ("thiago", "thiago"), ("cida", "dona-cida"), ("jorge", "seu-jorge")]:
    add(f"CAST-{slug}", G + f"cast-{slug}-sheet.png", "R1", "1536x1024",
        f"Character reference sheet of {CAST[key]}. Three full-body views side by side on a plain warm cream background: "
        "front view, three-quarter view, side view, neutral standing pose, same outfit in all three. "
        "Below them, three small head close-ups: neutral, smiling, puzzled.",
        f"Hoja de personaje: {CAST[key].split(',')[0]}.", chars=[key])

# ---------- Cover ----------
add("IMG00", G + "img00-portada.png", "R1", "1024x1536",
    "Book cover illustration, vertical. Inside a small Brazilian café at the end of the afternoon, seen from inside, "
    "Lucía and Thiago sit at a small round marble table by a large open window. Lucía, smiling, points with a pencil to a "
    "word she has just written in an open notebook (the notebook page is blank, the word will be added later); Thiago "
    "leans in, amused, as if he has just said it. Two small coffee cups on saucers, clean, no marks. Through the window, "
    "a quiet residential street with low pastel buildings, small balconies, a tree, and a bakery awning with a blank sign. "
    "Leave the top 38% of the image as calm, dark petrol-blue wall and window frame so the title can be placed there.",
    "Lucía y Thiago conversan en un café de Brasil; ella señala una palabra en su cuaderno.",
    chars=["lucia", "thiago"], overlay="Título, subtítulo, par «información → informação», «PADARIA» en el toldo, «avó / avô» en el cuaderno (todo en HTML/SVG).")

# ---------- Chapter openers (R1, 1536x1024) ----------
add("V0-01", G + "v0-01-apertura.png", "R1", "1536x1024",
    "Lucía walks along a small commercial street in a Brazilian neighbourhood in the morning and looks with pleased "
    "recognition at the shop fronts: a pharmacy with a green cross, a bakery with bread in the window, a small newsstand. "
    "Each shop has a blank sign board above it.",
    "Lucía pasea por una calle comercial de Brasil y reconoce los letreros de las tiendas.",
    chars=["lucia"], overlay="informação (información) · farmácia (farmacia) · padaria (panadería) · hoje (?)")
add("V1-01", G + "v1-01-apertura-avo-avo.png", "R1", "1536x1024",
    "A warm family lunch at a simple Brazilian apartment table. Lucía greets an elderly grandmother on the left "
    "(about 80, white hair in a short perm, floral blouse) and an elderly grandfather on the right (about 82, white "
    "moustache, beige cardigan). Plates of rice and beans on the table. Clear empty space above each grandparent's head.",
    "Lucía saluda a una abuela y a un abuelo en un almuerzo familiar.",
    chars=["lucia"], overlay="avó (abuela) sobre la abuela · avô (abuelo) sobre el abuelo")
add("V2-01", G + "v2-01-apertura-padaria.png", "R1", "1536x1024",
    "Morning in a small neighbourhood bakery (padaria). Dona Cida, behind a glass display counter full of round French "
    "bread rolls (pão francês), hands a paper bag of bread to Lucía, who smiles. Warm light, wooden shelves, blank price tags.",
    "Dona Cida le da una bolsa de pan a Lucía en una panadería.",
    chars=["cida", "lucia"], overlay="Bocadillo de Dona Cida: Bom dia! · rótulo: pão (pan)")
add("V3-01", G + "v3-01-apertura-lanchonete.png", "R1", "1536x1024",
    "Lunchtime at a simple Brazilian snack bar (lanchonete) with a counter and stools. Lucía orders at the counter; Thiago, "
    "next to her, smiles amused. On the counter: a ham and cheese sandwich on a plate and a plain glass of water. "
    "Blank menu board on the wall.",
    "Lucía pide un sándwich en una lanchonete; Thiago sonríe a su lado.",
    chars=["lucia", "thiago"], overlay="Bocadillo de Lucía: Tem sanduíche de presunto?")
add("V4-01", G + "v4-01-apertura-janela.png", "R1", "1536x1024",
    "Inside a simple apartment: Lucía leans on an open wooden window and looks down at a quiet tree-lined residential "
    "street; next to her stands a wooden chair. The window, the chair and the street are clearly visible and separated.",
    "Lucía mira la calle desde una ventana abierta; a su lado hay una silla.",
    chars=["lucia"], overlay="janela (ventana) · cadeira (silla) · rua (calle)")
add("V5-01", G + "v5-01-apertura-aeroporto.png", "R1", "1536x1024",
    "Arrivals hall of a medium-size Brazilian airport. Lucía, pulling a suitcase, talks on her mobile phone and smiles, "
    "as if promising to call. Blank information boards in the background.",
    "Lucía llega al aeropuerto con su maleta y habla por teléfono.",
    chars=["lucia"], overlay="Bocadillo (voz de Thiago al teléfono): Quando você chegar, me liga.")
add("V6-01", G + "v6-01-apertura-cafe.png", "R1", "1536x1024",
    "Bakery counter in the morning. Thiago, leaning on the counter, asks for a coffee with a friendly gesture; Dona Cida "
    "pours a small black coffee (cafezinho) into a small cup on a saucer.",
    "Thiago pide un café en la barra; Dona Cida se lo sirve.",
    chars=["thiago", "cida"], overlay="Bocadillo de Thiago: Me dá um café?")
add("V7-01", G + "v7-01-apertura-trampas.png", "R1", "1536x1024",
    "Lucía stands at the open door of a neighbourhood bakery, one hand on her chin, hesitating as if checking a sentence "
    "in her head before speaking. Morning street behind her.",
    "Lucía duda en la puerta de la panadería antes de hablar.",
    chars=["lucia"], overlay="✗ Vou a comprar pão (terracota) · ✓ Vou comprar pão (teal)")
add("V7-02", G + "v7-02-apertura-verbos.png", "R1", "1536x1024",
    "Street corner in a Brazilian neighbourhood. Lucía holds a simple folded paper map (blank, no text), thinking; Thiago "
    "points to a bank building further down the street.",
    "Lucía consulta un mapa y Thiago le señala dónde queda el banco.",
    chars=["lucia", "thiago"], overlay="O banco fica perto. · O banco é perto. · Estou perdida!")
add("V8-01", G + "v8-01-apertura-ponto.png", "R1", "1536x1024",
    "A city bus stop with a simple shelter. Seu Jorge sits on the bench; Lucía, standing, asks him something politely, "
    "slightly bowing her head. A city bus approaches in the distance with a blank destination sign.",
    "Lucía le pregunta algo con respeto a Seu Jorge en una parada de autobús.",
    chars=["lucia", "jorge"], overlay="Bocadillo de Lucía: O senhor sabe onde fica a estação?")
add("V9-01", G + "v9-01-apertura-plan.png", "R1", "1536x1024",
    "Lucía studies at a small home desk in the evening: an open notebook, a small stack of paper flashcards, headphones, "
    "a cup of coffee, a desk lamp; on the wall a calendar with an empty grid of squares.",
    "Lucía estudia en su escritorio con cuaderno, tarjetas y auriculares.",
    chars=["lucia"], overlay="(sin texto; la cuadrícula del calendario puede llevar marcas ✓ en SVG)")

# ---------- Chapter 0 ----------
add("V0-03", G + "v0-03-noche-ciudad.png", "R1", "1536x1024",
    "A quiet Brazilian city street at night: the moon appears between apartment buildings, warm street lights, a small "
    "restaurant with a few people eating at outdoor tables, nobody looking at the viewer.",
    "Una calle de ciudad de noche: la luna entre los edificios y gente comiendo en un restaurante.",
    overlay="Solo en Soluciones: prédios · lua · ruas · comida")
for i, (slug, pose, alt) in enumerate([
    ("nao-entendi", "puzzled, eyebrows raised, one hand slightly open", "Lucía no entendió."),
    ("repetir", "politely asking to repeat, one hand cupped behind her ear", "Lucía pide que le repitan."),
    ("devagar", "asking to speak more slowly, both palms down making a calm-down gesture", "Lucía pide que hablen más despacio."),
    ("banheiro", "looking around for something, slightly urgent but polite", "Lucía busca el baño."),
    ("ajuda", "asking for help, open hands, hopeful", "Lucía pide ayuda."),
    ("obrigada", "thanking someone, hand on chest, warm smile", "Lucía da las gracias."),
]):
    add(f"V0-04{'abcdef'[i]}", G + f"v0-04-lucia-{slug}.png", "R1", "1024x1024",
        f"Head-and-shoulders portrait of Lucía on a plain warm cream background, {pose}.", alt, chars=["lucia"],
        overlay="Frase correspondiente en el bocadillo (HTML).")

# ---------- Chapter 1 ----------
add("V1-04a", G + "v1-04-avo.png", "R1", "1024x1024",
    "Head-and-shoulders portrait of an elderly Brazilian grandmother (about 80, white hair in a short perm, floral blouse), "
    "same person as in the chapter 1 opener, plain cream background.", "Una abuela: avó.")
add("V1-04b", G + "v1-04-avo-circunflejo.png", "R1", "1024x1024",
    "Head-and-shoulders portrait of an elderly Brazilian grandfather (about 82, white moustache, beige cardigan), "
    "same person as in the chapter 1 opener, plain cream background.", "Un abuelo: avô.")
add("V1-04c", G + "v1-04-olho-verbo.png", "R1", "1024x1024",
    "Lucía looks attentively out of an open window at the street view, clearly in the act of looking; simple background.",
    "Lucía mira por la ventana: olho (yo miro).", chars=["lucia"])

# ---------- Chapter 2 ----------
add("V2-06", G + "v2-06-garganta.png", "R1", "1024x1024",
    "Lucía, eyes closed and concentrating, lightly touches the front of her throat with her fingertips while pronouncing "
    "a word, plain cream background. Leave empty space beside her mouth for small vibration marks added later.",
    "Lucía se toca la garganta para sentir la vibración de la z.", chars=["lucia"], overlay="Ondas de vibración en SVG; casa [ˈkaza]")
for slug, who, alt in [("tia", "a Brazilian woman about 45, friendly aunt, short curly hair, colourful blouse", "Una tía: tia."),
                       ("filho", "a Brazilian boy about 8 years old, smiling, school T-shirt without logos", "Un niño: filho (hijo)."),
                       ("mulher", "a Brazilian adult woman about 40, red dress, confident smile", "Una mujer de rojo: mulher.")]:
    add(f"V2-09-{slug}", G + f"v2-09-{slug}.png", "R1", "1024x1024",
        f"Head-and-shoulders portrait of {who}, plain warm cream background.", alt)

# ---------- Chapter 3 ----------
for slug, desc, alt in [
    ("gravida", "a smiling pregnant woman about 30, one hand on her belly, simple dress", "Una mujer embarazada: grávida."),
    ("ruivo", "a man about 30 with clearly red hair and a short red beard, green T-shirt", "Un hombre pelirrojo: ruivo."),
    ("pegar-escola", "a father picking up his young daughter at a school gate, holding her hand, she carries a backpack",
     "Un padre recoge a su hija en la escuela: pegar."),
    ("acordar", "a person waking up in bed, stretching, an alarm clock ringing on the bedside table, morning light",
     "Una persona se despierta: acordar."),
    ("brincar", "two children playing with a ball in a small backyard with a tree", "Dos niños juegan: brincar."),
]:
    add(f"V3-04-{slug}", G + f"v3-04-{slug}.png", "R1", "1024x1024",
        f"{desc[0].upper() + desc[1:]}, plain or very simple background.", alt)
for strip, panels in {
    "lanchonete": [
        ("Lucía at the counter of a lanchonete asks something; a young attendant (about 25, cap, apron) listens.", "Lucía pregunta en la barra."),
        ("The attendant gestures towards a block of cheese, offering it; Lucía nods.", "El dependiente ofrece queso."),
        ("The attendant places a ham and cheese sandwich and a glass of water in front of Lucía.", "Le sirven el sándwich y el agua."),
    ],
    "papelaria": [
        ("Lucía at the counter of a small stationery shop asks the clerk (woman about 50, cardigan) for something.", "Lucía pregunta en la papelería."),
        ("The clerk nods and reaches into a drawer.", "La dependienta asiente."),
        ("The clerk hands Lucía a small pink eraser.", "Le entrega una goma de borrar."),
    ],
    "oficina": [
        ("At a small car repair workshop, Seu Jorge (with a work apron over his usual striped shirt) stands next to a small car with the hood open; Lucía arrives.", "Lucía llega al taller."),
        ("Lucía asks a question with a worried face; Seu Jorge listens, wrench in hand.", "Lucía pregunta si va a tardar."),
        ("Seu Jorge raises one finger and smiles reassuringly.", "Seu Jorge levanta un dedo: un día."),
    ],
}.items():
    for n, (desc, alt) in enumerate(panels, 1):
        chars = ["lucia"] + (["jorge"] if strip == "oficina" else [])
        add(f"V3-06-{strip}-{n}", G + f"v3-06-{strip}-{n}.png", "R1", "1024x1024",
            f"Comic panel {n} of 3, same setting and same characters in every panel. {desc} Leave empty space at the top "
            "of the panel for speech bubbles.", alt, chars=chars, overlay="Bocadillos con el diálogo del capítulo 3.")

# ---------- Chapter 4 ----------
add("V4-04a", G + "v4-04-cade.png", "R1", "1024x1024",
    "Thiago searches anxiously inside his backpack on a table, looking for something he expected to find.",
    "Thiago busca algo en su mochila: Cadê meu celular?", chars=["thiago"], overlay="Cadê meu celular?")
add("V4-04b", G + "v4-04-onde-fica.png", "R1", "1024x1024",
    "Lucía on a street looks at a map on her mobile phone (blank screen) to find a place.",
    "Lucía busca un lugar en el mapa: Onde fica o banco?", chars=["lucia"], overlay="Onde fica o banco?")
add("V4-06a", G + "v4-06-a-gente.png", "R1", "1024x1024",
    "Lucía, Thiago and two friends at a café table, all pointing to themselves with a laugh, a small group that means 'us'.",
    "Un grupo de amigos se señala a sí mismo: a gente (nosotros).", chars=["lucia", "thiago"], overlay="a gente = nosotros")
add("V4-06b", G + "v4-06-as-pessoas.png", "R1", "1024x1024",
    "A diverse crowd of people walking through a city square, seen from a slight distance, nobody in particular.",
    "Mucha gente en una plaza: as pessoas (la gente).", overlay="as pessoas = la gente")

# ---------- Chapter 5 ----------
add("V5-03a", G + "v5-03-habito.png", "R1", "1024x1024",
    "Rainy day: Lucía at home on the sofa with a cup of tea and a blanket, rain on the window; a wall calendar with "
    "several days marked with small blank rain-drop stickers (no numbers).",
    "Hábito: cuando llueve, Lucía se queda en casa.", chars=["lucia"], overlay="Se chove, eu fico em casa.")
add("V5-03b", G + "v5-03-amanha.png", "R1", "1024x1024",
    "Lucía watches a weather forecast on TV; the screen shows only a simple grey rain-cloud symbol (no text, no numbers); "
    "she looks thoughtful, planning tomorrow.",
    "Plan: si mañana llueve, Lucía se quedará en casa.", chars=["lucia"], overlay="Se chover amanhã, eu fico em casa.")
for n, (desc, alt) in enumerate([
    ("Lucía at an apartment door with two suitcases asks Thiago for help.", "Lucía pide ayuda con las maletas."),
    ("Thiago carries both suitcases up the stairs, smiling.", "Thiago lleva las maletas."),
    ("Both finish, Thiago points towards the street, suggesting lunch.", "Terminan y proponen ir a almorzar."),
    ("Lucía and Thiago walk towards the busy city centre.", "Caminan hacia el centro."),
], 1):
    add(f"V5-06-{n}", G + f"v5-06-malas-{n}.png", "R1", "1024x1024",
        f"Comic panel {n} of 4, same setting and characters in every panel. {desc} Leave empty space at the top for speech bubbles.",
        alt, chars=["lucia", "thiago"], overlay="Diálogo A/B del capítulo 5 con Lucía y Thiago.")

# ---------- Chapter 6 ----------
add("V6-03-1", G + "v6-03-pao-1.png", "R1", "1024x1024",
    "Comic panel 1 of 2: in a home kitchen, Thiago asks Lucía a question while setting the table.",
    "Thiago pregunta si compró el pan.", chars=["thiago", "lucia"], overlay="Você comprou o pão?")
add("V6-03-2", G + "v6-03-pao-2.png", "R1", "1024x1024",
    "Comic panel 2 of 2, same kitchen: Lucía smiles and holds up a paper bag full of bread rolls.",
    "Lucía muestra la bolsa de pan.", chars=["thiago", "lucia"], overlay="Comprei.")
add("V6-05", G + "v6-05-presente.png", "R1", "1024x1024",
    "Thiago hands a small wrapped gift box (plain paper, ribbon) to Lucía, who looks pleasantly surprised.",
    "Thiago le da un regalo a Lucía.", chars=["thiago", "lucia"], overlay="Comprei um presente pra você.")

# ---------- Chapter 7 ----------
add("V7-06a", G + "v7-06-mercado.png", "R1", "1024x1024",
    "A residential street with a small neighbourhood grocery market (blank sign), fruit boxes at the entrance.",
    "Hay un mercado cerca: Tem um mercado perto.", overlay="Tem um mercado perto.")
add("V7-06b", G + "v7-06-carro.png", "R1", "1024x1024",
    "Lucía proudly holds up a car key next to her small compact car parked on a street.",
    "Lucía tiene un carro: Eu tenho um carro.", chars=["lucia"], overlay="Eu tenho um carro.")
add("V7-08", G + "v7-08-assistir.png", "R1", "1024x1024",
    "Lucía and Thiago watch a film on a sofa with a bowl of popcorn; the TV screen shows only a soft abstract landscape.",
    "Lucía y Thiago ven una película: assistir.", chars=["lucia", "thiago"], overlay="Assisti o filme.")

# ---------- Chapter 8 strips ----------
strips8 = {
    "ayuda": (["lucia", "jorge"], [
        ("On a city sidewalk Lucía approaches Seu Jorge and asks for directions politely.", "Lucía pregunta por la estación."),
        ("Seu Jorge points straight ahead and then to the right with his arm.", "Seu Jorge señala el camino."),
        ("Lucía thanks him with a smile, Seu Jorge tips his cap.", "Lucía da las gracias.")]),
    "comida": (["lucia", "cida"], [
        ("At the bakery counter Lucía orders; Dona Cida listens.", "Lucía pide un sándwich y agua."),
        ("Dona Cida shows a block of cheese, asking.", "Dona Cida ofrece queso."),
        ("Lucía pays with a card at a small machine (blank screen); Dona Cida hands over the food.", "Lucía paga y recibe la comida.")]),
    "colega": (["lucia", "thiago"], [
        ("In a bright office, Lucía and Thiago greet each other.", "Lucía y Thiago se saludan."),
        ("Thiago suggests a time, showing a wall clock (no numbers).", "Thiago propone una hora."),
        ("Both wave goodbye at the end of the day.", "Se despiden hasta mañana.")]),
    "negativa": (["lucia", "thiago"], [
        ("Thiago, enthusiastic, invites Lucía to a party, holding his phone (blank screen).", "Thiago invita a Lucía a una fiesta."),
        ("Lucía apologises with a kind face, hand on chest.", "Lucía dice que no puede."),
        ("Both smile; Thiago gives a thumbs-up, no hard feelings.", "Quedan para otra vez.")]),
}
for strip, (chars, panels) in strips8.items():
    for n, (desc, alt) in enumerate(panels, 1):
        add(f"V8-05-{strip}-{n}", G + f"v8-05-{strip}-{n}.png", "R1", "1024x1024",
            f"Comic panel {n} of 3, same setting and characters in every panel. {desc} Leave empty space at the top for speech bubbles.",
            alt, chars=chars, overlay="Bocadillos con el intercambio correspondiente del capítulo 8.")

# ---------- R2 objects (search the Corgly bank first) ----------
B = "assets/img/objetos/"
objs = [
    ("copo-agua", "a plain clear drinking glass full of water", "Un vaso de agua (sede: sed; copo: vaso).", ["copo", "agua", "água"]),
    ("predio-escritorio", "a small modern office building with a few floors", "Un edificio de oficinas (sede de empresa).", ["predio", "prédio", "escritorio"]),
    ("olho", "a single friendly stylised human eye, like a soft toy, with eyelashes", "Un ojo: olho.", ["olho"]),
    ("carro-novo", "a small shiny brand-new compact car", "Un carro nuevo: novo.", ["carro"]),
    ("casa-nova", "a small new house with a fresh coat of paint", "Una casa nueva: nova.", ["casa"]),
    ("porco", "one pink pig standing", "Un cerdo: porco.", ["porco"]),
    ("porcos", "three pink pigs standing together", "Tres cerdos: porcos.", ["porcos", "porco"]),
    ("novelo-la", "a ball of soft wool yarn with knitting needles", "Un ovillo de lana: lã.", ["la", "lã", "novelo"]),
    ("mao-apontando", "a hand pointing far away into the distance", "Una mano que señala lejos: lá.", ["mao", "mão", "apontar"]),
    ("etiqueta-preco", "a blank price tag hanging on a string", "Una etiqueta de precio: caro.", ["preco", "preço", "etiqueta"]),
    ("doce", "a single wrapped soft caramel candy", "Un caramelo: doce.", ["doce", "bala"]),
    ("relogio-12", "a round wall clock with a plain face and no numbers, both hands pointing straight up", "Un reloj que marca las doce: doze.", ["relogio", "relógio"]),
    ("banho", "a small bathtub with soap bubbles and a rubber duck", "Una bañera: banho.", ["banho", "banheira"]),
    ("pneu", "a single car tyre", "Un neumático: pneu.", ["pneu"]),
    ("cidade", "a small cluster of city buildings on a round base", "Una ciudad: cidade.", ["cidade"]),
    ("calendario-hoje", "a tear-off daily calendar with a blank page", "Un calendario: hoje.", ["calendario", "calendário", "hoje"]),
    ("chuva", "a soft grey rain cloud with falling drops", "Una nube con lluvia: chuva.", ["chuva"]),
    ("xicara", "a coffee cup with saucer, filled with black coffee", "Una taza de café: xícara.", ["xicara", "xícara"]),
    ("taca", "a stemmed wine glass with red wine", "Una copa de vino: taça.", ["taca", "taça"]),
    ("polvo", "a friendly purple octopus", "Un pulpo: polvo.", ["polvo"]),
    ("cachorro-adulto", "an adult medium-sized mixed-breed dog sitting, caramel fur, clearly an adult and not a puppy", "Un perro adulto: cachorro.", ["cachorro", "cao", "cão"]),
    ("rato", "a small grey mouse (the animal) sitting on its hind legs", "Un ratón (el animal): rato.", ["rato"]),
    ("oficina", "a small car on a hydraulic lift with a red toolbox and a wrench beside it", "Un taller mecánico: oficina.", ["oficina"]),
    ("leite", "a glass of milk next to a plain unlabelled milk carton", "Leche: o leite.", ["leite"]),
    ("mala", "a travel suitcase with wheels", "Una maleta: a viagem.", ["mala", "viagem"]),
    ("arvore", "a round leafy tree", "Un árbol: a árvore.", ["arvore", "árvore"]),
    ("nariz", "a cute stylised face in profile with the nose gently highlighted in terracotta", "Una cara de perfil con la nariz destacada: o nariz.", ["nariz"]),
    ("sal", "a glass salt shaker", "Un salero: o sal.", ["sal"]),
    ("chave", "a single house key", "Una llave: chave.", ["chave"]),
    ("cafezinho", "a tiny espresso cup on a saucer with a small spoon", "Un cafecito: cafezinho.", ["cafezinho", "cafe", "café"]),
    ("despertador", "a classic twin-bell alarm clock with no numbers on the face", "Un despertador: acordar.", ["despertador"]),
    ("tv", "a flat television on a low stand showing a soft abstract landscape", "Un televisor: assistir.", ["tv", "televisao", "televisão"]),
]
for slug, desc, alt, kw in objs:
    add(f"OBJ-{slug}", B + f"{slug}.png", "R2", "1024x1024", f"The object: {desc}.", alt, bank=kw)
# Corgly objects already used: reuse, never regenerate
for slug in ["presunto", "borracha", "janela", "cadeira", "rua", "pao", "ponte"]:
    add(f"OBJ-{slug}", B + f"{slug}.png", "R2", "1024x1024", "REUSE FROM CORGLY BANK — do not generate.",
        f"Objeto del banco Corgly: {slug}.", bank=[slug, slug.replace('pao', 'pão')])


def prompt_for(e):
    if e["scene"].startswith("REUSE"):
        return None
    parts = [STYLE_R1 if e["reg"] == "R1" else STYLE_R2]
    if e["chars"] and not e["id"].startswith("CAST"):
        parts.append("Characters (keep exactly this appearance): " + "; ".join(CAST[c] for c in e["chars"]) + ".")
    parts.append(e["scene"])
    parts.append(NO_TEXT)
    parts.append(NEG)
    return " ".join(parts)


def yq(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


lines = ["# imagegen-manifest.yaml — gerado a partir do prompt mestre v3. Status inicial: pending.",
         "# R1 = cenas (sem fundo transparente); R2 = objetos (fundo transparente; procurar primeiro no banco Corgly).",
         "version: 3", "style_refs:",
         "  R1: [assets/img/img00-portada-original.png, assets/img/generated/cast-lucia-sheet.png, assets/img/generated/cast-thiago-sheet.png]",
         "  R2: [../corgly-desktop/public/presunto.png, ../corgly-desktop/public/borracha.png, ../corgly-desktop/public/cadeira.png]",
         "images:"]
for e in E:
    p = prompt_for(e)
    lines.append(f"  - id: {e['id']}")
    lines.append(f"    file: {e['file']}")
    lines.append(f"    register: {e['reg']}")
    lines.append(f"    size: {e['size']}")
    lines.append(f"    background: {'transparent' if e['reg'] == 'R2' else 'opaque'}")
    if e["bank"]:
        lines.append(f"    bank_first: true")
        lines.append(f"    bank_keywords: [{', '.join(e['bank'])}]")
    if e["chars"]:
        lines.append(f"    characters: [{', '.join(e['chars'])}]")
    lines.append(f"    alt_es: {yq(e['alt'])}")
    if e["overlay"]:
        lines.append(f"    overlay_html: {yq(e['overlay'])}")
    if p:
        lines.append("    prompt: >-")
        for w in textwrap.wrap(p, 110):
            lines.append("      " + w)
    else:
        lines.append("    prompt: null   # reutilizar do banco")
    lines.append("    status: pending")
open("imagegen-manifest.yaml", "w").write("\n".join(lines) + "\n")
print(len(E), "entries;", sum(1 for e in E if prompt_for(e)), "with prompts")
