# -*- coding: utf-8 -*-
"""
Vordefinierte virale TikTok-Rezepte mit vollständigem roten Faden,
präzisen Mengenangaben, Alternativen und Koch-Modus-Schritten.
"""

PRESET_RECIPES = [
    {
        "id": "baked-feta-pasta",
        "title": "Viral Baked Feta Pasta (Der TikTok-Klassiker)",
        "creator": "@feelgoodfoodie",
        "tiktokUrl": "https://www.tiktok.com/@feelgoodfoodie/video/6923456789012345678",
        "thumbnail": "https://images.unsplash.com/photo-1621996346565-e3d5d6281691?auto=format&fit=crop&w=800&q=80",
        "description": "Das wohl berühmteste TikTok-Rezept der Welt! Saftige Kirschtomaten und ein ganzer Block cremiger Feta werden im Ofen geröstet und mit frischem Knoblauch, Basilikum und Pasta zu einer himmlischen Sauce verschmolzen.",
        "difficulty": "Einfach",
        "prepTime": "10 Min.",
        "cookTime": "35 Min.",
        "totalTime": "45 Min.",
        "servings": 4,
        "tags": ["Pasta", "Vegetarisch", "Ofengericht", "Viral Hit", "One-Pot"],
        "nutrition": {
            "calories": "580 kcal",
            "protein": "19 g",
            "carbs": "68 g",
            "fat": "26 g"
        },
        "tiktokAnalysisHighlights": [
            "👁️ Video-Analyse: Feta wurde in der Mitte platziert, Tomaten rundherum eng aneinander.",
            "👂 Audio-Transkription: 'Spart nicht am Olivenöl und hebt unbedingt 1 Kelle Nudelwasser auf!'",
            "📝 Caption & Bio: 'Original Finnish Uunifetapasta - 200°C Ober-/Unterhitze für 35 Min.'"
        ],
        "ingredients": [
            {
                "id": "feta",
                "name": "Feta (Schafskäse)",
                "amount": 200,
                "unit": "g",
                "category": "Käse & Milchprodukte",
                "notes": "1 ganzer Block (echter Schafsfeta schmilzt am cremigsten)"
            },
            {
                "id": "tomatoes",
                "name": "Kirschtomaten (Cherrytomaten)",
                "amount": 500,
                "unit": "g",
                "category": "Gemüse",
                "notes": "süß und reif"
            },
            {
                "id": "garlic",
                "name": "Knoblauchzehen",
                "amount": 3,
                "unit": "Zehen",
                "category": "Gemüse",
                "notes": "fein gehackt oder ganz mitgebacken"
            },
            {
                "id": "olive_oil",
                "name": "Natives Olivenöl extra",
                "amount": 60,
                "unit": "ml",
                "category": "Öle & Gewürze",
                "notes": "ca. 4-5 EL"
            },
            {
                "id": "pasta",
                "name": "Pasta (z. B. Rigatoni, Penne oder Cavatappi)",
                "amount": 350,
                "unit": "g",
                "category": "Pasta & Getreide",
                "notes": "Rillige Pasta nimmt die Sauce perfekt auf"
            },
            {
                "id": "chili_flakes",
                "name": "Chiliflocken",
                "amount": 0.5,
                "unit": "TL",
                "category": "Öle & Gewürze",
                "notes": "optional für angenehme Schärfe"
            },
            {
                "id": "basil",
                "name": "Frisches Basilikum",
                "amount": 1,
                "unit": "Handvoll",
                "category": "Kräuter",
                "notes": "frisch gezupft"
            },
            {
                "id": "salt_pepper",
                "name": "Meersalz & frisch gemahlener Pfeffer",
                "amount": 1,
                "unit": "Prise",
                "category": "Öle & Gewürze",
                "notes": "nach Geschmack"
            }
        ],
        "steps": [
            {
                "stepNumber": 1,
                "title": "Ofen vorheizen & Form vorbereiten",
                "durationMinutes": 5,
                "timerSeconds": 0,
                "category": "Vorbereitung",
                "instruction": "Den Backofen auf 200°C Ober-/Unterhitze (oder 180°C Umluft) vorheizen. Eine ausreichend große Auflaufform bereitstellen.",
                "visualCues": "Ofenanzeige 200°C, mittelgroße Keramikform",
                "chefTips": "Umluft macht den Feta an der Oberfläche schön goldbraun.",
                "isKeyStep": False
            },
            {
                "stepNumber": 2,
                "title": "Feta & Tomaten schichten",
                "durationMinutes": 5,
                "timerSeconds": 0,
                "category": "Vorbereitung",
                "instruction": "Den Feta-Block genau in die Mitte der Auflaufform legen. Die Kirschtomaten rundherum verteilen. Den gehackten Knoblauch über die Tomaten geben.",
                "visualCues": "Feta in der Mitte, bunte Kirschtomaten ringsherum",
                "chefTips": "Die Tomaten nicht anstechen – sie platzen im Ofen saftig auf!",
                "isKeyStep": True
            },
            {
                "stepNumber": 3,
                "title": "Mit Olivenöl & Gewürzen marinieren",
                "durationMinutes": 2,
                "timerSeconds": 0,
                "category": "Zubereitung",
                "instruction": "Alles großzügig mit dem Olivenöl beträufeln. Mit Chiliflocken, Salz und frisch gemahlenem Pfeffer würzen. Die Tomaten kurz im Öl wenden.",
                "visualCues": "Glänzender Ölfilm über dem Feta und den Tomaten",
                "chefTips": "Am Olivenöl nicht sparen, es bildet mit dem Käse die Emulsion für die Sauce.",
                "isKeyStep": False
            },
            {
                "stepNumber": 4,
                "title": "Im Ofen backen",
                "durationMinutes": 35,
                "timerSeconds": 2100,
                "category": "Backen",
                "instruction": "Die Auflaufform auf mittlerer Schiene für ca. 30 bis 35 Minuten backen, bis die Tomaten geplatzt sind und der Feta an den Rändern leicht gebräunt ist.",
                "visualCues": "Blubbernder Käse, leicht karamellisierte Tomatenhaut",
                "chefTips": "In den letzten 3 Minuten optional kurz die Grillfunktion einschalten.",
                "isKeyStep": True
            },
            {
                "stepNumber": 5,
                "title": "Pasta kochen & Nudelwasser sichern",
                "durationMinutes": 10,
                "timerSeconds": 600,
                "category": "Kochen",
                "instruction": "Während der Feta bäckt, reichlich Salzwasser zum Kochen bringen. Die Pasta nach Packungsanleitung al dente kochen. Vor dem Abgießen eine Tasse (ca. 100 ml) stärkehaltiges Nudelwasser abschöpfen!",
                "visualCues": "Kochendes Nudelwasser, Al dente Nudeln",
                "chefTips": "⭐ Lebenswichtig für TikTok-Pasta: Das Nudelwasser macht die Sauce samtig!",
                "isKeyStep": True
            },
            {
                "stepNumber": 6,
                "title": "Cremige Sauce rühren & Pasta unterheben",
                "durationMinutes": 3,
                "timerSeconds": 0,
                "category": "Finish & Servieren",
                "instruction": "Die Form aus dem Ofen nehmen. Den heißen Feta und die geplatzten Tomaten mit einer Gabel oder einem Löffel sofort zu einer homogenen, cremigen Sauce zerdrücken. Nach Bedarf etwas Nudelwasser einrühren.",
                "visualCues": "Reichhaltige, rosa-cremige Sauce entsteht",
                "chefTips": "Erst probieren, dann ggf. mit Salz/Pfeffer nachjustieren.",
                "isKeyStep": True
            },
            {
                "stepNumber": 7,
                "title": "Pasta & Basilikum untermengen",
                "durationMinutes": 2,
                "timerSeconds": 0,
                "category": "Finish & Servieren",
                "instruction": "Die abgegossene Pasta und das frisch gezupfte Basilikum in die Auflaufform geben. Alles gründlich vermengen, bis jede Nudel mit Sauce überzogen ist. Sofort heiß servieren!",
                "visualCues": "Glänzende Pasta mit frischem grünem Basilikum",
                "chefTips": "Mit etwas extra frisch gemahlenem Pfeffer und Olivenöl toppen.",
                "isKeyStep": False
            }
        ],
        "dietaryAlternatives": {
            "vegan": "Feta durch einen veganen Block auf Kokosöl-/Mandelbasis (z. B. Simply V Grillkäse oder Violife Greek White) ersetzen. Backzeit auf 25 Min. reduzieren.",
            "glutenFree": "Glutenfreie Penne oder Mais-/Kichererbsennudeln verwenden.",
            "lactoseFree": "Echter Schafskäse/Ziegenkäse ist von Natur aus laktosearm, oder zertifizierten laktosefreien Feta nutzen.",
            "pantry": "Keine Kirschtomaten da? Gehackte Dosentomaten (San Marzano) mit 1 TL Zucker und getrocknetem Oregano funktionieren ebenfalls erstaunlich gut!",
            "lowCarb": "Pasta durch Zucchini-Nudeln (Zoodles) oder gebratenen Blumenkohlreis ersetzen."
        },
        "chefPitfalls": [
            "⚠️ Fehler: Zu wenig Olivenöl genommen -> Sauce wird trocken statt samtig-cremig.",
            "⚠️ Fehler: Nudelwasser weggeschüttet -> Nudelwasser ist der Emulgator, der Fett und Wasser bindet.",
            "⚠️ Fehler: Mager-Feta verwendet -> Magerer Käse schmilzt körnig statt cremig. Unbedingt Vollfettstufe wählen."
        ]
    },
    {
        "id": "chili-garlic-ramen",
        "title": "10-Minuten TikTok Chili Garlic Oil Ramen",
        "creator": "@kristeacafe",
        "tiktokUrl": "https://www.tiktok.com/@kristeacafe/video/6987654321098765432",
        "thumbnail": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=800&q=80",
        "description": "Das virale 'Sizzle Oil' Ramen-Hack: Knoblauch, Frühlingszwiebeln, Chiliflocken und Sojasauce werden mit glühend heißem Öl übergossen. Ergibt in unter 10 Minuten eine Geschmacksexplosion wie im Ramen-Restaurant!",
        "difficulty": "Sehr einfach",
        "prepTime": "5 Min.",
        "cookTime": "5 Min.",
        "totalTime": "10 Min.",
        "servings": 2,
        "tags": ["Asiatisch", "Quick & Easy", "Scharf", "10 Minuten", "Budget-Friendly"],
        "nutrition": {
            "calories": "460 kcal",
            "protein": "12 g",
            "carbs": "62 g",
            "fat": "18 g"
        },
        "tiktokAnalysisHighlights": [
            "👁️ Video-Analyse: Zischendes heißes Öl über die Gewürze gegossen – Knoblauch darf nicht verbrennen!",
            "👂 Audio-Transkription: 'Das Geheimnis ist ein Hauch Zucker und dunkle Sojasauce für die Farbe.'",
            "📝 Caption: 'Upgrade your 50ct Instant Ramen to gourmet!'"
        ],
        "ingredients": [
            {
                "id": "ramen_noodles",
                "name": "Ramen-Nudeln (Instant oder frische Noodles)",
                "amount": 2,
                "unit": "Packungen",
                "category": "Pasta & Getreide",
                "notes": "Würzmischung beiseitelegen oder nur 1/4 davon nutzen"
            },
            {
                "id": "garlic",
                "name": "Knoblauchzehen",
                "amount": 4,
                "unit": "Zehen",
                "category": "Gemüse",
                "notes": "sehr fein gehackt oder gepresst"
            },
            {
                "id": "spring_onions",
                "name": "Frühlingszwiebeln",
                "amount": 3,
                "unit": "Stangen",
                "category": "Gemüse",
                "notes": "in feine Ringe geschnitten (weißer und grüner Teil getrennt)"
            },
            {
                "id": "chili_flakes_korean",
                "name": "Chiliflocken (Gochugaru oder Chiliknusper)",
                "amount": 1.5,
                "unit": "EL",
                "category": "Öle & Gewürze",
                "notes": "nach Schärfewunsch"
            },
            {
                "id": "sesame_seeds",
                "name": "Geröstete Sesamsamen",
                "amount": 1,
                "unit": "EL",
                "category": "Öle & Gewürze",
                "notes": "weiß oder schwarz"
            },
            {
                "id": "soy_sauce",
                "name": "Helle Sojasauce",
                "amount": 3,
                "unit": "EL",
                "category": "Saucen & Würzmittel",
                "notes": "salzig-würzig"
            },
            {
                "id": "dark_soy_sauce",
                "name": "Dunkle Sojasauce",
                "amount": 1,
                "unit": "TL",
                "category": "Saucen & Würzmittel",
                "notes": "für tiefe Farbe & Umami (optional)"
            },
            {
                "id": "rice_vinegar",
                "name": "Reisessig oder Chinkiang-Schwarzessig",
                "amount": 1,
                "unit": "EL",
                "category": "Saucen & Würzmittel",
                "notes": "für Frische & Balance"
            },
            {
                "id": "sugar",
                "name": "Zucker oder Honig",
                "amount": 1,
                "unit": "TL",
                "category": "Öle & Gewürze",
                "notes": "gleicht Schärfe und Säure perfekt aus"
            },
            {
                "id": "neutral_oil",
                "name": "Geschmacksneutrales Öl (z. B. Erdnuss- oder Rapsöl)",
                "amount": 4,
                "unit": "EL",
                "category": "Öle & Gewürze",
                "notes": "stark erhitzbar"
            },
            {
                "id": "egg",
                "name": "Spiegelei oder 6-Minuten-Wachsei",
                "amount": 2,
                "unit": "Stück",
                "category": "Topping",
                "notes": "mit flüssigem Eigelb"
            }
        ],
        "steps": [
            {
                "stepNumber": 1,
                "title": "Aromen-Basis in der Servierschüssel anrichten",
                "durationMinutes": 3,
                "timerSeconds": 0,
                "category": "Vorbereitung",
                "instruction": "In einer hitzebeständigen Servierschüssel den gehackten Knoblauch, den weißen Teil der Frühlingszwiebeln, Chiliflocken und Sesam platzieren.",
                "visualCues": "Kleine Häufchen aus Knoblauch, Chili und Sesam in der Schüsselmitte",
                "chefTips": "Die Schüssel muss hitzebeständig sein (Keramik oder Porzellan, kein dünnes Glas).",
                "isKeyStep": False
            },
            {
                "stepNumber": 2,
                "title": "Öl stark erhitzen",
                "durationMinutes": 2,
                "timerSeconds": 120,
                "category": "Zubereitung",
                "instruction": "4 EL neutrales Pflanzenöl in einem kleinen Stieltopf oder einer Kelle stark erhitzen, bis es leicht zu rauchen beginnt (ca. 180°C).",
                "visualCues": "Öl kräuselt sich leicht im Topf",
                "chefTips": "Holzstäbchen-Test: Wenn am Holzstäbchen im Öl sofort Bläschen aufsteigen, ist es heiß genug.",
                "isKeyStep": True
            },
            {
                "stepNumber": 3,
                "title": "Das heiße Öl darübergießen (Der Sizzle-Moment!)",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Zubereitung",
                "instruction": "Das heiße Öl vorsichtig direkt über Knoblauch, Zwiebeln und Chili gießen. Es zischt laut auf und setzt sofort fantastische Röstaromen frei.",
                "visualCues": "Starkes Aufschäumen und aromatischer Duft",
                "chefTips": "Sofort mit einem Löffel umrühren, damit der Knoblauch gleichmäßig gart und nicht verbrennt.",
                "isKeyStep": True
            },
            {
                "stepNumber": 4,
                "title": "Saucen & Säure einrühren",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Zubereitung",
                "instruction": "Sojasauce, dunkle Sojasauce, Reisessig und Zucker zur aromatisierten Ölmischung geben und gut verrühren, bis sich der Zucker gelöst hat.",
                "visualCues": "Dunkel glänzende, aromatische Nudelsauce",
                "chefTips": "Ein Spritzer geröstetes Sesamöl am Ende verstärkt den Geschmack nochmals.",
                "isKeyStep": False
            },
            {
                "stepNumber": 5,
                "title": "Nudeln kochen",
                "durationMinutes": 3,
                "timerSeconds": 180,
                "category": "Kochen",
                "instruction": "In kochendem Wasser die Ramen-Nudeln ca. 3 Minuten kochen. 2-3 EL Kochwasser zur Chilisauce geben, dann die Nudeln direkt mit einer Zange in die Schüssel heben.",
                "visualCues": "Bissfeste, heiße Nudeln",
                "chefTips": "Nudeln nicht abschrecken, damit die Sauce haften bleibt.",
                "isKeyStep": True
            },
            {
                "stepNumber": 6,
                "title": "Vermengen & Toppings anrichten",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Finish & Servieren",
                "instruction": "Nudeln intensiv mit der Sauce durchmischen. Mit dem grünen Teil der Frühlingszwiebeln, einem Spiegelei (mit flüssigem Dotter) und extra Sesam garnieren.",
                "visualCues": "Feurig rote, seidige Nudeln mit Spiegelei-Topping",
                "chefTips": "Das Eigelb beim Essen anstechen – es macht die Sauce ultra cremig!",
                "isKeyStep": False
            }
        ],
        "dietaryAlternatives": {
            "vegan": "Das Ei weglassen oder durch knusprig gebratenen Tofu (Crispy Tofu) oder Edamame ersetzen. Das Gericht ist ansonsten 100% pflanzlich!",
            "glutenFree": "Tamari oder glutenfreie Sojasauce verwenden + Reisnudeln oder glutenfreie Buchweizen-Ramen nehmen.",
            "lessSpicy": "Koreanisches Gochugaru nehmen (mild-süßlich) statt scharfer Cayennepfeffer-Flocken, oder Chilimenge auf 1/2 TL reduzieren.",
            "pantry": "Kein Reisessig? Ein Spritzer Limettensaft oder milder Apfelessig tut es auch!"
        },
        "chefPitfalls": [
            "⚠️ Fehler: Öl nicht heiß genug -> Knoblauch bleibt roh und schmeckt scharf statt aromatisch-geröstet.",
            "⚠️ Fehler: Olivenöl verwendet -> Verbrennt bei hoher Hitze und schmeckt bitter. Immer Raps-, Erdnuss- oder Sonnenblumenöl nutzen!"
        ]
    },
    {
        "id": "crispy-salmon-rice-bowl",
        "title": "Emily Mariko's Viral Salmon Rice Bowl (Perfekte Resteverwertung)",
        "creator": "@emilymariko",
        "tiktokUrl": "https://www.tiktok.com/@emilymariko/video/7012345678901234567",
        "thumbnail": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80",
        "description": "Der virale TikTok-Hit mit dem berühmten Eiswürfel-Mikrowellen-Trick! Perfekt gedämpfter Reis, zarter Lachs, cremige Avocado, Sriracha-Mayo und knuspriges Nori.",
        "difficulty": "Super einfach",
        "prepTime": "5 Min.",
        "cookTime": "3 Min.",
        "totalTime": "8 Min.",
        "servings": 1,
        "tags": ["Fish", "Sushi Bowl", "Quick Lunch", "High Protein", "TikTok Viral"],
        "nutrition": {
            "calories": "520 kcal",
            "protein": "34 g",
            "carbs": "55 g",
            "fat": "19 g"
        },
        "tiktokAnalysisHighlights": [
            "👁️ Video-Analyse: Eiswürfel auf den Reis gelegt, mit Backpapier abgedeckt -> Schmilzt nicht, erzeugt nur perfekten Dampf!",
            "👂 Audio-Transkription: 'Zerkleinere den Lachs mit einer Gabel und drücke alles fest.'",
            "📝 Caption: 'My everyday lunch routine - leftover salmon and rice.'"
        ],
        "ingredients": [
            {
                "id": "cooked_salmon",
                "name": "Gegarter Lachs (frisch gebraten, aus der Heißluftfritteuse oder Reste)",
                "amount": 150,
                "unit": "g",
                "category": "Fisch & Fleisch",
                "notes": "zart und saftig"
            },
            {
                "id": "cooked_rice",
                "name": "Gekochter Sushireis oder Jasminreis (vom Vortag)",
                "amount": 200,
                "unit": "g",
                "category": "Pasta & Getreide",
                "notes": "kalt aus dem Kühlschrank"
            },
            {
                "id": "ice_cube",
                "name": "Eiswürfel",
                "amount": 1,
                "unit": "Stück",
                "category": "Geheimzutat",
                "notes": "der TikTok-Dampftrick!"
            },
            {
                "id": "soy_sauce",
                "name": "Sojasauce",
                "amount": 1,
                "unit": "EL",
                "category": "Saucen & Würzmittel",
                "notes": "Kikkoman oder Tamari"
            },
            {
                "id": "sriracha",
                "name": "Sriracha Chilisauce",
                "amount": 1,
                "unit": "TL",
                "category": "Saucen & Würzmittel",
                "notes": "für Schärfe"
            },
            {
                "id": "kewpie_mayo",
                "name": "Japanische Kewpie Mayonnaise (oder normale Mayo)",
                "amount": 1,
                "unit": "EL",
                "category": "Saucen & Würzmittel",
                "notes": "besonders cremig und leicht süßlich"
            },
            {
                "id": "avocado",
                "name": "Reife Avocado",
                "amount": 0.5,
                "unit": "Stück",
                "category": "Gemüse",
                "notes": "in Scheiben geschnitten"
            },
            {
                "id": "kimchi",
                "name": "Kimchi",
                "amount": 2,
                "unit": "EL",
                "category": "Beilage",
                "notes": "fermentierter Chinakohl (Beilage)"
            },
            {
                "id": "nori_sheets",
                "name": "Geröstete Nori-Algen-Blätter (Snack-Größe)",
                "amount": 1,
                "unit": "Packung",
                "category": "Snacks & Toppings",
                "notes": "zum Greifen der Bissen mit den Händen"
            }
        ],
        "steps": [
            {
                "stepNumber": 1,
                "title": "Lachs zerkleinern",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Vorbereitung",
                "instruction": "Den gegarten Lachs auf einen tiefen Teller oder in eine Schale geben und mit einer Gabel in kleine, mundgerechte Flocken zerdrücken.",
                "visualCues": "Gabel zerkleinert Lachsfilet",
                "chefTips": "Haut vorher entfernen, falls sie nicht knusprig ist.",
                "isKeyStep": False
            },
            {
                "stepNumber": 2,
                "title": "Reis & Eiswürfel-Dampftrick",
                "durationMinutes": 2,
                "timerSeconds": 60,
                "category": "Zubereitung",
                "instruction": "Den kalten Reis direkt auf den Lachs geben. Einen einzelnen Eiswürfel mittig auf den Reis legen und ein Blatt Backpapier darüber legen. Bei 800 Watt für ca. 60 Sekunden in die Mikrowelle stellen.",
                "visualCues": "Eiswürfel auf Reis, bedeckt mit Backpapier",
                "chefTips": "⭐ Der Eiswürfel schmilzt durch die Mikrowellen-Frequenz kaum, erzeugt aber extrem heißen Wasserdampf, der den alten Reis fluffig wie frisch gekocht macht!",
                "isKeyStep": True
            },
            {
                "stepNumber": 3,
                "title": "Eiswürfel entfernen & Saucen hinzufügen",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Zubereitung",
                "instruction": "Backpapier abnehmen und den restlichen Eiswürfel entsorgen. Großzügig Sojasauce, Sriracha und Kewpie Mayonnaise im Zickzack-Muster über die warme Schüssel träufeln.",
                "visualCues": "Farbenfrohe Streifen aus Sriracha (rot) und Mayo (gelb)",
                "chefTips": "Kewpie Mayo schmeckt viel reichhaltiger als Standard-Mayo aus dem Glas.",
                "isKeyStep": False
            },
            {
                "stepNumber": 4,
                "title": "Alles vermengen",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Zubereitung",
                "instruction": "Mit einer Gabel oder einem Löffel alles energisch durchmischen, bis eine cremige, gleichmäßig orange gefärbte Lachs-Reis-Masse entsteht.",
                "visualCues": "Cremig gebundene Lachs-Reis-Mischung",
                "chefTips": "Wer mag, streut hier noch Furikake oder gerösteten Sesam darüber.",
                "isKeyStep": False
            },
            {
                "stepNumber": 5,
                "title": "Mit Avocado & Kimchi anrichten und mit Nori essen",
                "durationMinutes": 1,
                "timerSeconds": 0,
                "category": "Finish & Servieren",
                "instruction": "Die Avocado in Scheiben daneben legen und eine Portion Kimchi hinzufügen. Ein kleines Nori-Blatt nehmen, eine Portion Lachs-Reis damit greifen wie ein kleiner Taco und genießen!",
                "visualCues": "Nori-Snackblatt greift Lachs-Reis mit Avocado",
                "chefTips": "So isst man es stilecht wie auf TikTok – ganz ohne Besteck!",
                "isKeyStep": True
            }
        ],
        "dietaryAlternatives": {
            "pescetarier": "Perfekt wie es ist!",
            "vegan": "Lachs durch zerdrückten, marinierten Naturtofu oder Kichererbsen ersetzen + vegane Mayo verwenden.",
            "glutenFree": "Glutenfreie Tamari-Sojasauce verwenden.",
            "lowCarb": "Sushireis 1:1 durch Konjak-Reis oder Blumenkohlreis ersetzen."
        },
        "chefPitfalls": [
            "⚠️ Fehler: Eiswürfel nicht entfernt -> Wenn man ihn schmelzen lässt, verwässert der Reis.",
            "⚠️ Fehler: Zu viel Sojasauce auf einmal -> Lieber erst 1 EL nehmen und nach Bedarf am Tisch nachwürzen."
        ]
    }
]


def get_all_presets():
    """Gibt Zusammenfassung aller Presets zurück"""
    summary = []
    for p in PRESET_RECIPES:
        summary.append({
            "id": p["id"],
            "title": p["title"],
            "creator": p["creator"],
            "thumbnail": p["thumbnail"],
            "difficulty": p["difficulty"],
            "totalTime": p["totalTime"],
            "servings": p["servings"],
            "tags": p["tags"],
            "description": p["description"]
        })
    return summary


def get_preset_by_id(recipe_id):
    """Gibt volles Rezept für die ID zurück"""
    for p in PRESET_RECIPES:
        if p["id"] == recipe_id:
            return p
    return None
