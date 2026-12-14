import json

IMG = "https://static.wikia.nocookie.net/stealabr/images/{}/revision/latest/scale-to-width-down/150"

RARITY_ORDER = ["Common", "Rare", "Epic", "Legendary", "Mythic", "Brainrot God", "Secret", "OG"]

MUTATIONS = {
    "Normal": 1.0, "Gold": 1.25, "Diamond": 1.5, "Bloodrot": 2.5, "Candy": 4.0, "Lava": 6.0,
    "Galaxy": 7.0, "Rainbow": 10.0, "Yin-Yang": 7.5, "Radioactive": 8.5, "Cursed": 9.0, "Divine": 10.0,
}

_RAW = [
    ("Noobini Pizzanini", "Common", 1, "8/85/New_Noobini_Pizzanini.png"),
    ("Lirilì Larilà", "Common", 3, "0/0f/Liril%C3%AC_Laril%C3%A0.png"),
    ("Tim Cheese", "Common", 5, "1/11/Tim_Cheese.png"),
    ("Fluriflura", "Common", 7, "7/77/Fluriflura.png"),
    ("Talpa Di Fero", "Common", 9, "b/b1/Talpa_Di_Fero.png"),
    ("Svinina Bombardino", "Common", 10, "4/45/Svinina_Bombardino.png"),
    ("Noobini Santanini", "Common", 11, "e/ee/Noobini_Santanini.png"),
    ("Raccooni Jandelini", "Common", 12, "c/c0/Raccooni_Jandelini.png"),
    ("Pipi Kiwi", "Common", 13, "9/92/Pipi_Kiwi.png"),
    ("Tartaragno", "Common", 13, "d/de/Tartaragnoo.png"),
    ("Holy Arepa", "Common", 14, "c/c3/Holy_Arepa.png"),
    ("Pipi Corni", "Common", 14, "5/53/PipiCorni.png"),
    ("Trippi Troppi", "Rare", 15, "f/f0/Trippi_Troppi.png"),
    ("Gangster Footera", "Rare", 30, "7/73/Gangster_Footera.png"),
    ("Bandito Bobritto", "Rare", 35, "7/7e/Oi_Oi_Oi.png"),
    ("Boneca Ambalabu", "Rare", 40, "9/9c/Boneca_Ambalabu.png"),
    ("Cacto Hipopotamo", "Rare", 50, "b/bf/Cacto_Hipopotamo.png"),
    ("Ta Ta Ta Ta Sahur", "Rare", 55, "e/e2/Ta_Ta_Ta_Ta_Sahur.png"),
    ("Cupcake Koala", "Rare", 60, "5/58/Cupcake_Koala.png"),
    ("Tric Trac Baraboom", "Rare", 65, "5/5a/Tric-Trac-Baraboom-5.png"),
    ("Frogo Elfo", "Rare", 67, "2/2d/Frogo_Elfo.png"),
    ("Pipi Avocado", "Rare", 70, "9/91/Pipi_Avocado.png"),
    ("Pengolino Nuvoletto", "Rare", 72, "e/ec/Pengolino_Nuvoletto.png"),
    ("Pinealotto Fruttarino", "Rare", 75, "b/ba/Pintealotto.png"),
    ("Cappuccino Assassino", "Epic", 75, "4/4e/Cappuccino_Assassino.png"),
    ("Brr Brr Patapim", "Epic", 100, "6/6d/Lil_wayne.png"),
    ("Avocadini Antilopini", "Epic", 115, "1/1a/Avocadini_Antilopini.png"),
    ("Trulimero Trulicina", "Epic", 125, "d/d3/Trulimero_Trulicina.png"),
    ("Bambini Crostini", "Epic", 135, "9/90/Bambini_Crostini.png"),
    ("Malame Amarele", "Epic", 140, "6/6c/Malame_Amarele.png"),
    ("Bananita Dolphinita", "Epic", 150, "e/e4/Bananita_Dolphinita.png"),
    ("Perochello Lemonchello", "Epic", 160, "1/13/Perochello_Lemonchello.png"),
    ("Brri Brri Bicus Dicus Bombicus", "Epic", 175, "4/4e/Berry_berry_bicus_dickus.png"),
    ("Avocadini Guffo", "Epic", 225, "7/74/Avocadini_Guffo_Default.png"),
    ("Ti Ti Ti Sahur", "Epic", 225, "a/a8/Ti_Ti_Ti_Sahur.png"),
    ("Mangolini Parrocini", "Epic", 235, "9/94/Mangolini_Parrocini.png"),
    ("Penguino Pumpkino", "Epic", 235, "a/a0/Penguino_Pumpkino.png"),
    ("Frogato Pirato", "Epic", 240, "c/cc/Bigfrog.png"),
    ("Gato Celesto", "Epic", 250, "a/a9/Gato_Celesto.png"),
    ("Salamino Penguino", "Epic", 250, "f/f4/Salamino_Penguino.png"),
    ("Doi Doi Do", "Epic", 260, "8/83/DoiDoi.png"),
    ("Penguin Tree", "Epic", 270, "8/88/PenguinTree.png"),
    ("Wombo Rollo", "Epic", 275, "7/74/Wombo_Rollo.png"),
    ("Penguino Cocosino", "Epic", 300, "6/6a/Penguino_Cocosino.png"),
    ("Mummio Rappitto", "Epic", 325, "b/b2/Mummio_Rappitto.png"),
    ("Burbaloni Loliloli", "Legendary", 200, "c/c6/Burbaloni_Loliloli.png"),
    ("Chimpanzini Bananini", "Legendary", 300, "0/0b/Default_Chimpanzini_Bananini.png"),
    ("Ballerina Cappuccina", "Legendary", 500, "6/6c/Ballerina_Cappuccina.png"),
    ("Chef Crabracadabra", "Legendary", 600, "2/26/Chef_Crabracadabra.png"),
    ("Lionel Cactuseli", "Legendary", 650, "4/44/Lionel_Cactuseli.png"),
    ("Glorbo Fruttodrillo", "Legendary", 750, "6/60/Glorbo_Fruttodrillo.png"),
    ("Quivioli Ameleonni", "Legendary", 900, "c/cd/Quivioli_Ameleonni.png"),
    ("Blueberrinni Octopusini", "Legendary", 1_000, "8/81/Blueberrinni_Octopusini.png"),
    ("Clickerino Crabo", "Legendary", 1_000, "9/9f/Clicker_Crabo.png"),
    ("Caramello Filtrello", "Legendary", 1_050, "d/da/Caramello_Filtrello.png"),
    ("Pipi Potato", "Legendary", 1_100, "1/15/Pipi_Potato.png"),
    ("Strawberrelli Flamingelli", "Legendary", 1_150, "2/21/Strawberrelli_Flamingelli.png"),
    ("Cocosini Mama", "Legendary", 1_200, "c/ca/Cocosini_Mama.png"),
    ("Bandito Axolito", "Legendary", 1_225, "e/eb/Bandito_Axolito.png"),
    ("Pandaccini Bananini", "Legendary", 1_250, "0/03/Pandaccini_Bananini.png"),
    ("Quackula", "Legendary", 1_275, "2/23/Quackula.png"),
    ("Pi Pi Watermelon", "Legendary", 1_300, "9/96/Pi_pi_watermelon.png"),
    ("Pipi Watermelon", "Legendary", 1_300, "9/96/Pi_pi_watermelon.png"),
    ("Buho del Cielo", "Legendary", 1_350, "8/8c/Buho_del_Cielo.png"),
    ("Sigma Boy", "Legendary", 1_350, "1/1d/Sigma_Boy.png"),
    ("Chocco Bunny", "Legendary", 1_400, "6/66/Chocco_Bunny.png"),
    ("Puffaball", "Legendary", 1_500, "f/fb/Puffaball.png"),
    ("Sigma Girl", "Legendary", 1_800, "2/2a/Sigma_Girl.png"),
    ("Sealo Regalo", "Legendary", 1_825, "a/a2/Sealo_Regalo.png"),
    ("Buho de Fuego", "Legendary", 1_850, "9/99/Buho_De_Fuego.png"),
    ("Electro Quacko", "Legendary", 1_850, "4/40/Electro_Quacko.png"),
    ("Seraphino Gruyero", "Legendary", 1_900, "6/64/Divine_Starfish.png"),
    ("Frigo Camelo", "Mythic", 2_000, "f/ff/Frigo_Camelo.png"),
    ("Orangutini Ananassini", "Mythic", 2_100, "a/a7/Orangutini_Ananassini.png"),
    ("Rhino Toasterino", "Mythic", 2_150, "7/76/Rhino_Toasterino.png"),
    ("Bombardiro Crocodilo", "Mythic", 2_500, "8/88/Bombardiro_Crocodilo.png"),
    ("Brutto Gialutto", "Mythic", 3_000, "6/64/Brutto_Gialutto_New.png"),
    ("Spioniro Golubiro", "Mythic", 3_500, "4/40/Weed.png"),
    ("Bombombini Gusini", "Mythic", 5_000, "e/e0/Bombombini_Gusini.png"),
    ("Zibra Zubra Zibralini", "Mythic", 6_000, "f/fc/Zibra_Zubra_Zibralini.png"),
    ("Tigrilini Watermelini", "Mythic", 6_500, "5/59/Tigrilini_Watermelini1.png"),
    ("Avocadorilla", "Mythic", 7_000, "8/85/Avocadorilla.png"),
    ("Cavallo Virtuoso", "Mythic", 7_500, "c/ca/Cavallo_Virtuoso.png"),
    ("Gorillo Watermelondrillo", "Mythic", 8_000, "0/0d/Gorillo_Watermelondrillo.png"),
    ("Stoppo Luminino", "Mythic", 8_000, "b/b6/Stoppo_Luminino.png"),
    ("Tob Tobi Tobi", "Mythic", 8_500, "b/b0/Tob_Tobi_Tobi.png"),
    ("Lerulerulerule", "Mythic", 8_750, "5/55/Image-removebg-preview_%287%29.png"),
    ("Ganganzelli Trulala", "Mythic", 9_000, "b/b4/Ganganzelli_Trulala.png"),
    ("Te Te Te Sahur", "Mythic", 9_500, "3/37/Te_Te_Te_Sahur.png"),
    ("Rhino Helicopterino", "Mythic", 11_000, "1/10/Rhino_Helicopterino.png"),
    ("Magi Ribbitini", "Mythic", 11_500, "4/40/Magi_Ribbitini.png"),
    ("Tracoducotulu Delapeladustuz", "Mythic", 12_000, "b/b9/Tracoducotulu_Delapeladustuz.png"),
    ("Jingle Jingle Sahur", "Mythic", 12_250, "0/06/JingleJingleSahur.png"),
    ("Los Noobinis", "Mythic", 12_500, "1/13/Los_Noobinis.png"),
    ("Cachorrito Melonito", "Mythic", 13_000, "e/ec/Cachorrito_Melonito.png"),
    ("Spongini Quackini", "Mythic", 13_000, "e/ec/Spongini_Quackini.png"),
    ("Bee Loco", "Mythic", 13_500, "4/41/Bee_Loco.png"),
    ("Carloo", "Mythic", 13_500, "a/ad/Mateo_fish.png"),
    ("Harpuccino", "Mythic", 14_000, "5/55/Harpuccino.png"),
    ("Carrotini Brainini", "Mythic", 15_000, "9/93/Carrotini_Brainini.png"),
    ("Cocoteddy", "Mythic", 15_000, "2/28/Cocoteddy.png"),
    ("Centrucci Nuclucci", "Mythic", 15_500, "6/6e/Centrucci_Nuclucci.png"),
    ("Toiletto Focaccino", "Mythic", 16_000, "b/b0/Toiletto_Focaccino.png"),
    ("Jacko Spaventosa", "Mythic", 16_250, "4/43/Jacko_Spaventosa.png"),
    ("Bananito Bandito", "Mythic", 16_500, "d/d3/Bananito_Bandito_New.png"),
    ("Tree Tree Tree Sahur", "Mythic", 17_000, "3/35/TreeTreeTreeSahur.png"),
    ("Fizzy Soda", "Mythic", 17_250, "f/f3/Fizzy_Soda.png"),
    ("Frostino Vampiro", "Mythic", 17_500, "0/0c/Frostino_Vampiro.png"),
    ("Berenjello Angello", "Mythic", 18_000, "2/2b/Berenjello_Angello.png"),
    ("Bucketoro", "Mythic", 18_250, "5/52/Bucket.png"),
    ("Tic Tic Ribbit", "Mythic", 18_750, "5/53/TicTicRibbit.png"),
    ("Cocofanto Elefanto", "Brainrot God", 19_000, "d/d9/Cocofanto.png"),
    ("Girafa Celestre", "Brainrot God", 20_000, "3/3c/Girafa_Celestre.png"),
    ("Gattatino Neonino", "Brainrot God", 35_000, "f/fd/Gattatino_Neonino.png"),
    ("Gattatino Nyanino", "Brainrot God", 35_000, "8/8e/Gattatino_Nyanino.png"),
    ("Chihuanini Taconini", "Brainrot God", 45_000, "8/83/Chihuanini_Taconini.webp"),
    ("Matteo", "Brainrot God", 50_000, "0/0a/Matteo.png"),
    ("Tralalero Tralala", "Brainrot God", 50_000, "9/9b/Tralalero_Tralala.png"),
    ("Los Crocodillitos", "Brainrot God", 55_000, "9/95/LosCrocodillitos.png"),
    ("Tigroligre Frutonni", "Brainrot God", 60_000, "d/da/Default_Tigroligre_Frutonni.png"),
    ("Money Money Man", "Brainrot God", 65_000, "e/e3/Money_Money_Man.png"),
    ("Espresso Signora", "Brainrot God", 70_000, "4/48/Espresso_Signora.png"),
    ("Odin Din Din Dun", "Brainrot God", 75_000, "c/c5/Odin_Din_Din_Dun.png"),
    ("Statutino Libertino", "Brainrot God", 75_000, "5/5e/Default_Statutino_Libertino.png"),
    ("Tipi Topi Taco", "Brainrot God", 75_000, "7/72/Tipi_Topi_Taco.png"),
    ("Unclito Samito", "Brainrot God", 75_000, "4/45/Unclito_Samito.png"),
    ("Alessio", "Brainrot God", 85_000, "9/90/Alessio.png"),
    ("Orcalero Orcala", "Brainrot God", 100_000, "d/d4/Orcalero_Orcala.png"),
    ("Tralalita Tralala", "Brainrot God", 100_000, "f/f7/Default_Tralalita_Tralala.png"),
    ("Tukanno Bananno", "Brainrot God", 100_000, "8/87/Tukanno_Bananno.png"),
    ("Extinct Ballerina", "Brainrot God", 125_000, "b/bf/ExtinctBallerina.png"),
    ("Vampira Cappucina", "Brainrot God", 125_000, "8/8f/Vampira_Cappucina.png"),
    ("Jacko Jack Jack", "Brainrot God", 150_000, "1/1c/Jacko_Jack_Jack.png"),
    ("Trenostruzzo Turbo 3000", "Brainrot God", 150_000, "3/30/Trenostruzzo_Turbo_3000.png"),
    ("Urubini Flamenguini", "Brainrot God", 150_000, "d/d3/Urubini_Flamenguini.png"),
    ("Capi Taco", "Brainrot God", 155_000, "a/ac/Capi_Taco.png"),
    ("Divino Platypio", "Brainrot God", 160_000, "1/16/Divino_Platypio.png"),
    ("Los Chihuaninis", "Brainrot God", 160_000, "0/01/Los_Chihuaninis.png"),
    ("Gattito Tacoto", "Brainrot God", 165_000, "8/8c/Gattito_Tacoto.png"),
    ("Trippi Troppi Troppa Trippa", "Brainrot God", 175_000, "a/a6/Trippi_Troppi_Troppa_Trippa.png"),
    ("Sundrilla Sundae", "Brainrot God", 180_000, "4/4c/SundaeDrilla.png"),
    ("Las Capuchinas", "Brainrot God", 185_000, "e/e7/Las_Capuchinas.png"),
    ("Vampi Ribbitini", "Brainrot God", 185_000, "c/ca/Vampi_Ribbitini.png"),
    ("Ballerino Lololo", "Brainrot God", 200_000, "c/c9/Ballerinolololo.png"),
    ("Koala Parabala", "Brainrot God", 200_000, "d/dd/Koala_Parabala.png"),
    ("Pineaplino", "Brainrot God", 200_000, "a/a0/Pineaplino.png"),
    ("Bulbito Bandito Traktorito", "Brainrot God", 205_000, "5/55/Bulbito_Bandito_Traktorito.png"),
    ("Santa Corni", "Brainrot God", 207_500, "b/b9/Santa_Pipi.png"),
    ("Los Tungtungtungcitos", "Brainrot God", 210_000, "a/a0/Los_Tungtungtungcitos.png"),
    ("Ballerina Peppermintina", "Brainrot God", 215_000, "8/8e/Ballerina_Peppermintina.png"),
    ("Pakrahmatmamat", "Brainrot God", 215_000, "d/d9/Pakrahmatmamat.png"),
    ("Los Bombinitos", "Brainrot God", 220_000, "c/c4/LosBombinitos.png"),
    ("Bombardini Tortinii", "Brainrot God", 225_000, "4/44/Bombardini_Tortinii.png"),
    ("Brr es Teh Patipum", "Brainrot God", 225_000, "3/30/Brr_es_Teh_Patipum.png"),
    ("Pakrahmatmatina", "Brainrot God", 225_000, "0/0e/Pakrahmatmatinanew.png"),
    ("Piccione Macchina", "Brainrot God", 225_000, "f/fc/Piccione_Macchina.png"),
    ("Tractoro Dinosauro", "Brainrot God", 230_000, "f/f5/TractorDino.png"),
    ("Crabbo Limonetta", "Brainrot God", 235_000, "e/ee/Crabbo-Limonetta.png"),
    ("Los Orcalitos", "Brainrot God", 235_000, "2/27/Los_orcalitos.png"),
    ("Cacasito Satalito", "Brainrot God", 240_000, "5/53/Cacasito_Satalito.png"),
    ("Orcalita Orcala", "Brainrot God", 240_000, "2/20/Orcalita_Orcala.png"),
    ("Aquanaut", "Brainrot God", 245_000, "8/86/Astronaut.png"),
    ("Corn Corn Corn Sahur", "Brainrot God", 250_000, "0/06/CornSahur.png"),
    ("Mummy Ambalabu", "Brainrot God", 250_000, "a/ae/Mummy_Ambalabu.png"),
    ("Snailenzo", "Brainrot God", 250_000, "4/40/Snailenzo.png"),
    ("Squalanana", "Brainrot God", 250_000, "0/05/Squalanana.png"),
    ("Tartaruga Cisterna", "Brainrot God", 250_000, "7/7a/Tartaruga_Cisterna.png"),
    ("Lazy Ducky", "Brainrot God", 255_000, "e/ee/Lazy_Ducky.png"),
    ("Trenotubo Axolotrico 9000", "Brainrot God", 255_000, "7/7b/Trenotubo_Axolotrico_9000.png"),
    ("Ginger Globo", "Brainrot God", 257_500, "e/e0/Ginger_Globo.png"),
    ("Yeti Claus", "Brainrot God", 257_500, "0/0e/Yeti_Claus.png"),
    ("Granchiello Spiritell", "Brainrot God", 260_000, "4/4c/Granchiello_Spiritell.png"),
    ("Los Tipi Tacos", "Brainrot God", 260_000, "4/45/Los_Tipi_Tacos.png"),
    ("Tootini Shrimpini", "Brainrot God", 260_000, "f/f7/TootiniShrimpini.png"),
    ("Frio Ninja", "Brainrot God", 265_000, "0/03/Frio_Ninja.png"),
    ("Lumaca Malefica", "Brainrot God", 265_000, "a/a1/Lumaca_Malefica.png"),
    ("Quackalena", "Brainrot God", 265_000, "8/89/Quackalena.png"),
    ("Buho de Noelo", "Brainrot God", 267_500, "6/68/Buho_De_Nuelo.png"),
    ("Boba Panda", "Brainrot God", 270_000, "0/00/Panda.png"),
    ("Bunny Tralala", "Brainrot God", 270_000, "b/bc/Bunny_Tralala.png"),
    ("Piccionetta Machina", "Brainrot God", 270_000, "b/b0/PiccionettaMachina.png"),
    ("Bambu Bambu Sahur", "Brainrot God", 275_000, "d/da/Bambu_sahur_full_rost.png"),
    ("Los Gattitos", "Brainrot God", 275_000, "9/97/Los_Gattitos.png"),
    ("Mastodontico Telepiedone", "Brainrot God", 275_000, "b/b0/Mastodontico_Telepiedone.png"),
    ("Chrismasmamat", "Brainrot God", 277_500, "8/82/Chrismasmatmamat.png"),
    ("Anpali Babel", "Brainrot God", 280_000, "6/6a/Anpali_Babel.png"),
    ("Astrolero Cervalero", "Brainrot God", 280_000, "b/bc/Astrolero_Cervalero.png"),
    ("Lemonita Splashita", "Brainrot God", 280_000, "3/35/Lemon.png"),
    ("Noo La Polizia", "Brainrot God", 280_000, "e/e6/Noo_La_Polizia.png"),
    ("Hippo Jacuzzo", "Brainrot God", 282_500, "1/1a/Hippo_Jacuzzo.png"),
    ("Luv Luv Luv", "Brainrot God", 282_500, "9/9b/LuvLuvLuv.png"),
    ("Brasilini Berimbini", "Brainrot God", 285_000, "7/76/BrasiliniBerimbini.png"),
    ("Cappuccino Clownino", "Brainrot God", 285_000, "7/73/Cappuccinoclown.png"),
    ("Mummelo Bandello", "Brainrot God", 285_000, "9/99/Mummelo_Bandello.png"),
    ("Patteo", "Brainrot God", 287_500, "2/2f/Patteo.png"),
    ("Belula Beluga", "Brainrot God", 290_000, "5/56/Belulaa.png"),
    ("Krupuk Pagi Pagi", "Brainrot God", 290_000, "c/c8/Krupuk_Pagi_Pagi.png"),
    ("Skull Skull Skull", "Brainrot God", 290_000, "9/9c/Skully.png"),
    ("Cocoa Assassino", "Brainrot God", 291_000, "2/2b/Cocoa-Assassino.png"),
    ("Frognog", "Brainrot God", 292_500, "9/9c/Frognog.png"),
    ("Tentacolo Tecnico", "Brainrot God", 292_500, "8/8d/Tentacolo_Tecnico.png"),
    ("Ginger Cisterna", "Brainrot God", 293_500, "b/ba/Ginger_Cisterna.png"),
    ("Pandanini Frostini", "Brainrot God", 294_000, "d/df/Pandanini_Frostini.png"),
    ("Dolphini Jetskini", "Brainrot God", 294_500, "6/69/Dolphini_Jetskini.png"),
    ("Pop Pop Sahur", "Brainrot God", 295_000, "0/05/Pop_Pop_Sahur.png"),
    ("Karkerheart Luvkur", "Brainrot God", 297_500, "0/0e/Karkerheart_Luvkur.png"),
    ("Appelini", "Brainrot God", 300_000, "5/5a/Appelini.png"),
    ("Skul Skuli Skuli", "Brainrot God", 300_000, "2/2a/Skul_Skuli_Skuli.png"),
    ("Clovkur Kurkur", "Brainrot God", 305_000, "a/a9/Clovkur_Kurkur.png"),
    ("Eggdin Egg Egg Dun", "Brainrot God", 310_000, "1/1d/Eggdin_Egg_Egg_Dun.png"),
    ("Penguino Ornamino", "Brainrot God", 310_000, "a/a3/Penguino_Ornamino.png"),
    ("Beavo Potto", "Brainrot God", 315_000, "0/0e/Beavo_Potto.png"),
    ("Dumborino Miracello", "Brainrot God", 315_000, "f/fd/Dumborino_Miracello.png"),
    ("Flippo Marino", "Brainrot God", 316_000, "0/01/Flippo_Marino.png"),
    ("Robo Grafito", "Brainrot God", 317_500, "f/f5/Robo_Grafito.png"),
    ("Tortuginni Sandcastlini", "Brainrot God", 317_500, "e/ee/Tortuginni_Sandcastlini.png"),
    ("Tenini Ballini", "Brainrot God", 320_000, "4/45/Tenini_Ballini.png"),
    ("Candi Corni", "Brainrot God", 321_000, "5/59/CandiCorni.png"),
    ("Slushi Huski", "Brainrot God", 322_500, "9/9d/Slushi_Huski.png"),
    ("Mortaruga", "Brainrot God", 324_000, "f/fd/Mortaruga.png"),
    ("Puffin Muffin", "Brainrot God", 324_500, "9/90/Puffin_Muffin.png"),
    ("Nutcracker", "Brainrot God", 324_750, "3/38/Nutcracker.png"),
    ("Coffin Tung Tung Tung Sahur", "Secret", 0, "2/20/Coffin_Tung_Tung_Tung_Sahur.png"),
    ("Dragon Frostini", "Secret", 0, "a/a8/Dragon_Frostini.png"),
    ("Flappin Clover", "Secret", 0, ""),
    ("Gold Elf", "Secret", 0, "0/0b/GoldElfBackground.png"),
    ("Wheelchair Granny", "Secret", 0, "a/a2/Wheelchair_Granny.png"),
    ("Jackorilla", "Secret", 315_000, "3/32/Jackorilla.png"),
    ("Bisonte Giuppitere", "Secret", 325_000, "1/1d/Bisonte_Giuppitere_normal.png"),
    ("Karkerkar Kurkur", "Secret", 325_000, "d/d9/Karkerkar_kurkur.png"),
    ("La Vacca Saturno Saturnita", "Secret", 325_000, "e/ec/La_Vacca_Saturno_Saturnita.png"),
    ("Los Matteos", "Secret", 325_000, "8/8a/LosMatteos.png"),
    ("Sammyni Spyderini", "Secret", 330_000, "1/1f/Sammyni_Spyderini.png"),
    ("Trenostruzzo Turbo 4000", "Secret", 335_000, "7/7f/Trenostruzzo_Turbo_4000.png"),
    ("Chimpanzini Spiderini", "Secret", 350_000, "2/25/Chimpanzini_Spiderini.png"),
    ("Torrtuginni Dragonfrutini", "Secret", 350_000, "7/7f/Torrtuginni_Dragonfrutini.png"),
    ("Dul Dul Dul", "Secret", 375_000, "8/82/Dul_Dul_Dul.png"),
    ("Blackhole Goat", "Secret", 400_000, "7/77/Blackhole_goat.png"),
    ("Chachechi", "Secret", 400_000, "b/bb/Chachechi.png"),
    ("Agarrini la Palini", "Secret", 425_000, "d/de/Agarrini_la_Palini.png"),
    ("Los Spyderinis", "Secret", 425_000, "f/ff/Los_Spyderinis.png"),
    ("Extinct Tralalero", "Secret", 450_000, "f/fb/Extinct_Tralalero.png"),
    ("La Cucaracha", "Secret", 475_000, "4/46/La_Cucaracha.png"),
    ("Los Tortus", "Secret", 500_000, "9/9a/Los_Tortus.png"),
    ("Los Tralaleritos", "Secret", 500_000, "0/0f/Los_Tralaleritos.png"),
    ("Vulturino Skeletono", "Secret", 500_000, "e/e0/Vulturino.png"),
    ("Zombie Tralala", "Secret", 500_000, "6/66/Zombie_Tralala_Default.png"),
    ("Boatito Auratito", "Secret", 525_000, "9/9e/Boatito_Auratito.png"),
    ("Guerriro Digitale", "Secret", 550_000, "7/7c/Guerriro_Digitale.png"),
    ("Yess my Examen", "Secret", 575_000, "b/b5/Yess_my_Examen.png"),
    ("La Karkerkar Combinasion", "Secret", 600_000, "b/b7/La_Karkerkar_Combinasion.png"),
    ("La Vacca Prese Presente", "Secret", 600_000, "3/32/La_Present_Vacca.png"),
    ("Reindeer Tralala", "Secret", 600_000, "9/9c/Reindeer_Tralala.png"),
    ("Extinct Matteo", "Secret", 625_000, "6/63/Extinct_Matteo.png"),
    ("Las Tralaleritas", "Secret", 650_000, "c/cb/Las_Tralaleritas.png"),
    ("Pumpkini Spyderini", "Secret", 650_000, "0/0d/PumpkiniSpyderini.png"),
    ("Rocco Disco", "Secret", 650_000, "5/55/Rocco_Discoooooo.png"),
    ("Frankentteo", "Secret", 700_000, "6/60/Frankentteo.png"),
    ("Job Job Job Sahur", "Secret", 700_000, "a/ad/Job_Job_Job_Sahur.png"),
    ("Los Trios", "Secret", 700_000, "f/f1/Los_Trios.png"),
    ("Karker Sahur", "Secret", 725_000, "1/14/Karker_Sahur.png"),
    ("Las Vaquitas Saturnitas", "Secret", 750_000, "1/1e/Las_Vaquitas_Saturnitas.png"),
    ("Los Karkeritos", "Secret", 750_000, "c/ce/Los_Karkeritos.png"),
    ("Santteo", "Secret", 800_000, "c/c8/Santteo.png"),
    ("Fishboard", "Secret", 825_000, "d/da/Fishboard.png"),
    ("Buntteo", "Secret", 850_000, "d/d1/Buntteo.png"),
    ("La Vacca Jacko Linterino", "Secret", 850_000, "a/af/La_Vacca_Jacko_Linterino.png"),
    ("Triplito Tralaleritos", "Secret", 875_000, "9/9b/Triplito_Tralaleritos.png"),
    ("Paradiso Axolottino", "Secret", 900_000, "c/c1/Paradiso_Axolottino.png"),
    ("Trickolino", "Secret", 900_000, "1/1d/Trickolino.png"),
    ("GOAT", "Secret", 950_000, "7/7b/GOAT.png"),
    ("Honey Honey Narwhal", "Secret", 950_000, "8/80/Honey_Honey_Narwhal.png"),
    ("Giftini Spyderini", "Secret", 999_900, "a/a8/Giftini_Spyderini.png"),
    ("Bombardiro Vaccariro", "Secret", 1_000_000, "d/d0/Bombardiro_Vaccariro.png"),
    ("Graipuss Medussi", "Secret", 1_000_000, "5/55/Graipuss_Medussi.png"),
    ("Love Love Love Sahur", "Secret", 1_000_000, "0/0a/Love_Love_Love_Sahur.png"),
    ("Perrito Burrito", "Secret", 1_000_000, "e/e2/Perrito_Burrito.png"),
    ("1x1x1x1", "Secret", 1_100_000, "7/7b/1x1x1x1.png"),
    ("La Vacca Lepre Lepreino", "Secret", 1_100_000, "c/c1/La_Vacca_Lepre_Lepreino.png"),
    ("Los Treaters", "Secret", 1_200_000, "a/a5/Los_Treaters.png"),
    ("Easter Easter Easter Sahur", "Secret", 1_250_000, "6/66/Easter_Easter_Easter_Sahur.png"),
    ("Hippo Golazo", "Secret", 1_250_000, "d/df/Hippo_Golazo.png"),
    ("Los Cucarachas", "Secret", 1_250_000, "a/a5/Los_Cucarachas.png"),
    ("Craburger", "Secret", 1_300_000, "2/26/Craburger.png"),
    ("Please my Present", "Secret", 1_300_000, "6/61/Please_my_Present.png"),
    ("Cuadramat and Pakrahmatmamat", "Secret", 1_400_000, "8/86/Cuadramat_and_Pakrahmatmamat.png"),
    ("Gelato Lumacho", "Secret", 1_400_000, "c/ca/Gelato_Lumacho.png"),
    ("Torrtuginni Festivini", "Secret", 1_400_000, "9/96/Torrtuginni_Festivini.png"),
    ("Berryno", "Secret", 1_500_000, "6/64/Berryno.png"),
    ("Bunnyman", "Secret", 1_500_000, "6/6b/Bunnyman.png"),
    ("Los Jobcitos", "Secret", 1_500_000, "0/0e/Los_Jobcitos.png"),
    ("Nooo My Hotspot", "Secret", 1_500_000, "9/97/NoMyHotspot.png"),
    ("Tung Tung Tung Sahur", "Secret", 1_500_000, "e/e3/Tung_Tung_Tung_Sahur.png"),
    ("Grim Cheese", "Secret", 1_600_000, "7/72/Grim_Cheese.png"),
    ("Ski Ski Skunki", "Secret", 1_600_000, "7/7e/Ski_Ski_Skunki.png"),
    ("Capibaro Celestino", "Secret", 1_700_000, "d/d8/Capibaro_Celestino.png"),
    ("Co Co Co Sahur", "Secret", 1_750_000, "c/c3/Co_Co_Co_Sahur.png"),
    ("Pelican Pachetto", "Secret", 1_750_000, "7/7a/Default_Pelican_Pachetto.png"),
    ("La Sahur Combinasion", "Secret", 2_000_000, "c/c8/La_Sahur_Combinasion.png"),
    ("List List List Sahur", "Secret", 2_000_000, "d/d6/List_List_List_Sahur.png"),
    ("Telemorte", "Secret", 2_000_000, "2/20/Telemorte.png"),
    ("Yess my Resume", "Secret", 2_100_000, "2/23/Yess_my_Resume.png"),
    ("Bunny Bunny Bunny Sahur", "Secret", 2_250_000, "7/7f/Bunny_Bunny_Bunny_Sahur.png"),
    ("To to to Sahur", "Secret", 2_250_000, "e/e7/To_to_to_Sahur.png"),
    ("Toro Españolo", "Secret", 2_250_000, "1/14/Toro_Espa%C3%B1olo.png"),
    ("Glaciator", "Secret", 2_300_000, "4/49/Glaciator.png"),
    ("Los Sigmas", "Secret", 2_300_000, "0/05/Los_Sigmas.png"),
    ("Pin Pin Pengu", "Secret", 2_300_000, "c/ca/Pin_Pin_Pengu.png"),
    ("Gelatina Volatina", "Secret", 2_400_000, "8/8b/Gelatina_Volatina.png"),
    ("Keyman", "Secret", 2_400_000, "d/dd/Keyman.png"),
    ("25", "Secret", 2_500_000, "a/a9/25.png"),
    ("Pirulitoita Bicicleteira", "Secret", 2_500_000, "8/8a/Pirulitoita_Bicicleteira.png"),
    ("Pot Hotspot", "Secret", 2_500_000, "4/4b/Pot_Hotspot.png"),
    ("Bling Luming", "Secret", 2_600_000, "3/3e/Bling_Luming.png"),
    ("Rexino Ramino", "Secret", 2_600_000, "2/21/Rexino_Ramino.png"),
    ("Santa Hotspot", "Secret", 2_600_000, "4/4d/Santa_Hotspot.png"),
    ("Skooter Skelly", "Secret", 2_600_000, "0/01/Skooter_Skelly.png"),
    ("Ref Ref Ref Sahur", "Secret", 2_700_000, "d/df/Ref_Ref_Ref_sahur.png"),
    ("Buho de Volto", "Secret", 2_750_000, "8/8b/Buho_de_Volto.png"),
    ("Horegini Boom", "Secret", 2_750_000, "8/8b/Horegini_Boom.png"),
    ("Bunito Bunito Spinito", "Secret", 3_000_000, "f/f7/Bunito_Bunito_Spinito.png"),
    ("Naughty Naughty", "Secret", 3_000_000, "d/db/Naughty_Naughty.png"),
    ("Pot Pumpkin", "Secret", 3_000_000, "c/cb/Pot_Pumpkin.png"),
    ("Quesadilla Crocodila", "Secret", 3_000_000, "e/e4/Quesadilla_Crocodila.png"),
    ("Rockarino Rockara", "Secret", 3_000_000, "2/2e/Rockarino_Rockara.png"),
    ("Rocketini Frostini", "Secret", 3_000_000, "8/83/Rocketini_Frostini.png"),
    ("Cupid Cupid Sahur", "Secret", 3_100_000, "8/89/Cupid_Cupid_Sahur.png"),
    ("Los Cornis", "Secret", 3_100_000, "9/9f/Los_Cornis.png"),
    ("Rosatops Triceratino", "Secret", 3_100_000, "1/18/Rosatrops_Triceratino.png"),
    ("Ho Ho Ho Sahur", "Secret", 3_200_000, "5/5e/HoHoHoSahur.png"),
    ("Mi Gatito", "Secret", 3_200_000, "7/7e/Mi_Gatito.png"),
    ("Octoball", "Secret", 3_200_000, "9/9d/Octoball.png"),
    ("Brunito Marsito", "Secret", 3_500_000, "6/60/Brunito_Marsito_byLuiko.png"),
    ("Chicleteira Bicicleteira", "Secret", 3_500_000, "a/ad/Default_Chicleteira_Bicicleteira.png"),
    ("Cupid Hotspot", "Secret", 3_500_000, "e/e4/Cupid_Hotspot.png"),
    ("Eid Eid Eid Sahur", "Secret", 3_500_000, "1/1c/Eid_Eid_Eid_Sahur.png"),
    ("Quesadillo Vampiro", "Secret", 3_500_000, "3/3c/Quesadillo_Vampiro.png"),
    ("Marino Submarino", "Secret", 3_600_000, "c/cd/Marino_Submarino.png"),
    ("Santalucci Natalucci", "Secret", 3_600_000, "7/7a/Santalucci_Natalucci.png"),
    ("4th Bros", "Secret", 3_750_000, "0/06/4th_Bros.png"),
    ("Flancito", "Secret", 3_750_000, "1/13/Flanc.png"),
    ("Luck Luck Luck Sahur", "Secret", 3_750_000, "c/c4/Luck_Luck_Luck_Sahur.png"),
    ("Burrito Bandito", "Secret", 4_000_000, "f/f4/Burrito_Bandito.png"),
    ("Chicleteirina Bicicleteirina", "Secret", 4_000_000, "8/83/Chicleteirina_Bicicleteirina.png"),
    ("Chill Puppy", "Secret", 4_000_000, "e/e0/Chill_Puppy.png"),
    ("Granny", "Secret", 4_000_000, "f/f7/Default_Granny.png"),
    ("Aquarino", "Secret", 4_200_000, "1/17/Aquarino.png"),
    ("Los Bunitos", "Secret", 4_200_000, "6/6a/Los_Bunitos.png"),
    ("Los Quesadillas", "Secret", 4_500_000, "a/a8/Los_Quesadillas.png"),
    ("Zombie Bowl", "Secret", 4_500_000, "a/a2/Zombie_Bowl.png"),
    ("Arcadopus", "Secret", 5_000_000, "3/37/Arcadopus.png"),
    ("Gub", "Secret", 5_000_000, "7/7e/Gub.png"),
    ("Noo my Candy", "Secret", 5_000_000, "1/12/Noo_my_candy_transparent.png"),
    ("Chicken Zombie", "Secret", 5_500_000, "c/c4/Chicken_Zombie.png"),
    ("Los Nooo My Hotspotsitos", "Secret", 5_500_000, "c/cb/LosNooMyHotspotsitos.png"),
    ("Serafinna Medusella", "Secret", 5_500_000, "2/2d/Serafinna_Medusella.png"),
    ("Var Var Var", "Secret", 5_500_000, "0/0d/Var_Var_Var.png"),
    ("Ski Ski Tree", "Secret", 5_750_000, "a/a0/Ski_Ski_Tree.png"),
    ("Flipa Sandala", "Secret", 6_000_000, "a/a9/Flipa_Sandala.png"),
    ("Noo my Present", "Secret", 6_000_000, "3/35/Noo_my_Present.png"),
    ("Rang Ring Bus", "Secret", 6_000_000, "0/01/Rang_Ring_Bus.png"),
    ("Los Mi Gatitos", "Secret", 6_500_000, "5/57/Los_Mi_Gatitos.png"),
    ("Ombrello Topolino", "Secret", 6_500_000, "d/d2/Ombrello_Topolino.png"),
    ("Strawberrita", "Secret", 6_500_000, "a/a5/Strawberrita.png"),
    ("Syrup Samurai", "Secret", 6_700_000, "7/7c/Syrup_Samurai.png"),
    ("Burrito Bat", "Secret", 7_000_000, "3/3c/Burrito_Bat.png"),
    ("Los Chicleteiras", "Secret", 7_000_000, "9/9b/Los_Chicleteiras.png"),
    ("Noo my Eggs", "Secret", 7_000_000, "7/74/Noo_my_Eggs.png"),
    ("Fangaro Lupino", "Secret", 7_250_000, "7/7c/Fangaro_Lupino.png"),
    ("Timmy Bros", "Secret", 7_250_000, "7/71/Timmy_Bros.png"),
    ("Zebrino Pianino", "Secret", 7_250_000, "c/c1/Zebrino_Pianino.png"),
    ("67", "Secret", 7_500_000, "3/30/67.png"),
    ("Donkeyturbo Express", "Secret", 7_500_000, "9/9a/DonkeyturboExpress.png"),
    ("John Doe", "Secret", 7_500_000, "3/33/John_Doe.png"),
    ("Sir Mangus", "Secret", 7_500_000, "6/66/Sir_Mangus.png"),
    ("Los Keymen", "Secret", 7_750_000, "f/f3/Los_Keymen.png"),
    ("Gingee and Tree", "Secret", 8_000_000, "9/98/Ginger_and_Tree.png"),
    ("Sushi Inu", "Secret", 8_000_000, "5/5b/Sushi_Inu.png"),
    ("Bananito Skelito", "Secret", 8_500_000, "7/71/Bananito_Skelito.png"),
    ("Los Burritos", "Secret", 8_500_000, "3/36/Los_Burritos.png"),
    ("Los Mobilis", "Secret", 8_500_000, "2/27/Losmobil.png"),
    ("Conetto Morsetto", "Secret", 10_000_000, "5/55/Conetto_Morsetto.png"),
    ("La Grande Combinasion", "Secret", 10_000_000, "b/b2/La_Grande_Combinasion.png"),
    ("Los 25", "Secret", 10_000_000, "1/19/Los_25.png"),
    ("Futbolini Skatini", "Secret", 11_000_000, "0/0e/Futbolini_Skatini.png"),
    ("Noobini Bros", "Secret", 11_000_000, "b/b0/Noobini_Bros.png"),
    ("Mariachi Corazoni", "Secret", 12_500_000, "3/33/Mariachi_Corazoni.png"),
    ("Pogo Pogo Penguin", "Secret", 12_500_000, "e/ef/Pogo_Pogo_Penguin.png"),
    ("Tacorillo Crocodillo", "Secret", 12_500_000, "b/b9/Tacorillo_Crocodillo.png"),
    ("Noo my Heart", "Secret", 13_000_000, "6/6a/Noo_my_Heart.png"),
    ("Spooky Kart", "Secret", 13_000_000, "3/30/Mutated_Spooky_Kart.png"),
    ("Swag Soda", "Secret", 13_000_000, "9/9f/Swag_Soda.png"),
    ("Bacuru and Egguru", "Secret", 13_500_000, "b/b5/Bacuru_and_Egguru.png"),
    ("Los 67", "Secret", 13_500_000, "c/c1/Los_67.png"),
    ("Noo my Gold", "Secret", 13_500_000, "f/fa/Noo_my_Gold.png"),
    ("Chimnino", "Secret", 14_000_000, "c/c5/Chimnino.png"),
    ("Gattino Hydrantino", "Secret", 14_500_000, "4/48/Gattino_Hydrantino.png"),
    ("Money Money Cat", "Secret", 14_500_000, "2/27/Money_Money_Cat.png"),
    ("Bananito", "Secret", 15_000_000, "7/7e/Bananito.png"),
    ("Chicleteira Noelteira", "Secret", 15_000_000, "6/65/Default_Chicleteira_Noelteira.png"),
    ("Los Combinasionas", "Secret", 15_000_000, "f/f6/Los_Combinasionas.png"),
    ("Nuclearo Dinossauro", "Secret", 15_000_000, "b/b5/Nuclearo_Dinossauro.png"),
    ("Coco and Mallo", "Secret", 15_500_000, "b/bf/Coco_and_Mallo.png"),
    ("Baskito", "Secret", 16_000_000, "e/e6/Baskito.png"),
    ("Chicleteira Surfeiteira", "Secret", 16_000_000, "2/25/Chicleteira_Surfeiteira.png"),
    ("Los Sweethearts", "Secret", 16_500_000, "a/a3/Los_Sweethearts.png"),
    ("Motorino Bumbino", "Secret", 16_500_000, "1/18/Motorino_Bumbino.png"),
    ("Tacorita Bicicleta", "Secret", 16_500_000, "9/9d/Tacorita_Bicicleta.png"),
    ("Camera Ramena", "Secret", 17_000_000, "4/46/Camera_Ramena.png"),
    ("Spinny Hammy", "Secret", 17_000_000, "c/cb/Spinny_Hammy.png"),
    ("Chicleteira Cupideira", "Secret", 17_500_000, "6/6f/Chicleteira_Cupideira.png"),
    ("DJ Panda", "Secret", 17_500_000, "3/38/DJ_Panda.png"),
    ("Las Sis", "Secret", 17_500_000, "e/e8/Las_Sis.png"),
    ("Deputy Leopard", "Secret", 18_000_000, "9/95/Deputy_Leopard.png"),
    ("Girafini Raftini", "Secret", 18_000_000, "5/53/Girafini_Raftini.png"),
    ("Los Candies", "Secret", 18_000_000, "2/2a/Los_Candies.png"),
    ("Los Planitos", "Secret", 18_500_000, "8/83/Los_Planitos.png"),
    ("Snailo Clovero", "Secret", 18_500_000, "a/ae/Snailo_Clovero.png"),
    ("Chicleteira Champeona", "Secret", 19_000_000, "0/0e/Chicleteira_Champeona.png"),
    ("Peschito Machito", "Secret", 19_000_000, "f/f2/Peschito_Machito.png"),
    ("Cigno Fulgoro", "Secret", 20_000_000, "f/f7/Cigno_Fulgoro.png"),
    ("Frullato Framingo", "Secret", 20_000_000, "1/1c/Frullato_Framingo.png"),
    ("Los Hotspotsitos", "Secret", 20_000_000, "6/69/Loshotspotsitos.png"),
    ("Los Jolly Combinasionas", "Secret", 20_000_000, "7/7b/Los_jollycombos.png"),
    ("Los Spooky Combinasionas", "Secret", 20_000_000, "8/88/Los_Spooky_Combinasionas.png"),
    ("Mieteteira Bicicleteira", "Secret", 20_000_000, "8/86/Mieteteira_Bicicleteira.png"),
    ("Churrito Bunnito", "Secret", 21_000_000, "0/05/Churrito_Bunnito.png"),
    ("Money Money Puggy", "Secret", 21_000_000, "d/d6/Money_Money_Puggy.png"),
    ("Qamar Camelamp", "Secret", 21_000_000, "e/ed/Qamar_Camelamp.png"),
    ("Capitano Gullini", "Secret", 22_000_000, "d/df/Capitano_Gullini.png"),
    ("Bat-in-the-Box", "Secret", 22_500_000, "c/c2/Bat-in-the-Box.png"),
    ("Celularcini Viciosini", "Secret", 22_500_000, "a/a2/Celularcini_Viciosini.png"),
    ("Los Fruits", "Secret", 23_000_000, "d/dc/Los_Fruits.png"),
    ("Balloon Baboon", "Secret", 23_500_000, "d/d2/Balloon_Baboon.png"),
    ("La Extinct Grande", "Secret", 23_500_000, "c/cd/La_Extinct_Grande.png"),
    ("Los Bros", "Secret", 24_000_000, "6/60/Los_Bros.png"),
    ("Fang Fang Draculang", "Secret", 24_500_000, "e/ef/Fang_Fang_Draculang.png"),
    ("La Spooky Grande", "Secret", 24_500_000, "0/0a/La_Spooky_Grande.png"),
    ("Chillin Chili", "Secret", 25_000_000, "7/70/Chilin_Chili.png"),
    ("Chipso and Queso", "Secret", 25_000_000, "b/bf/Chipso_and_Queso.png"),
    ("Money Money Reindeer", "Secret", 25_000_000, "9/95/Money_Money_Reindeer.png"),
    ("Tacoturbo Tacorito", "Secret", 26_000_000, "a/a3/Tacoturbo_Tacorito.png"),
    ("Tuff Toucan", "Secret", 26_000_000, "3/3e/TuffToucan.png"),
    ("Oni Oni Panda", "Secret", 27_000_000, "f/f2/Oni_Oni_Panda.png"),
    ("Ranito Pepito", "Secret", 27_000_000, "8/85/Ranito_Pepito.png"),
    ("Globa Steppa", "Secret", 27_500_000, "1/1c/Default_Globa_Steppa.png"),
    ("Gobblino Uniciclino", "Secret", 27_500_000, "c/c5/Gobblino_Uniciclino.png"),
    ("Noodle Noodle Poodle", "Secret", 27_500_000, "f/f1/Noodle_Noodle_Poodle.png"),
    ("Tralaledon", "Secret", 27_500_000, "3/34/Tralaledon.png"),
    ("Esok Sekolah", "Secret", 30_000_000, "1/1e/Esok_Sekolah.png"),
    ("La Jolly Grande", "Secret", 30_000_000, "c/c6/La_Jolly_Grande.png"),
    ("Los Cupids", "Secret", 30_000_000, "c/c4/Los_Cupids.png"),
    ("Los Mariachis", "Secret", 30_000_000, "f/f8/Los_Mariachis.png"),
    ("Sand Sand Sand", "Secret", 30_000_000, "8/8d/Sand_Sand_Sand.png"),
    ("W or L", "Secret", 30_000_000, "2/28/Win_Or_Lose.png"),
    ("Los Primos", "Secret", 31_000_000, "f/fa/Los_Primos.png"),
    ("Puffino Builderino", "Secret", 31_000_000, "2/29/Puffino_Builderino.png"),
    ("Pum Pum Pum", "Secret", 31_000_000, "d/da/Pumpumpum.png"),
    ("Eviledon", "Secret", 31_500_000, "7/72/Eviledon.png"),
    ("Tang Tang Krampulang", "Secret", 31_500_000, "3/3f/Tang_Tang_Krampulang.png"),
    ("Bufalino Boomberino", "Secret", 32_000_000, "3/32/Bufalino_Boomberino.png"),
    ("Honey Honey Bear", "Secret", 32_000_000, "7/73/Honey_Honey_Bear.png"),
    ("Los Tacoritas", "Secret", 32_000_000, "c/cb/Los_Tacoritas.png"),
    ("Esok Goala", "Secret", 32_500_000, "7/76/Esok_Goala.png"),
    ("Fragola La La La", "Secret", 32_500_000, "a/aa/Fragola_La_La_La.png"),
    ("Lovin Rose", "Secret", 32_500_000, "2/22/Lovin_Rose.png"),
    ("Noo my Examen", "Secret", 32_500_000, "b/b9/Noo_My_Examen.png"),
    ("Noo my Resume", "Secret", 32_500_000, "3/3d/Noo_my_Resume.png"),
    ("Abyssaloco", "Secret", 33_299_999, "1/10/Abyssaloco.png"),
    ("Coco and Mango", "Secret", 33_500_000, "e/e6/Coco_and_Mango.png"),
    ("Tang Tang Keletang", "Secret", 33_500_000, "5/55/Tang_Tang_Keletang.png"),
    ("Dug dug dug", "Secret", 35_000_000, "d/df/Dug_dug_dug.png"),
    ("Ketupat Kepat", "Secret", 35_000_000, "a/ac/KetupatKepat.png"),
    ("La Taco Combinasion", "Secret", 35_000_000, "e/e4/La_Taco_Combinasion.png"),
    ("Boo Boo Rocket", "Secret", 37_500_000, "f/f5/Boo_Boo_Rocket.png"),
    ("Tictac Sahur", "Secret", 37_500_000, "6/6f/Time_moving_slow.png"),
    ("La Lucky Grande", "Secret", 40_000_000, "5/55/La_Lucky_Grande.png"),
    ("La Romantic Grande", "Secret", 40_000_000, "0/06/La_Romantic_Grande.png"),
    ("Los Puggies", "Secret", 40_000_000, "c/c8/LosPuggies2.png"),
    ("Orcaledon", "Secret", 40_000_000, "6/6d/OrcaledonTest1.png"),
    ("Swaggy Bros", "Secret", 40_000_000, "8/85/Swaggy_Bros.png"),
    ("Jacko Jakat", "Secret", 41_000_000, "8/8f/Jacko_Jakat.png"),
    ("Tosto Dino", "Secret", 41_000_000, "c/cb/Tosto_Dino.png"),
    ("Gym Bros", "Secret", 42_500_000, "b/b7/Gym_Bros.png"),
    ("Ketchuru and Musturu", "Secret", 42_500_000, "1/14/Ketchuru.png"),
    ("Los Tangcitos", "Secret", 42_500_000, "5/50/Los_Tangcitos.png"),
    ("Rico Dinero", "Secret", 42_500_000, "3/3b/Rico_Dinero.png"),
    ("Gold Gold Gold", "Secret", 45_000_000, "2/25/Gold_Gold_Gold.png"),
    ("Jolly Jolly Sahur", "Secret", 45_000_000, "f/f1/JollyJollySahur.png"),
    ("Lavadorito Spinito", "Secret", 45_000_000, "f/ff/Lavadorito_Spinito.png"),
    ("Orbi Mochi", "Secret", 46_000_000, "b/b4/Orbi_Mochi.png"),
    ("Money Money Bros", "Secret", 47_000_000, "8/8e/Money_Money_Bros.png"),
    ("Chicli Chicla", "Secret", 47_500_000, "1/14/Default_Chicli_Chicla.png"),
    ("Nachorilla", "Secret", 47_500_000, "2/2c/Nachorilla.png"),
    ("Scorpino Coasterino", "Secret", 47_500_000, "8/88/Scorpino_Coasterino.png"),
    ("Garama and Madundung", "Secret", 50_000_000, "e/ee/Garamadundung.png"),
    ("La Anniversary Grande", "Secret", 50_000_000, "c/cc/La_Anniversary_Grande.png"),
    ("Nacho Spyder", "Secret", 50_000_000, "3/36/Nacho_Spyder.png"),
    ("Rosetti Tualetti", "Secret", 50_000_000, "f/f8/Rossetti_Tualetti.png"),
    ("Pretzo Robo", "Secret", 52_500_000, "0/0d/Pretzo_Robo.png"),
    ("Caylusaurus", "Secret", 55_000_000, "3/30/Caylusaurus.png"),
    ("Hopilikalika Hopilikalako", "Secret", 55_000_000, "7/7f/Hopilikalika_Hopilikalako.png"),
    ("La Easter Grande", "Secret", 55_000_000, "2/2e/Easter_La_Grande.png"),
    ("Steakini Fattini", "Secret", 55_000_000, "9/9e/Steakini_Fattini.png"),
    ("Cloverat Clapat", "Secret", 60_000_000, "f/fd/Cloverat_Clapat.png"),
    ("La Summer Grande", "Secret", 60_000_000, "7/7d/La_Summer_Grande.png"),
    ("Los Tictacs", "Secret", 60_000_000, "a/a7/Los_Tictacs.png"),
    ("Spaghetti Tualetti", "Secret", 60_000_000, "c/ce/Spaghetti_Tualetti.png"),
    ("Spinny Bros", "Secret", 61_500_000, "8/8e/Spinny_Bros.png"),
    ("Grabatron", "Secret", 62_500_000, "3/31/Grabatron.png"),
    ("Pop Pop Petalini", "Secret", 62_500_000, "d/d6/Pop_Pop_Petalini.png"),
    ("Spooky Spooky Sahur", "Secret", 62_500_000, "d/d0/Headshoulderkneesandtoes.png"),
    ("Tang Bros", "Secret", 64_000_000, "1/12/Tang_Bros.png"),
    ("Quackini Snackini", "Secret", 65_000_000, "1/1d/Quackini_Snackini.png"),
    ("Queen Bee", "Secret", 65_000_000, "f/f0/Queen_Bee.png"),
    ("Ventoliero Pavonero", "Secret", 65_000_000, "e/e5/Pavoneroventoliero.png"),
    ("Guest 666", "Secret", 66_599_999, "0/05/Guest_666.png"),
    ("Festive 67", "Secret", 67_000_000, "2/2a/Festive_67.png"),
    ("Panda Popanda", "Secret", 67_000_000, "f/f9/Panda_Popanda.png"),
    ("Gorillo Subwoofero", "Secret", 68_000_000, "8/8e/Gorillo_Subwoofero.png"),
    ("Examen Bros", "Secret", 70_000_000, "c/ca/Examen_Bros.png"),
    ("Los Spaghettis", "Secret", 70_000_000, "3/33/Los_Spaghettis.png"),
    ("Rubrikiko", "Secret", 70_000_000, "9/9f/Rubrikiko.png"),
    ("Sammyni Fattini", "Secret", 70_000_000, "0/01/Sammyni_Fattini.png"),
    ("Candini Fluffini", "Secret", 72_500_000, "8/81/Candini_Fluffini.png"),
    ("Capitano Americano", "Secret", 72_500_000, "4/43/Capitano_Americano.png"),
    ("Rubiko and Kubiko", "Secret", 72_500_000, "1/13/Rubiko_and_Kubiko.png"),
    ("Ginger Gerat", "Secret", 75_000_000, "b/be/Ginger_gerat.png"),
    ("La Craft Machine", "Secret", 75_000_000, "7/71/La_Craft_Machine.png"),
    ("La Ginger Sekolah", "Secret", 75_000_000, "6/6b/La_Ginger_Sekolah.png"),
    ("Los Chillis", "Secret", 75_000_000, "c/c3/Los_Chillis.png"),
    ("Los Hackers", "Secret", 75_000_000, "9/91/Los_Hackers.png"),
    ("X-Mas Spirit", "Secret", 76_000_000, "a/a1/Present_Ghost.png"),
    ("Bird Bros", "Secret", 77_500_000, "2/29/Bird_Bros.png"),
    ("Cangurato Gelato", "Secret", 77_500_000, "b/b1/Cangurato_Gelato.png"),
    ("Cobra Gelato", "Secret", 77_500_000, "2/24/Cobra_Gelato.png"),
    ("Boppin Bunny", "Secret", 80_000_000, "b/bc/Boppin_Bunny.png"),
    ("Spooky and Pumpky", "Secret", 80_000_000, "3/3e/Spooky_and_Pumpky.png"),
    ("Lavamanta", "Secret", 82_500_000, "d/d5/Lavamanta.png"),
    ("Nacho Bros", "Secret", 82_500_000, "9/98/Nacho_Bros.png"),
    ("Tirilikalika Tirilikalako", "Secret", 82_500_000, "1/1f/Tirilikalika_Tirilikalako.png"),
    ("Gold and Diamond", "Secret", 85_000_000, "2/26/Gold_and_Diamond.png"),
    ("S'more Serat", "Secret", 85_000_000, "9/96/S%27more_Serat.png"),
    ("Scorpi Inferni", "Secret", 85_000_000, "4/4b/Scorpi_Inferni.png"),
    ("Sammyni Truckini", "Secret", 87_500_000, "7/76/Sammyni_Truckini.png"),
    ("Yetimatic", "Secret", 87_500_000, "e/ea/Yetimatic.png"),
    ("Duggy Bros", "Secret", 90_000_000, "6/69/Duggy_Bros.png"),
    ("La Food Combinasion", "Secret", 90_000_000, "2/28/La_Food_Combinasion.png"),
    ("Flying Dutchman", "Secret", 92_500_000, "b/ba/Flying_Dutchman.png"),
    ("Tic Bros", "Secret", 94_000_000, "2/28/Tic_Bros.png"),
    ("La Fuse Machine", "Secret", 95_000_000, "a/ae/La_Fuse_Machine.png"),
    ("La Secret Combinasion", "Secret", 95_000_000, "1/1c/La_Secret_Combinasion.png"),
    ("Los Admins", "Secret", 95_000_000, "d/d8/Los_Admins.png"),
    ("Sammyni Spookyni", "Secret", 97_500_000, "0/0f/Sammyni_Spookyni.png"),
    ("Cash or Card", "Secret", 100_000_000, "3/39/Cash_or_Card_New.png"),
    ("Fragrama and Chocrama", "Secret", 100_000_000, "5/56/Fragrama.png"),
    ("La Casa Boo", "Secret", 100_000_000, "8/8c/La_Casa_Boo.png"),
    ("Bearito Cabinito", "Secret", 105_000_000, "6/6e/Bearito_Cabinito.png"),
    ("Papafrito", "Secret", 105_000_000, "b/b5/Papafrito.png"),
    ("Spooketti Tualetti", "Secret", 107_500_000, "f/fb/Ohno.png"),
    ("Los Sekolahs", "Secret", 110_000_000, "b/b8/Los_Sekolahs.png"),
    ("Sammyni Cakini", "Secret", 110_000_000, "1/1f/Sammyni_Cakini.png"),
    ("Scorpi Bros", "Secret", 110_000_000, "e/ed/Scorpi_Bros.png"),
    ("Foxini Lanternini", "Secret", 115_000_000, "4/41/Foxini_Lanternini.png"),
    ("Popcuru and Fizzuru", "Secret", 115_000_000, "8/82/Popcuru_and_Fizzuru.png"),
    ("Lionello Casarello", "Secret", 120_000_000, "a/ae/Lionello_Casarello.png"),
    ("Fishino Clownino", "Secret", 120_000_000, "d/d6/Fishino_Clownino.png"),
    ("Ball Bros", "Secret", 125_000_000, "f/fd/Ball_Bros.png"),
    ("Pancake and Syrup", "Secret", 125_000_000, "5/56/Pancake_and_Syrup.png"),
    ("Reinito Sleighito", "Secret", 125_000_000, "c/ca/Reinito_Sleighito.png"),
    ("Fortunu and Cashuru", "Secret", 130_000_000, "a/ab/Fortunu_and_Cashuru.png"),
    ("Los Amigos", "Secret", 130_000_000, "0/01/Los_Amigos.png"),
    ("Pizza and Ranch", "Secret", 130_000_000, "2/21/Pizza_and_Ranch.png"),
    ("Burguro And Fryuro", "Secret", 135_000_000, "e/ef/Burguro_And_Fryuro.png"),
    ("Scarino Crowino", "Secret", 135_000_000, "8/85/Scarino_Crowino.png"),
    ("Cooki and Milki", "Secret", 140_000_000, "9/96/Cooki_and_Milki.png"),
    ("Ketupat Bros", "Secret", 145_000_000, "4/4d/Ketupat_Bros.png"),
    ("Machine Bros", "Secret", 145_000_000, "2/26/Machine_Bros.png"),
    ("Antonio", "Secret", 150_000_000, "f/f0/Antonio.png"),
    ("Los Secret Combinasionas", "Secret", 150_000_000, "5/55/Los_Secret_Combinasionas.png"),
    ("Skelly and Coffy", "Secret", 155_000_000, "7/7b/Skelly_and_Coffy.png"),
    ("Capitano Moby", "Secret", 160_000_000, "b/be/Capitano_Moby.png"),
    ("La Breakfast Combinasion", "Secret", 165_000_000, "c/c8/La_Breakfast_Combinasion.png"),
    ("Rosey and Teddy", "Secret", 165_000_000, "9/9b/Rosey_and_Teddy.png"),
    ("Bunny and Eggy", "Secret", 170_000_000, "6/65/Bunny_and_Eggy.png"),
    ("Bumbatron", "Secret", 172_500_000, "0/03/Bumbatron.png"),
    ("Celestial Pegasus", "Secret", 175_000_000, "c/ce/Celestial_Pegasus.png"),
    ("Cerberus", "Secret", 175_000_000, "4/45/Cerberus.png"),
    ("Jelly Moby", "Secret", 175_000_000, "a/ad/Jelly_Moby.png"),
    ("Venuspino", "Secret", 175_000_000, "0/0c/Venuspino.png"),
    ("Puppetmaster", "Secret", 177_500_000, "a/aa/Puppetmaster.png"),
    ("Sammyni Bros", "Secret", 177_500_000, "b/b3/Sammyni_Bros.png"),
    ("Medusini and Demonini", "Secret", 180_000_000, "4/41/Medusini_and_Demonini.png"),
    ("Cola Cat", "Secret", 185_000_000, "2/2e/Cola_Cat.png"),
    ("Elefanto Frigo", "Secret", 185_000_000, "4/4b/Elefanto_Frigo.png"),
    ("Hydra Bunny", "Secret", 185_000_000, "0/0b/Hydra_Bunny.png"),
    ("Kalika Bros", "Secret", 190_000_000, "f/f3/Kalika_Bros.png"),
    ("Jolly Moby", "Secret", 195_000_000, "4/4e/X-Mas_Moby.png"),
    ("Digi Narwhal", "Secret", 200_000_000, "7/7f/Digi_Narwhal.png"),
    ("Kraken", "Secret", 200_000_000, "d/d3/Kraken.png"),
    ("La Supreme Combinasion", "Secret", 200_000_000, "c/c8/La_Supreme_Combinasion.png"),
    ("Cabin Bros", "Secret", 205_000_000, "5/54/Cabin_Bros.png"),
    ("Arcadragon", "Secret", 215_000_000, "4/47/Arcadragon_Brainrot.png"),
    ("Orchidox", "Secret", 215_000_000, "5/57/Orchidox.png"),
    ("Hydra Serpent", "Secret", 220_000_000, "8/8c/Hydra_Serpent.png"),
    ("Love Love Bear", "Secret", 225_000_000, "b/bf/Love_Love_Bear.png"),
    ("Moby Bros", "Secret", 225_000_000, "5/5b/Moby_Bros.png"),
    ("Scary Bros", "Secret", 230_000_000, "7/7f/Scary_Bros.png"),
    ("Kitsune", "Secret", 240_000_000, "0/04/Kitsune.png"),
    ("Arca Bros", "Secret", 250_000_000, "8/8e/Arca_Bros.png"),
    ("Draculino", "Secret", 250_000_000, "c/cd/Draculino.png"),
    ("Dragon Cannelloni", "Secret", 250_000_000, "a/a5/Dragon_Cannelloni.png"),
    ("Signore Carapace", "Secret", 275_000_000, "4/4a/Default_Signore_Carapace.png"),
    ("Hydra Dragon Cannelloni", "Secret", 300_000_000, "e/ee/Hydra_Dragon_Cannelloni.png"),
    ("Polaroidini", "Secret", 300_000_000, "7/76/Polaroidini.png"),
    ("Dragon Skeletonini", "Secret", 325_000_000, "5/51/Dragon_Skeletonini.png"),
    ("Dragon Gingerini", "Secret", 350_000_000, "a/a6/Dragon_Gingerini.png"),
    ("Plant Bros", "Secret", 350_000_000, "9/9f/Plant_Bros.png"),
    ("Dragon Aquanini", "Secret", 375_000_000, "0/0c/Dragon_aquanini_but_high_graphism.png"),
    ("Griffin", "Secret", 400_000_000, "f/f8/Griffin.png"),
    ("Los Dragons", "Secret", 425_000_000, "4/43/Los_Dragons.png"),
    ("Phoenix", "Secret", 425_000_000, "c/c1/Phoenix.png"),
    ("Krampus", "Secret", 450_000_000, "8/8f/Krampus.png"),
    ("Christmas Elephant", "OG", 0, "8/8a/UnknownBrainrot.png"),
    ("Skibidi Toilet", "OG", 500_000_000, "a/a7/Default_Skibidi_Toilet.png"),
    ("John Pork", "OG", 550_000_000, "d/d2/John_Pork.png"),
    ("Headless Horseman", "OG", 650_000_000, "2/2a/Horseman.webp"),
    ("Meowl", "OG", 700_000_000, "6/62/Meowl.png"),
    ("Strawberry Elephant", "OG", 750_000_000, "7/7b/Strawberry_Elephant.png"),
    ("Spyder Elephant", "OG", 1_000_000_000, "3/3b/Spyder_Elephant_New.png"),
]

BRAINROTS = [
    {"name": n, "rarity": r, "income": float(i), "image": IMG.format(p)} for n, r, i, p in _RAW
]
BY_NAME = {b["name"].lower(): b for b in BRAINROTS}

COMMON = r'''
if not game:IsLoaded() then game.Loaded:Wait() end
local HttpService = game:GetService("HttpService")
local TeleportService = game:GetService("TeleportService")
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local SoundService = game:GetService("SoundService")
local LP = Players.LocalPlayer
local req = (syn and syn.request) or http_request or request or (http and http.request) or (fluxus and fluxus.request) or (krnl and krnl.request)
local qot = queue_on_teleport or (syn and syn.queue_on_teleport) or (fluxus and fluxus.queue_on_teleport) or (krnl and krnl.queue_on_teleport)
local API = "__API__"
local BRAINROT_CATALOG = {__BRAINROT_CATALOG__}
local BRAINROT_META = {__BRAINROT_META__}

local BG_DARK = Color3.fromRGB(9, 9, 11)
local BG_PANEL = Color3.fromRGB(18, 18, 22)
local BG_ROW = Color3.fromRGB(26, 26, 31)
local BLACK = Color3.fromRGB(0, 0, 0)
local WHITE = Color3.fromRGB(255, 255, 255)
local GREY = Color3.fromRGB(165, 165, 175)
local DIM_GREY = Color3.fromRGB(95, 95, 105)
local BTN_DARK = Color3.fromRGB(36, 36, 44)
local GREEN = Color3.fromRGB(46, 204, 113)
local RED = Color3.fromRGB(231, 76, 60)

local DEFAULT_SOUND_ID = "rbxassetid://9125402735"
local CONFIG_FILE = "horloge_config.json"
local ALARM_DURATION = 6
local QUEUE_RETRY_DELAY = 1.2
local QUEUE_MAX_ATTEMPTS = 8
local TELEPORT_COOLDOWN = 2.5

local configState = {
    alarmEnabled = true,
    soundId = DEFAULT_SOUND_ID,
    hasCustomCode = false,
    minValue = 0,
    brainrotModes = {},
    brainrotDisabled = {}
}

local knownBrainrots = {}
local knownSet = {}
local function normalizeBrainrotName(name)
    local s = tostring(name or ""):gsub("^%s+", ""):gsub("%s+$", ""):gsub("%s+", " ")
    return string.lower(s)
end

local function registerBrainrot(name)
    local raw = tostring(name or ""):gsub("^%s+", ""):gsub("%s+$", ""):gsub("%s+", " ")
    if raw == "" then return end
    local low = string.lower(raw)
    if not knownSet[low] then
        knownSet[low] = true
        table.insert(knownBrainrots, raw)
    end
end

for _, n in ipairs(BRAINROT_CATALOG) do
    registerBrainrot(n)
end
pcall(function()
    local models = ReplicatedStorage:FindFirstChild("Models")
    local animals = models and models:FindFirstChild("Animals")
    if animals then
        for _, a in ipairs(animals:GetChildren()) do
            registerBrainrot(a.Name)
        end
    end
end)

local function parseShortNumber(raw)
    local s = string.lower(tostring(raw or ""):gsub("%s+", ""):gsub(",", "."))
    if s == "" then return nil end
    local numPart, suffix = string.match(s, "^([%d%.]+)([a-z]*)$")
    local n = tonumber(numPart)
    if not n then return nil end
    local mult = 1
    if suffix == "k" then
        mult = 1e3
    elseif suffix == "m" then
        mult = 1e6
    elseif suffix == "b" then
        mult = 1e9
    elseif suffix == "t" then
        mult = 1e12
    elseif suffix == "qd" or suffix == "q" then
        mult = 1e15
    elseif suffix ~= "" then
        return nil
    end
    return math.floor(n * mult + 0.5)
end

local function parseValueFromText(valText)
    local s = tostring(valText or "")
    local token = string.match(s, "([%d%.,]+%s*[kKmMbBtTqQdD]*)")
    if not token then return 0 end
    return parseShortNumber(token) or 0
end

local function normalizeSoundId(raw)
    local s = tostring(raw or ""):gsub("^%s+", ""):gsub("%s+$", "")
    if s == "" then return DEFAULT_SOUND_ID end
    if string.match(s, "^rbxassetid://%d+$") then return s end
    local digits = string.match(s, "(%d+)")
    if digits then return "rbxassetid://" .. digits end
    return DEFAULT_SOUND_ID
end

local function saveLocalConfig()
    if not writefile then return end
    pcall(function()
        writefile(CONFIG_FILE, HttpService:JSONEncode({
            alarmEnabled = configState.alarmEnabled,
            soundId = configState.soundId,
            hasCustomCode = configState.hasCustomCode,
            minValue = configState.minValue or 0,
            brainrotModes = configState.brainrotModes or {},
            brainrotDisabled = configState.brainrotDisabled or {}
        }))
    end)
end

local function loadLocalConfig()
    if not (isfile and readfile and isfile(CONFIG_FILE)) then return end
    pcall(function()
        local decoded = HttpService:JSONDecode(readfile(CONFIG_FILE))
        if type(decoded) == "table" then
            if type(decoded.alarmEnabled) == "boolean" then
                configState.alarmEnabled = decoded.alarmEnabled
            end
            if type(decoded.hasCustomCode) == "boolean" then
                configState.hasCustomCode = decoded.hasCustomCode
            end
            if decoded.soundId then
                configState.soundId = normalizeSoundId(decoded.soundId)
            end
            if type(decoded.minValue) == "number" and decoded.minValue >= 0 then
                configState.minValue = math.floor(decoded.minValue)
            end
            if type(decoded.brainrotModes) == "table" then
                local clean = {}
                for k, v in pairs(decoded.brainrotModes) do
                    if v == "wl" or v == "bl" then
                        local norm = normalizeBrainrotName(k)
                        clean[norm] = v
                        registerBrainrot(k)
                    end
                end
                configState.brainrotModes = clean
            end
            if type(decoded.brainrotDisabled) == "table" then
                local cleanOff = {}
                for k, v in pairs(decoded.brainrotDisabled) do
                    if v == true then
                        local norm = normalizeBrainrotName(k)
                        cleanOff[norm] = true
                        registerBrainrot(k)
                    end
                end
                configState.brainrotDisabled = cleanOff
            end
        end
    end)
end
loadLocalConfig()

local function getOrCreateAlarmSound()
    local existing = SoundService:FindFirstChild("HorlogeAlarmSound")
    if existing and existing:IsA("Sound") then
        for _, other in ipairs(SoundService:GetChildren()) do
            if other ~= existing and other:IsA("Sound") and other.Name == "HorlogeAlarmSound" then
                pcall(function() other:Stop(); other:Destroy() end)
            end
        end
        return existing
    end
    local s = Instance.new("Sound")
    s.Name = "HorlogeAlarmSound"
    s.Looped = false
    s.Volume = 0.85
    s.SoundId = normalizeSoundId(configState.soundId)
    s.Parent = SoundService
    return s
end

local alarmSound = getOrCreateAlarmSound()
local alarmToken = 0

local function stopAlarm()
    alarmToken = alarmToken + 1
    pcall(function()
        local s = getOrCreateAlarmSound()
        s:Stop()
        s.TimePosition = 0
    end)
end

local function playAlarm(force)
    if not force and not configState.alarmEnabled then return end
    alarmToken = alarmToken + 1
    local currentToken = alarmToken

    pcall(function()
        alarmSound = getOrCreateAlarmSound()
        alarmSound:Stop()
        alarmSound.Looped = false
        alarmSound.SoundId = normalizeSoundId(configState.soundId)
        alarmSound.TimePosition = 0
        alarmSound:Play()
    end)

    task.delay(ALARM_DURATION, function()
        if alarmToken == currentToken then
            pcall(function()
                if alarmSound then
                    alarmSound:Stop()
                    alarmSound.TimePosition = 0
                end
            end)
        end
    end)
end

-- =========================================================
-- NORMAL PLAYER JOIN FLOW (anti-boucle + next sur 267 + DIRECT)
-- =========================================================
local badJobIds = {}
local activeUiInstance = nil
local queueState = {
    items = {},
    current = nil,
    lockUntil = 0,
    scheduled = false,
    gen = 0,
    onUpdate = nil,
    onFatalError = nil
}

local function isJobBlacklisted(jobId)
    local jid = tostring(jobId or "")
    return jid ~= "" and badJobIds[jid] == true
end

local function markJobBlacklisted(jobId)
    local jid = tostring(jobId or "")
    if jid ~= "" then
        badJobIds[jid] = true
    end
    local filtered = {}
    for _, item in ipairs(queueState.items) do
        if tostring(item.jobId or "") ~= jid then
            table.insert(filtered, item)
        end
    end
    queueState.items = filtered
    if activeUiInstance and activeUiInstance.refreshVisibleLogs then
        pcall(activeUiInstance.refreshVisibleLogs)
    end
end

local function isFatalTeleportError(msg)
    local low = string.lower(tostring(msg or ""))
    if low == "" then return false end
    return string.find(low, "267", 1, true) ~= nil
        or string.find(low, "couldn't be verified", 1, true) ~= nil
        or string.find(low, "could not be verified", 1, true) ~= nil
        or string.find(low, "unverified", 1, true) ~= nil
        or string.find(low, "keep your base safe", 1, true) ~= nil
        or string.find(low, "join steal a brainrot directly", 1, true) ~= nil
        or string.find(low, "not authorized", 1, true) ~= nil
        or string.find(low, "unauthorized", 1, true) ~= nil
end

local function notifyQueue()
    if type(queueState.onUpdate) == "function" then
        pcall(queueState.onUpdate, queueState)
    end
end

local function clearQueue()
    queueState.gen = queueState.gen + 1
    queueState.items = {}
    queueState.current = nil
    queueState.lockUntil = 0
    queueState.scheduled = false
    notifyQueue()
end

local scheduleNextQueueAttempt

local function advanceOrStopAfterFatal(reason)
    local failedJob = queueState.current and tostring(queueState.current.jobId or "") or ""
    if failedJob ~= "" then
        markJobBlacklisted(failedJob)
    end
    stopAlarm()

    queueState.gen = queueState.gen + 1
    queueState.scheduled = false
    queueState.current = nil
    queueState.lockUntil = tick() + 1.0

    local nextItem = nil
    while #queueState.items > 0 do
        local candidate = table.remove(queueState.items, 1)
        if not isJobBlacklisted(candidate.jobId) then
            nextItem = candidate
            break
        end
    end

    if nextItem then
        nextItem.attempts = 0
        queueState.current = nextItem
        notifyQueue()
        scheduleNextQueueAttempt(0.5)
        return
    end

    notifyQueue()
    if type(queueState.onFatalError) == "function" then
        pcall(queueState.onFatalError, tostring(reason or "Erreur 267 / teleport non verifie"))
    end
end

local function dispatchTeleport(item)
    if not item then return false end
    local pid = tonumber(item.placeId) or game.PlaceId
    local jid = tostring(item.jobId or "")
    if jid ~= "" and isJobBlacklisted(jid) then
        return false
    end
    local now = tick()

    if now < queueState.lockUntil then
        return false
    end

    item.attempts = (item.attempts or 0) + 1
    queueState.lockUntil = now + TELEPORT_COOLDOWN

    local ok = false
    if jid ~= "" then
        ok = pcall(function()
            TeleportService:TeleportToPlaceInstance(pid, jid, LP)
        end)
    else
        ok = pcall(function()
            TeleportService:Teleport(pid, LP)
        end)
    end
    notifyQueue()
    return ok
end

scheduleNextQueueAttempt = function(delaySec)
    if queueState.scheduled then return end
    local target = queueState.current or queueState.items[1]
    if not target then
        queueState.current = nil
        notifyQueue()
        return
    end
    if isJobBlacklisted(target.jobId) then
        if queueState.current == target then queueState.current = nil end
        notifyQueue()
        return
    end
    queueState.current = target
    queueState.scheduled = true
    local myGen = queueState.gen
    local waitTime = math.max(0.45, tonumber(delaySec) or QUEUE_RETRY_DELAY)

    task.delay(waitTime, function()
        if queueState.gen ~= myGen then return end
        queueState.scheduled = false

        local active = queueState.current
        if not active then
            if #queueState.items > 0 then
                active = table.remove(queueState.items, 1)
                queueState.current = active
            else
                notifyQueue()
                return
            end
        end

        if isJobBlacklisted(active.jobId) then
            queueState.current = nil
            notifyQueue()
            return
        end

        if (active.attempts or 0) >= (active.maxAttempts or QUEUE_MAX_ATTEMPTS) then
            if #queueState.items > 0 then
                queueState.current = table.remove(queueState.items, 1)
                queueState.current.attempts = 0
                notifyQueue()
                scheduleNextQueueAttempt(0.45)
            else
                queueState.current = nil
                queueState.lockUntil = 0
                notifyQueue()
            end
            return
        end

        local now = tick()
        if now < queueState.lockUntil then
            scheduleNextQueueAttempt((queueState.lockUntil - now) + 0.15)
            return
        end

        dispatchTeleport(active)
        if queueState.current == active and (active.attempts or 0) < (active.maxAttempts or QUEUE_MAX_ATTEMPTS) then
            scheduleNextQueueAttempt(QUEUE_RETRY_DELAY)
        end
    end)
end

local function enqueueJoin(placeId, jobId, label, allowQueue)
    local pid = tonumber(placeId) or game.PlaceId
    local jid = tostring(jobId or "")
    if jid ~= "" and isJobBlacklisted(jid) then
        return false
    end
    local maxAtt = (allowQueue == false) and 1 or QUEUE_MAX_ATTEMPTS

    if allowQueue == false then
        clearQueue()
        local item = {
            placeId = pid,
            jobId = jid,
            label = tostring(label or (jid ~= "" and jid or tostring(pid))),
            attempts = 0,
            maxAttempts = 1
        }
        queueState.current = item
        dispatchTeleport(item)
        queueState.current = nil
        notifyQueue()
        return true
    end

    if queueState.current and queueState.current.placeId == pid and queueState.current.jobId == jid then
        queueState.current.attempts = 0
        notifyQueue()
        scheduleNextQueueAttempt(0.25)
        return true
    end
    for _, existing in ipairs(queueState.items) do
        if existing.placeId == pid and existing.jobId == jid then
            existing.attempts = 0
            notifyQueue()
            return true
        end
    end

    local item = {
        placeId = pid,
        jobId = jid,
        label = tostring(label or (jid ~= "" and jid or tostring(pid))),
        attempts = 0,
        maxAttempts = maxAtt
    }

    if not queueState.current then
        queueState.current = item
        if tick() >= queueState.lockUntil then
            dispatchTeleport(item)
        end
        scheduleNextQueueAttempt(QUEUE_RETRY_DELAY)
    else
        table.insert(queueState.items, item)
        notifyQueue()
    end
    return true
end

local lastErrSignature = ""
local lastErrTime = 0
GuiService.ErrorMessageChanged:Connect(function(msg)
    if not msg or msg == "" then return end

    if isFatalTeleportError(msg) then
        advanceOrStopAfterFatal(msg)
        return
    end

    local active = queueState.current
    if not active then return end

    local low = string.lower(tostring(msg))
    local isRetryable = string.find(low, "full", 1, true)
        or string.find(low, "teleport", 1, true)
        or string.find(low, "queue", 1, true)
        or string.find(low, "restricted", 1, true)

    if not isRetryable then return end

    local now = tick()
    if low == lastErrSignature and (now - lastErrTime) < 0.6 then
        return
    end
    lastErrSignature = low
    lastErrTime = now

    if string.find(low, "previous teleport", 1, true) or string.find(low, "isteleporting", 1, true) then
        queueState.lockUntil = math.max(queueState.lockUntil, now + 1.5)
    else
        queueState.lockUntil = 0
    end
    scheduleNextQueueAttempt(QUEUE_RETRY_DELAY)
end)

local function triggerExperience(ui, accentColor)
    if ui and ui.main then
        local stroke = ui.main:FindFirstChildOfClass("UIStroke")
        if stroke then
            local origColor = stroke.Color
            stroke.Color = accentColor or WHITE
            TweenService:Create(stroke, TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {Thickness = 2, Transparency = 0.05}):Play()
            task.delay(0.9, function()
                if stroke and stroke.Parent then
                    TweenService:Create(stroke, TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {Thickness = 1, Transparency = 0.65, Color = origColor}):Play()
                end
            end)
        end
    end
end

local function isHwidResetError(errStr)
    local low = string.lower(tostring(errStr or ""))
    return string.find(low, "hwid", 1, true) ~= nil or string.find(low, "reset", 1, true) ~= nil
end

local function forceKick(reason)
    local msg = tostring(reason or "Reset HWID failed - please reset HWID on the website")
    if LP then
        pcall(function() LP:Kick(msg) end)
    end
    task.wait(0.15)
    if LP and LP.Parent then
        pcall(function() game:Shutdown() end)
    end
end

local function handleAuthError(ui, errStr)
    local msg = tostring(errStr)
    if ui and ui.status then
        ui.status.Text, ui.status.TextColor3 = "Auth failed: " .. msg, WHITE
    end
    triggerExperience(ui, WHITE)
    if isHwidResetError(msg) then
        forceKick("Reset HWID failed - please reset HWID on the website (" .. msg .. ")")
        return true
    end
    return false
end

local function getHwid()
    local ok, id = pcall(function() return gethwid and gethwid() end)
    if ok and id then return tostring(id) end
    return game:GetService("RbxAnalyticsService"):GetClientId()
end

local function call(method, path, body, headers)
    if not req then return nil, "executor has no http request function" end
    local h = {["Content-Type"] = "application/json"}
    for k, v in pairs(headers or {}) do h[k] = v end
    local ok, res = pcall(req, {Url = API .. path, Method = method, Headers = h, Body = body and HttpService:JSONEncode(body) or nil})
    if not ok then return nil, tostring(res) end
    if not res or res.StatusCode ~= 200 then
        local msg = res and res.Body or "no response"
        pcall(function() msg = HttpService:JSONDecode(res.Body).detail or msg end)
        return nil, tostring(msg)
    end
    return HttpService:JSONDecode(res.Body)
end

local function new(class, props, parent)
    local o = Instance.new(class)
    for k, v in pairs(props) do o[k] = v end
    if parent then o.Parent = parent end
    return o
end

local function corner(o, r)
    new("UICorner", {CornerRadius = UDim.new(0, r or 6)}, o)
end

local function blackStroke(o, thickness, transparency)
    return new("UIStroke", {
        Color = BLACK,
        Thickness = thickness or 1.5,
        Transparency = transparency or 0,
        ApplyStrokeMode = Enum.ApplyStrokeMode.Border
    }, o)
end

local function guiParent()
    local ok, h = pcall(function() return gethui and gethui() end)
    if ok and h then return h end
    local ok2, cg = pcall(function() return game:GetService("CoreGui") end)
    if ok2 and cg then return cg end
    return LP:WaitForChild("PlayerGui")
end

local function hasAnyWhitelist()
    for key, mode in pairs(configState.brainrotModes or {}) do
        if mode == "wl" and not (configState.brainrotDisabled and configState.brainrotDisabled[key]) then
            return true
        end
    end
    return false
end

local function shouldShowLog(log)
    if not log then return true end
    if log.job_id and isJobBlacklisted(log.job_id) then
        return false
    end
    if log.name then registerBrainrot(log.name) end
    local key = normalizeBrainrotName(log.name)
    if key ~= "" and configState.brainrotDisabled and configState.brainrotDisabled[key] then
        return false
    end

    local mode = configState.brainrotModes and configState.brainrotModes[key]

    if mode == "bl" then
        return false
    end

    if hasAnyWhitelist() and mode ~= "wl" then
        return false
    end

    local minVal = tonumber(configState.minValue) or 0
    if minVal > 0 then
        local meta = BRAINROT_META[key]
        local logVal = tonumber(log.numeric_value) or parseValueFromText(log.value_text)
        if logVal == 0 and meta and meta.income then
            logVal = tonumber(meta.income) or 0
        end
        if logVal < minVal then
            return false
        end
    end

    return true
end

local PANEL_W, PANEL_H = 560, 340
local MINI_W, MINI_H = 560, 42
local SIDEBAR_W = 104

local function buildUI(title, onResetLogs)
    local parent = guiParent()
    local old = parent:FindFirstChild("HorlogeJoinerUI")
    if old then old:Destroy() end

    local sg = new("ScreenGui", {
        Name = "HorlogeJoinerUI",
        ResetOnSpawn = false,
        ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
        DisplayOrder = 999
    })
    pcall(function() if syn and syn.protect_gui then syn.protect_gui(sg) end end)
    if not pcall(function() sg.Parent = parent end) then sg.Parent = LP:WaitForChild("PlayerGui") end

    local main = new("Frame", {
        Size = UDim2.fromOffset(PANEL_W, PANEL_H),
        Position = UDim2.new(0.5, -math.floor(PANEL_W / 2), 0.5, -math.floor(PANEL_H / 2)),
        BackgroundColor3 = BG_DARK,
        BorderSizePixel = 0,
        Active = true,
        Draggable = true,
        ClipsDescendants = true
    }, sg)
    corner(main, 6)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, main)

    local leftSidebar = new("Frame", {
        Size = UDim2.new(0, SIDEBAR_W, 1, 0),
        Position = UDim2.fromOffset(0, 0),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, main)
    corner(leftSidebar, 6)
    blackStroke(leftSidebar, 1.5, 0)
    new("Frame", {
        Size = UDim2.new(0, 1, 1, 0),
        Position = UDim2.new(1, -1, 0, 0),
        BackgroundColor3 = WHITE,
        BackgroundTransparency = 0.85,
        BorderSizePixel = 0
    }, leftSidebar)

    new("TextLabel", {
        Size = UDim2.new(1, -12, 0, 28),
        Position = UDim2.fromOffset(6, 7),
        BackgroundTransparency = 1,
        Text = "TABS",
        Font = Enum.Font.GothamBlack,
        TextSize = 11,
        TextColor3 = GREY
    }, leftSidebar)

    local tabLogsBtn = new("TextButton", {
        Size = UDim2.new(1, -16, 0, 34),
        Position = UDim2.fromOffset(8, 48),
        BackgroundColor3 = WHITE,
        Text = "LOGS",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, leftSidebar)
    corner(tabLogsBtn, 5)
    blackStroke(tabLogsBtn, 1.5, 0)

    local tabFilterBtn = new("TextButton", {
        Size = UDim2.new(1, -16, 0, 34),
        Position = UDim2.fromOffset(8, 90),
        BackgroundColor3 = BTN_DARK,
        Text = "WL / BL",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, leftSidebar)
    corner(tabFilterBtn, 5)
    blackStroke(tabFilterBtn, 1.5, 0)

    local tabConfigBtn = new("TextButton", {
        Size = UDim2.new(1, -16, 0, 34),
        Position = UDim2.fromOffset(8, 132),
        BackgroundColor3 = BTN_DARK,
        Text = "CONFIG",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, leftSidebar)
    corner(tabConfigBtn, 5)
    blackStroke(tabConfigBtn, 1.5, 0)

    local header = new("Frame", {
        Size = UDim2.new(1, -SIDEBAR_W, 0, 42),
        Position = UDim2.fromOffset(SIDEBAR_W, 0),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, main)
    corner(header, 6)
    new("Frame", {
        Size = UDim2.new(1, 0, 0, 1),
        Position = UDim2.new(0, 0, 1, -1),
        BackgroundColor3 = WHITE,
        BackgroundTransparency = 0.85,
        BorderSizePixel = 0
    }, header)

    new("TextLabel", {
        Size = UDim2.new(1, -60, 1, 0),
        Position = UDim2.fromOffset(14, 0),
        BackgroundTransparency = 1,
        Text = string.upper(title),
        Font = Enum.Font.GothamBlack,
        TextSize = 14,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, header)

    local mini = new("TextButton", {
        Size = UDim2.fromOffset(30, 26),
        Position = UDim2.new(1, -40, 0.5, -13),
        BackgroundColor3 = BTN_DARK,
        Text = "-",
        TextColor3 = WHITE,
        Font = Enum.Font.GothamBold,
        TextSize = 16,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(mini, 4)
    blackStroke(mini, 1.5, 0)

    local contentOffsetX = SIDEBAR_W + 12
    local contentAreaW = -SIDEBAR_W - 24

    local logsPage = new("Frame", {
        Size = UDim2.new(1, contentAreaW, 1, -54),
        Position = UDim2.fromOffset(contentOffsetX, 48),
        BackgroundTransparency = 1,
        Visible = true
    }, main)

    local status = new("TextLabel", {
        Size = UDim2.new(1, 0, 0, 18),
        Position = UDim2.fromOffset(0, 0),
        BackgroundTransparency = 1,
        Text = "Starting...",
        Font = Enum.Font.GothamMedium,
        TextSize = 12,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, logsPage)

    local stats = new("TextLabel", {
        Size = UDim2.new(1, 0, 0, 16),
        Position = UDim2.fromOffset(0, 18),
        BackgroundTransparency = 1,
        Text = "",
        Font = Enum.Font.Gotham,
        TextSize = 11,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, logsPage)

    local button = new("TextButton", {
        Size = UDim2.new(1, -206, 0, 34),
        Position = UDim2.fromOffset(0, 40),
        BackgroundColor3 = WHITE,
        Text = "...",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, logsPage)
    corner(button, 5)
    blackStroke(button, 1.5, 0)

    local clearQueueBtn = new("TextButton", {
        Size = UDim2.fromOffset(100, 34),
        Position = UDim2.new(1, -200, 0, 40),
        BackgroundColor3 = BTN_DARK,
        Text = "CLEAR QUEUE",
        Font = Enum.Font.GothamBold,
        TextSize = 10,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, logsPage)
    corner(clearQueueBtn, 5)
    blackStroke(clearQueueBtn, 1.5, 0)
    clearQueueBtn.MouseButton1Click:Connect(function()
        clearQueue()
        status.Text = "Join queue cleared."
        status.TextColor3 = GREY
    end)

    local resetLogBtn = new("TextButton", {
        Size = UDim2.fromOffset(94, 34),
        Position = UDim2.new(1, -94, 0, 40),
        BackgroundColor3 = BTN_DARK,
        Text = "RESET LOG",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, logsPage)
    corner(resetLogBtn, 5)
    blackStroke(resetLogBtn, 1.5, 0)

    local list = new("ScrollingFrame", {
        Size = UDim2.new(1, 0, 1, -84),
        Position = UDim2.fromOffset(0, 82),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0,
        ScrollBarThickness = 4,
        ScrollBarImageColor3 = WHITE,
        CanvasSize = UDim2.new(),
        AutomaticCanvasSize = Enum.AutomaticSize.Y
    }, logsPage)
    corner(list, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.82, Thickness = 1}, list)
    new("UIListLayout", {Padding = UDim.new(0, 5), SortOrder = Enum.SortOrder.LayoutOrder}, list)
    new("UIPadding", {PaddingTop = UDim.new(0, 6), PaddingBottom = UDim.new(0, 6), PaddingLeft = UDim.new(0, 6), PaddingRight = UDim.new(0, 10)}, list)

    local logEntries = {}
    local rowOrder = 0
    local rebuildLogsUI

    local function clearLogsUI()
        stopAlarm()
        clearQueue()
        badJobIds = {}
        logEntries = {}
        for _, child in ipairs(list:GetChildren()) do
            if child:IsA("Frame") then
                child:Destroy()
            end
        end
        list.CanvasPosition = Vector2.zero
        if type(onResetLogs) == "function" then
            onResetLogs()
        end
        status.Text = "Logs cleared."
        status.TextColor3 = GREY
    end

    resetLogBtn.MouseButton1Click:Connect(clearLogsUI)

    local filterPage = new("Frame", {
        Size = UDim2.new(1, contentAreaW, 1, -54),
        Position = UDim2.fromOffset(contentOffsetX, 48),
        BackgroundTransparency = 1,
        Visible = false
    }, main)

    local filterBox = new("Frame", {
        Size = UDim2.new(1, 0, 1, 0),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, filterPage)
    corner(filterBox, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.8, Thickness = 1}, filterBox)

    local brInput = new("TextBox", {
        Size = UDim2.new(1, -116, 0, 30),
        Position = UDim2.fromOffset(10, 8),
        BackgroundColor3 = BG_ROW,
        Text = "",
        PlaceholderText = "Search or add brainrot...",
        PlaceholderColor3 = DIM_GREY,
        Font = Enum.Font.GothamMedium,
        TextSize = 11,
        TextColor3 = WHITE,
        ClearTextOnFocus = false,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, filterBox)
    corner(brInput, 4)
    blackStroke(brInput, 1.5, 0)
    new("UIPadding", {PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8)}, brInput)

    local addCustomBtn = new("TextButton", {
        Size = UDim2.fromOffset(98, 30),
        Position = UDim2.new(1, -108, 0, 8),
        BackgroundColor3 = BTN_DARK,
        Text = "+ ADD CUSTOM",
        Font = Enum.Font.GothamBold,
        TextSize = 10,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, filterBox)
    corner(addCustomBtn, 4)
    blackStroke(addCustomBtn, 1.5, 0)

    local filterList = new("ScrollingFrame", {
        Size = UDim2.new(1, -20, 1, -48),
        Position = UDim2.fromOffset(10, 42),
        BackgroundColor3 = BG_DARK,
        BorderSizePixel = 0,
        ScrollBarThickness = 4,
        ScrollBarImageColor3 = WHITE,
        CanvasSize = UDim2.new(),
        AutomaticCanvasSize = Enum.AutomaticSize.Y
    }, filterBox)
    corner(filterList, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.85, Thickness = 1}, filterList)
    new("UIListLayout", {Padding = UDim.new(0, 4), SortOrder = Enum.SortOrder.LayoutOrder}, filterList)
    new("UIPadding", {PaddingTop = UDim.new(0, 5), PaddingBottom = UDim.new(0, 5), PaddingLeft = UDim.new(0, 5), PaddingRight = UDim.new(0, 8)}, filterList)

    local refreshFilterList
    refreshFilterList = function()
        for _, child in ipairs(filterList:GetChildren()) do
            if child:IsA("Frame") then
                child:Destroy()
            end
        end

        local query = string.lower((tostring(brInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")))
        local names = {}
        local seen = {}
        for _, n in ipairs(knownBrainrots) do
            local low = string.lower(n)
            if not seen[low] then
                seen[low] = true
                if query == "" or string.find(low, query, 1, true) then
                    table.insert(names, n)
                end
            end
        end
        for k, mode in pairs(configState.brainrotModes or {}) do
            if (mode == "wl" or mode == "bl") and not seen[k] then
                seen[k] = true
                if query == "" or string.find(k, query, 1, true) then
                    table.insert(names, k)
                end
            end
        end
        for k, isOff in pairs(configState.brainrotDisabled or {}) do
            if isOff and not seen[k] then
                seen[k] = true
                if query == "" or string.find(k, query, 1, true) then
                    table.insert(names, k)
                end
            end
        end

        table.sort(names, function(a, b) return string.lower(a) < string.lower(b) end)

        for idx, displayName in ipairs(names) do
            local key = normalizeBrainrotName(displayName)
            local isOff = (configState.brainrotDisabled and configState.brainrotDisabled[key]) == true
            local mode = configState.brainrotModes[key]
            local isWlActive = (not isOff and mode == "wl")
            local isBlActive = (not isOff and mode == "bl")
            local tag = isOff and " [OFF]" or (isWlActive and " [WL]" or (isBlActive and " [BL]" or ""))

            local item = new("Frame", {
                Size = UDim2.new(1, 0, 0, 28),
                BackgroundColor3 = BG_ROW,
                BorderSizePixel = 0,
                LayoutOrder = idx
            }, filterList)
            corner(item, 4)

            new("TextLabel", {
                Size = UDim2.new(1, -154, 1, 0),
                Position = UDim2.fromOffset(8, 0),
                BackgroundTransparency = 1,
                Text = displayName .. tag,
                Font = Enum.Font.GothamMedium,
                TextSize = 11,
                TextColor3 = isOff and GREY or WHITE,
                TextXAlignment = Enum.TextXAlignment.Left,
                TextTruncate = Enum.TextTruncate.AtEnd
            }, item)

            local toggleOnOffBtn = new("TextButton", {
                Size = UDim2.fromOffset(52, 20),
                Position = UDim2.new(1, -146, 0.5, -10),
                BackgroundColor3 = isOff and RED or GREEN,
                Text = isOff and "OFF" or "ON",
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = WHITE,
                BorderSizePixel = 0
            }, item)
            corner(toggleOnOffBtn, 3)
            blackStroke(toggleOnOffBtn, 1.5, 0)

            local wlBtn = new("TextButton", {
                Size = UDim2.fromOffset(42, 20),
                Position = UDim2.new(1, -90, 0.5, -10),
                BackgroundColor3 = isWlActive and GREEN or BTN_DARK,
                Text = "WL",
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = WHITE,
                BorderSizePixel = 0
            }, item)
            corner(wlBtn, 3)
            blackStroke(wlBtn, 1.5, 0)

            local blBtn = new("TextButton", {
                Size = UDim2.fromOffset(42, 20),
                Position = UDim2.new(1, -44, 0.5, -10),
                BackgroundColor3 = isBlActive and RED or BTN_DARK,
                Text = "BL",
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = WHITE,
                BorderSizePixel = 0
            }, item)
            corner(blBtn, 3)
            blackStroke(blBtn, 1.5, 0)

            toggleOnOffBtn.MouseButton1Click:Connect(function()
                local nextOff = not ((configState.brainrotDisabled and configState.brainrotDisabled[key]) == true)
                configState.brainrotDisabled[key] = nextOff or nil
                if nextOff then
                    stopAlarm()
                end
                saveLocalConfig()
                refreshFilterList()
                if rebuildLogsUI then rebuildLogsUI(false) end
            end)

            wlBtn.MouseButton1Click:Connect(function()
                configState.brainrotDisabled[key] = nil
                configState.brainrotModes[key] = (configState.brainrotModes[key] == "wl") and nil or "wl"
                saveLocalConfig()
                refreshFilterList()
                if rebuildLogsUI then rebuildLogsUI(false) end
            end)

            blBtn.MouseButton1Click:Connect(function()
                configState.brainrotDisabled[key] = nil
                local nextMode = (configState.brainrotModes[key] == "bl") and nil or "bl"
                configState.brainrotModes[key] = nextMode
                if nextMode == "bl" then
                    stopAlarm()
                end
                saveLocalConfig()
                refreshFilterList()
                if rebuildLogsUI then rebuildLogsUI(false) end
            end)
        end
    end

    brInput:GetPropertyChangedSignal("Text"):Connect(refreshFilterList)
    addCustomBtn.MouseButton1Click:Connect(function()
        local raw = tostring(brInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")
        if raw == "" then return end
        registerBrainrot(raw)
        brInput.Text = ""
        refreshFilterList()
    end)
    refreshFilterList()

    local configPage = new("Frame", {
        Size = UDim2.new(1, contentAreaW, 1, -54),
        Position = UDim2.fromOffset(contentOffsetX, 48),
        BackgroundTransparency = 1,
        Visible = false
    }, main)

    local cfgBox = new("Frame", {
        Size = UDim2.new(1, 0, 1, 0),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, configPage)
    corner(cfgBox, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.8, Thickness = 1}, cfgBox)

    new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 18),
        Position = UDim2.fromOffset(12, 8),
        BackgroundTransparency = 1,
        Text = "ALARM & SONG CODE",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)

    local alarmToggleBtn = new("TextButton", {
        Size = UDim2.fromOffset(126, 28),
        Position = UDim2.fromOffset(12, 28),
        BackgroundColor3 = configState.alarmEnabled and GREEN or RED,
        Text = configState.alarmEnabled and "ALARM : ON" or "ALARM : OFF",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(alarmToggleBtn, 4)
    blackStroke(alarmToggleBtn, 1.5, 0)

    local soundInput = new("TextBox", {
        Size = UDim2.new(1, -338, 0, 28),
        Position = UDim2.fromOffset(146, 28),
        BackgroundColor3 = BG_ROW,
        Text = "",
        PlaceholderText = "Song code...",
        PlaceholderColor3 = DIM_GREY,
        Font = Enum.Font.GothamMedium,
        TextSize = 11,
        TextColor3 = WHITE,
        ClearTextOnFocus = true,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)
    corner(soundInput, 4)
    blackStroke(soundInput, 1.5, 0)
    new("UIPadding", {PaddingLeft = UDim.new(0, 6), PaddingRight = UDim.new(0, 6)}, soundInput)

    local applySoundBtn = new("TextButton", {
        Size = UDim2.fromOffset(80, 28),
        Position = UDim2.new(1, -184, 0, 28),
        BackgroundColor3 = WHITE,
        Text = "APPLY",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(applySoundBtn, 4)
    blackStroke(applySoundBtn, 1.5, 0)

    local testSoundBtn = new("TextButton", {
        Size = UDim2.fromOffset(88, 28),
        Position = UDim2.new(1, -96, 0, 28),
        BackgroundColor3 = BTN_DARK,
        Text = "TEST SOUND",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(testSoundBtn, 4)
    blackStroke(testSoundBtn, 1.5, 0)

    local cfgInfo = new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 18),
        Position = UDim2.fromOffset(12, 60),
        BackgroundTransparency = 1,
        Text = configState.hasCustomCode and "Song code: Hidden (Custom)" or "Song code: Hidden (Default)",
        Font = Enum.Font.Gotham,
        TextSize = 11,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, cfgBox)

    new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 18),
        Position = UDim2.fromOffset(12, 86),
        BackgroundTransparency = 1,
        Text = "MIN VALUE FILTER (ex: 20m, 1b -> 1000000000)",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)

    local minValInput = new("TextBox", {
        Size = UDim2.new(1, -192, 0, 30),
        Position = UDim2.fromOffset(12, 108),
        BackgroundColor3 = BG_ROW,
        Text = (configState.minValue and configState.minValue > 0) and tostring(configState.minValue) or "",
        PlaceholderText = "Ex: 20m ou 1b...",
        PlaceholderColor3 = DIM_GREY,
        Font = Enum.Font.GothamMedium,
        TextSize = 12,
        TextColor3 = WHITE,
        ClearTextOnFocus = false,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)
    corner(minValInput, 4)
    blackStroke(minValInput, 1.5, 0)
    new("UIPadding", {PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8)}, minValInput)

    local applyMinBtn = new("TextButton", {
        Size = UDim2.fromOffset(84, 30),
        Position = UDim2.new(1, -174, 0, 108),
        BackgroundColor3 = WHITE,
        Text = "SET MIN",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(applyMinBtn, 4)
    blackStroke(applyMinBtn, 1.5, 0)

    local clearMinBtn = new("TextButton", {
        Size = UDim2.fromOffset(78, 30),
        Position = UDim2.new(1, -84, 0, 108),
        BackgroundColor3 = BTN_DARK,
        Text = "CLEAR",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(clearMinBtn, 4)
    blackStroke(clearMinBtn, 1.5, 0)

    local minValInfo = new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 20),
        Position = UDim2.fromOffset(12, 144),
        BackgroundTransparency = 1,
        Text = (configState.minValue and configState.minValue > 0) and ("Active min: " .. tostring(configState.minValue)) or "Active min: None (all values)",
        Font = Enum.Font.Gotham,
        TextSize = 11,
        TextColor3 = (configState.minValue and configState.minValue > 0) and WHITE or GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, cfgBox)

    local function applyMinFromInput()
        local raw = tostring(minValInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")
        if raw == "" then
            configState.minValue = 0
            minValInput.Text = ""
            minValInfo.Text = "Active min: None (all values)"
            minValInfo.TextColor3 = GREY
            saveLocalConfig()
            if rebuildLogsUI then rebuildLogsUI(false) end
            return
        end
        local parsed = parseShortNumber(raw)
        if parsed and parsed >= 0 then
            configState.minValue = parsed
            minValInput.Text = tostring(parsed)
            minValInfo.Text = "Active min: " .. tostring(parsed)
            minValInfo.TextColor3 = WHITE
            saveLocalConfig()
            if rebuildLogsUI then rebuildLogsUI(false) end
        else
            minValInfo.Text = "Invalid number (ex: 20m, 1b)"
            minValInfo.TextColor3 = RED
        end
    end

    applyMinBtn.MouseButton1Click:Connect(applyMinFromInput)
    minValInput.FocusLost:Connect(function(enterPressed)
        if enterPressed then
            applyMinFromInput()
        end
    end)
    clearMinBtn.MouseButton1Click:Connect(function()
        configState.minValue = 0
        minValInput.Text = ""
        minValInfo.Text = "Active min: None (all values)"
        minValInfo.TextColor3 = GREY
        saveLocalConfig()
        if rebuildLogsUI then rebuildLogsUI(false) end
    end)

    local function syncAlarmBtn()
        alarmToggleBtn.BackgroundColor3 = configState.alarmEnabled and GREEN or RED
        alarmToggleBtn.TextColor3 = WHITE
        alarmToggleBtn.Text = configState.alarmEnabled and "ALARM : ON" or "ALARM : OFF"
        if not configState.alarmEnabled then
            stopAlarm()
        end
    end

    alarmToggleBtn.MouseButton1Click:Connect(function()
        configState.alarmEnabled = not configState.alarmEnabled
        syncAlarmBtn()
        saveLocalConfig()
    end)

    local function applySoundFromInput()
        local raw = tostring(soundInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")
        if raw == "" then return end
        local normalized = normalizeSoundId(raw)
        stopAlarm()
        configState.soundId = normalized
        configState.hasCustomCode = true
        soundInput.Text = ""
        alarmSound = getOrCreateAlarmSound()
        alarmSound.SoundId = normalized
        cfgInfo.Text = "Song code: Hidden (Custom)"
        cfgInfo.TextColor3 = WHITE
        saveLocalConfig()
    end

    applySoundBtn.MouseButton1Click:Connect(applySoundFromInput)
    soundInput.FocusLost:Connect(function(enterPressed)
        if enterPressed then
            applySoundFromInput()
        end
    end)
    testSoundBtn.MouseButton1Click:Connect(function()
        if tostring(soundInput.Text or ""):gsub("%s+", "") ~= "" then
            applySoundFromInput()
        end
        playAlarm(true)
    end)

    local activeTab = "logs"
    local minimized = false

    local function setTab(tabName)
        activeTab = tabName
        logsPage.Visible = (tabName == "logs")
        filterPage.Visible = (tabName == "filter")
        configPage.Visible = (tabName == "config")

        local function styleTab(btn, active)
            TweenService:Create(btn, TweenInfo.new(0.14, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
                BackgroundColor3 = active and WHITE or BTN_DARK,
                TextColor3 = active and BG_DARK or WHITE
            }):Play()
        end
        styleTab(tabLogsBtn, tabName == "logs")
        styleTab(tabFilterBtn, tabName == "filter")
        styleTab(tabConfigBtn, tabName == "config")
    end

    tabLogsBtn.MouseButton1Click:Connect(function() setTab("logs") end)
    tabFilterBtn.MouseButton1Click:Connect(function() refreshFilterList(); setTab("filter") end)
    tabConfigBtn.MouseButton1Click:Connect(function() setTab("config") end)

    mini.MouseButton1Click:Connect(function()
        minimized = not minimized
        if minimized then
            logsPage.Visible = false
            filterPage.Visible = false
            configPage.Visible = false
            leftSidebar.Visible = false
            header.Position = UDim2.fromOffset(0, 0)
            header.Size = UDim2.new(1, 0, 0, 42)
            TweenService:Create(main, TweenInfo.new(0.18, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
                Size = UDim2.fromOffset(MINI_W, MINI_H)
            }):Play()
            mini.Text = "+"
        else
            leftSidebar.Visible = true
            header.Position = UDim2.fromOffset(SIDEBAR_W, 0)
            header.Size = UDim2.new(1, -SIDEBAR_W, 0, 42)
            TweenService:Create(main, TweenInfo.new(0.18, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
                Size = UDim2.fromOffset(PANEL_W, PANEL_H)
            }):Play()
            mini.Text = "-"
            task.delay(0.08, function()
                if not minimized then
                    setTab(activeTab)
                end
            end)
        end
    end)

    local uiObj = {
        main = main,
        status = status,
        stats = stats,
        button = button,
        list = list,
        clearLogsUI = clearLogsUI,
        pushLogEntry = nil,
        refreshVisibleLogs = nil
    }
    activeUiInstance = uiObj

    local imgCache = {}
    local getasset = getcustomasset or getsynasset
    local function webImage(url)
        if not url or not getasset or not writefile or not req then return nil end
        if imgCache[url] ~= nil then return imgCache[url] or nil end
        imgCache[url] = false
        local ok, res = pcall(req, {Url = url, Method = "GET", Headers = {["Accept"] = "image/png"}})
        if ok and res and res.StatusCode == 200 and res.Body then
            pcall(function() if makefolder and not (isfolder and isfolder("horloge")) then makefolder("horloge") end end)
            local path = "horloge/" .. HttpService:GenerateGUID(false) .. ".png"
            local ok2, asset = pcall(function() writefile(path, res.Body); return getasset(path) end)
            if ok2 and asset then imgCache[url] = asset; return asset end
        end
        return nil
    end

    local function brainrotPic(parent, name, url)
        local resolvedUrl = url
        if (not resolvedUrl or resolvedUrl == "") and name then
            local meta = BRAINROT_META[normalizeBrainrotName(name)]
            if meta and meta.image and meta.image ~= "" then
                resolvedUrl = meta.image
            end
        end

        local box = new("Frame", {
            Size = UDim2.fromOffset(36, 36),
            Position = UDim2.fromOffset(5, 5),
            BackgroundColor3 = BG_DARK,
            BorderSizePixel = 0
        }, parent)
        corner(box, 5)
        new("UIStroke", {Color = WHITE, Transparency = 0.82, Thickness = 1}, box)

        task.spawn(function()
            if not resolvedUrl or resolvedUrl == "" then return end
            local asset = webImage(resolvedUrl)
            if asset and box and box.Parent then
                new("ImageLabel", {
                    Size = UDim2.fromScale(1, 1),
                    BackgroundTransparency = 1,
                    Image = asset,
                    ScaleType = Enum.ScaleType.Fit
                }, box)
            end
        end)
    end

    local function createRowWidget(entry)
        local row = new("Frame", {
            Size = UDim2.new(1, 0, 0, 46),
            BackgroundColor3 = BG_ROW,
            BorderSizePixel = 0,
            LayoutOrder = entry.order
        }, list)
        corner(row, 5)
        new("UIStroke", {Color = WHITE, Transparency = 0.88, Thickness = 1}, row)

        if entry.name then brainrotPic(row, entry.name, entry.image) end

        local hasSecondary = (entry.secondaryBtnText and entry.onSecondaryClick) and true or false
        local hasPrimary = (entry.btnText and entry.onClick) and true or false
        local rightReserve = -16
        if hasPrimary and hasSecondary then
            rightReserve = -148
        elseif hasPrimary then
            rightReserve = -84
        elseif hasSecondary then
            rightReserve = -78
        end

        new("TextLabel", {
            Size = UDim2.new(1, rightReserve - 46, 1, 0),
            Position = UDim2.fromOffset(50, 0),
            BackgroundTransparency = 1,
            Text = entry.text,
            Font = Enum.Font.GothamMedium,
            TextSize = 12,
            TextColor3 = entry.color or WHITE,
            TextXAlignment = Enum.TextXAlignment.Left,
            TextTruncate = Enum.TextTruncate.AtEnd
        }, row)

        if hasSecondary then
            local b2 = new("TextButton", {
                Size = UDim2.fromOffset(64, 26),
                Position = UDim2.new(1, -72, 0.5, -13),
                BackgroundColor3 = BTN_DARK,
                Text = entry.secondaryBtnText,
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = WHITE,
                BorderSizePixel = 0
            }, row)
            corner(b2, 4)
            blackStroke(b2, 1.5, 0)
            b2.MouseButton1Click:Connect(entry.onSecondaryClick)
        end

        if hasPrimary then
            local primaryX = hasSecondary and -140 or -76
            local b = new("TextButton", {
                Size = UDim2.fromOffset(60, 26),
                Position = UDim2.new(1, primaryX, 0.5, -13),
                BackgroundColor3 = WHITE,
                Text = entry.btnText,
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = BG_DARK,
                BorderSizePixel = 0
            }, row)
            corner(b, 4)
            blackStroke(b, 1.5, 0)
            b.MouseButton1Click:Connect(entry.onClick)
        end
    end

    rebuildLogsUI = function(playSoundForNew)
        for _, child in ipairs(list:GetChildren()) do
            if child:IsA("Frame") then
                child:Destroy()
            end
        end

        local visible = {}
        for _, entry in ipairs(logEntries) do
            if shouldShowLog(entry.filterMeta) then
                table.insert(visible, entry)
            end
        end

        while #visible > 50 do
            table.remove(visible, 1)
        end

        for _, entry in ipairs(visible) do
            createRowWidget(entry)
        end

        if playSoundForNew and #visible > 0 then
            playAlarm(false)
        end
    end

    uiObj.refreshVisibleLogs = function()
        rebuildLogsUI(false)
    end

    uiObj.pushLogEntry = function(text, color, btnText, onClick, name, image, playAlertOnAdd, filterMeta, secondaryBtnText, onSecondaryClick)
        if name then registerBrainrot(name) end
        rowOrder = rowOrder - 1
        local meta = filterMeta or {
            name = name or "",
            mutation = "",
            value_text = text or "",
            job_id = ""
        }
        if meta.job_id == nil and filterMeta and filterMeta.jobId then
            meta.job_id = filterMeta.jobId
        end
        table.insert(logEntries, {
            order = rowOrder,
            text = text,
            color = color or WHITE,
            btnText = btnText,
            onClick = onClick,
            secondaryBtnText = secondaryBtnText,
            onSecondaryClick = onSecondaryClick,
            name = name,
            image = image,
            filterMeta = meta
        })
        if #logEntries > 120 then
            table.remove(logEntries, 1)
        end

        local shown = shouldShowLog(meta)
        rebuildLogsUI(shown and playAlertOnAdd == true)
        return shown
    end

    return uiObj
end

local function addRow(ui, text, color, btnText, onClick, name, image, playAlertOnAdd, filterMeta, secondaryBtnText, onSecondaryClick)
    if ui and ui.pushLogEntry then
        return ui.pushLogEntry(text, color, btnText, onClick, name, image, playAlertOnAdd, filterMeta, secondaryBtnText, onSecondaryClick)
    end
    return false
end

local function txt(o)
    if not o or not (o:IsA("TextLabel") or o:IsA("TextButton") or o:IsA("TextBox")) then return nil end
    local ok, t = pcall(function() return o.ContentText end)
    if ok and t and t ~= "" then return t end
    return o.Text
end

local function isValidBrainrotName(name)
    local cleaned = tostring(name or ""):gsub("^%s+", ""):gsub("%s+$", ""):gsub("%s+", " ")
    if cleaned == "" then return nil end
    local low = string.lower(cleaned)
    if low == "displayname" or low == "mutation" or low == "generation" or low == "label" then
        return nil
    end
    if knownSet[low] then
        return cleaned
    end
    return nil
end

local function readOverhead(ov)
    local rawName = txt(ov:FindFirstChild("DisplayName", true))
    local name = isValidBrainrotName(rawName)
    if not name then return nil end

    local m = ov:FindFirstChild("Mutation", true)
    local mut = (m and m.Visible and txt(m)) or "Normal"
    mut = tostring(mut or "Normal"):gsub("^%s+", ""):gsub("%s+$", "")
    if mut == "" or string.lower(mut) == "mutation" then mut = "Normal" end

    local gen = ""
    for _, l in ipairs(ov:GetDescendants()) do
        local t = txt(l)
        if t and string.find(t, "/s", 1, true) then
            gen = tostring(t):gsub("^%s+", ""):gsub("%s+$", "")
            break
        end
    end
    return {name = name, mutation = mut, generation = gen}
end

local ANIMALS = {}
pcall(function()
    local models = ReplicatedStorage:FindFirstChild("Models")
    local animals = models and models:FindFirstChild("Animals")
    if animals then
        for _, a in ipairs(animals:GetChildren()) do
            local valid = isValidBrainrotName(a.Name)
            if valid then ANIMALS[string.lower(valid)] = valid end
        end
    end
end)

local function scan()
    local found, seen = {}, {}
    local function push(key, d)
        if not d or not d.name then return end
        local dedup = string.lower(d.name) .. "|" .. string.lower(d.mutation or "Normal") .. "|" .. tostring(key)
        if seen[dedup] then return end
        seen[dedup] = true
        table.insert(found, d)
    end

    local plots = workspace:FindFirstChild("Plots")
    if plots then
        for _, plot in ipairs(plots:GetChildren()) do
            local pods = plot:FindFirstChild("AnimalPodiums")
            if pods then
                for _, pod in ipairs(pods:GetChildren()) do
                    local ov = pod:FindFirstChild("AnimalOverhead", true)
                    if ov then
                        push(ov:GetDebugId(), readOverhead(ov))
                    end
                end
            end
        end
    end

    for _, d in ipairs(workspace:GetDescendants()) do
        if d.Name == "AnimalOverhead" then
            push(d:GetDebugId(), readOverhead(d))
        end
    end

    return found
end

local function deepScan()
    local t0, last, stable, all = tick(), -1, tick(), {}
    repeat
        all = scan()
        if #all ~= last then last, stable = #all, tick() end
        task.wait(0.35)
    until tick() - t0 >= 4.5 or (tick() - t0 >= 1.2 and tick() - stable >= 0.9)
    return all, tick() - t0
end

local function httpGet(url)
    local ok, body = pcall(function() return game:HttpGet(url) end)
    if ok and body then return body end
    if req then
        local ok2, res = pcall(req, {Url = url, Method = "GET"})
        if ok2 and res then return res.Body end
    end
    return nil
end

local hopTry = 0
local function hop()
    hopTry = hopTry + 1
    if hopTry % 2 == 1 then
        enqueueJoin(game.PlaceId, "", "Hop", false)
        return
    end
    local body = httpGet(("https://games.roblox.com/v1/games/%d/servers/Public?sortOrder=Asc&limit=100"):format(game.PlaceId))
    local servers = {}
    if body then
        pcall(function()
            for _, sv in ipairs(HttpService:JSONDecode(body).data or {}) do
                if sv.id ~= game.JobId and sv.playing and sv.maxPlayers and sv.playing < sv.maxPlayers then table.insert(servers, sv.id) end
            end
        end)
    end
    if #servers > 0 then
        enqueueJoin(game.PlaceId, servers[math.random(1, #servers)], "Hop", false)
    else
        enqueueJoin(game.PlaceId, "", "Hop", false)
    end
end
'''

CLIENT = COMMON + r'''
local KEY = (getgenv and getgenv().script_key) or script_key
local HWID = getHwid()
local seen = {}
local ui = buildUI("Horloge Joiner", function()
    seen = {}
end)

local auth, err = call("POST", "/script/auth", {key = KEY, hwid = HWID})
if not auth then
    ui.button.Text = "Get a slot on the website"
    handleAuthError(ui, err)
    return
end
triggerExperience(ui, WHITE)
local autoJoin = auth.auto_join
local baseStatsText = "Divisions: " .. table.concat(auth.divisions, ", ")

local function syncStatsLabel()
    local qCount = #queueState.items + (queueState.current and 1 or 0)
    if qCount > 0 and queueState.current then
        ui.stats.Text = ("%s  |  Queue: %d (%d/%d)"):format(
            baseStatsText,
            qCount,
            queueState.current.attempts or 0,
            queueState.current.maxAttempts or QUEUE_MAX_ATTEMPTS
        )
    else
        ui.stats.Text = baseStatsText
    end
end
syncStatsLabel()

queueState.onFatalError = function(reason)
    syncStatsLabel()
    ui.status.Text = "Blocked/267 -> skipped & stopped: " .. tostring(reason)
    ui.status.TextColor3 = RED
end

queueState.onUpdate = function(q)
    syncStatsLabel()
    if q.current then
        ui.status.Text, ui.status.TextColor3 = ("Joining %s [%d/%d]..."):format(
            q.current.label,
            q.current.attempts or 0,
            q.current.maxAttempts or QUEUE_MAX_ATTEMPTS
        ), WHITE
    end
end

ui.status.Text, ui.status.TextColor3 = "Connected as " .. auth.username .. " - waiting for logs...", WHITE

local function refreshBtn()
    ui.button.Text = autoJoin and "AUTO JOIN: ON" or "AUTO JOIN: OFF"
    ui.button.BackgroundColor3 = autoJoin and WHITE or BTN_DARK
    ui.button.TextColor3 = autoJoin and BG_DARK or WHITE
end
refreshBtn()
ui.button.MouseButton1Click:Connect(function()
    local r = call("POST", "/script/settings", {key = KEY, hwid = HWID, auto_join = not autoJoin})
    if r then autoJoin = r.auto_join; refreshBtn() end
end)

local function join(log)
    if isJobBlacklisted(log.job_id) then
        ui.status.Text, ui.status.TextColor3 = "Skipped blacklisted server (267/unverified).", GREY
        return
    end
    local label = ("%s [%s] %s"):format(log.name, log.mutation, log.value_text)
    ui.status.Text, ui.status.TextColor3 = "Joining: " .. label .. "...", WHITE
    enqueueJoin(log.place_id, log.job_id, label, true)
end

local function joinDirect(log)
    local label = ("%s [%s] %s"):format(log.name, log.mutation, log.value_text)
    ui.status.Text, ui.status.TextColor3 = "Direct join: " .. label .. "...", WHITE
    enqueueJoin(log.place_id, "", label, false)
end

TeleportService.TeleportInitFailed:Connect(function(_, result)
    local resStr = tostring(result)
    if isFatalTeleportError(resStr) then
        advanceOrStopAfterFatal(resStr)
        return
    end

    local active = queueState.current
    if not active then
        ui.status.Text, ui.status.TextColor3 = "Join failed (" .. resStr .. ") - waiting next log", GREY
        return
    end

    if string.find(string.lower(resStr), "previous", 1, true) then
        queueState.lockUntil = math.max(queueState.lockUntil, tick() + 1.5)
    else
        queueState.lockUntil = 0
    end

    if (active.attempts or 0) < (active.maxAttempts or QUEUE_MAX_ATTEMPTS) then
        ui.status.Text, ui.status.TextColor3 = ("Joining %s (%s) - retry #%d/%d..."):format(
            active.label,
            resStr,
            (active.attempts or 0) + 1,
            active.maxAttempts or QUEUE_MAX_ATTEMPTS
        ), GREY
        scheduleNextQueueAttempt(QUEUE_RETRY_DELAY)
    else
        advanceOrStopAfterFatal("max attempts (" .. resStr .. ")")
    end
end)

if auth.self_bot then
    task.spawn(function()
        local found = scan()
        if #found > 0 then call("POST", "/script/report", {key = KEY, hwid = HWID, job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found}) end
    end)
end

local TIER_COLORS = {
    og = Color3.fromRGB(255, 255, 255),
    peak = Color3.fromRGB(230, 230, 235),
    high = Color3.fromRGB(195, 195, 205),
    mid = Color3.fromRGB(160, 160, 170)
}
local since = auth.server_time
while true do
    local data = call("POST", "/script/poll", {key = KEY, hwid = HWID, since = since})
    if data then
        since = data.server_time or since
        local best
        for _, log in ipairs(data.logs or {}) do
            local dedupKey = tostring(log.id or "") .. ":" .. tostring(log.job_id or "")
            if not seen[dedupKey] and log.job_id ~= game.JobId and not isJobBlacklisted(log.job_id) then
                seen[dedupKey] = true
                local shown = addRow(
                    ui,
                    ("%s [%s] %s"):format(log.name, log.mutation, log.value_text),
                    TIER_COLORS[log.tier] or WHITE,
                    "QUEUE",
                    function() join(log) end,
                    log.name,
                    log.image,
                    true,
                    log,
                    "DIRECT",
                    function() joinDirect(log) end
                )
                if shown and not best then best = log end
            end
        end
        if best and autoJoin then join(best) end
    end
    task.wait(1)
end
'''

OWNER_SELFBOT = COMMON + r'''
local KEY = (getgenv and getgenv().script_key) or script_key
local HWID = getHwid()
local ui = buildUI("Horloge Self Bot")
local st, err = call("POST", "/script/selfbot/status", {key = KEY, hwid = HWID})
if not st then
    handleAuthError(ui, err)
    return
end
triggerExperience(ui, WHITE)
local enabled = st.enabled
local function setStatus(t, c) ui.status.Text, ui.status.TextColor3 = t, c or GREY end
local function setStats(s) ui.stats.Text = ("Servers scanned: %d  |  Brainrots shared: %d"):format(s.runs or 0, s.logged or 0) end
local function refreshBtn()
    ui.button.Text = enabled and "STOP SELF BOT" or "START SELF BOT"
    ui.button.BackgroundColor3 = enabled and BTN_DARK or WHITE
    ui.button.TextColor3 = enabled and WHITE or BG_DARK
end
setStats(st)
refreshBtn()

local function snapshotSignature(list)
    local parts = {}
    for _, b in ipairs(list or {}) do
        table.insert(parts, tostring(b.name or "") .. "|" .. tostring(b.mutation or "") .. "|" .. tostring(b.generation or ""))
    end
    table.sort(parts)
    return table.concat(parts, ";")
end

local dirty = true
local lastSig = ""
local scanning = false
local totalRuns = tonumber(st.runs) or 0
local totalLogged = tonumber(st.logged) or 0

local function markDirty()
    if enabled then
        dirty = true
    end
end

local function hookServerChanges()
    local plots = workspace:FindFirstChild("Plots")
    if plots then
        plots.DescendantAdded:Connect(markDirty)
        plots.DescendantRemoving:Connect(markDirty)
        plots.DescendantChanged:Connect(markDirty)
    end
    workspace.DescendantAdded:Connect(function(d)
        if d.Name == "AnimalOverhead" or (ANIMALS and ANIMALS[string.lower(d.Name)]) then
            markDirty()
        end
    end)
    workspace.DescendantRemoving:Connect(function(d)
        if d.Name == "AnimalOverhead" or (ANIMALS and ANIMALS[string.lower(d.Name)]) then
            markDirty()
        end
    end)
end
pcall(hookServerChanges)

local function runOnce(forceReport)
    if not enabled or scanning then return end
    scanning = true
    dirty = false
    setStatus("Scanning server " .. string.sub(game.JobId, 1, 8) .. "...", WHITE)
    local found, took = deepScan()
    if #found == 0 then
        lastSig = ""
        setStatus(("Empty server (0 brainrots) - nothing sent (%.1fs)"):format(took), GREY)
        scanning = false
        return
    end
    local sig = snapshotSignature(found)
    if forceReport or sig ~= lastSig then
        lastSig = sig
        local r, e = call("POST", "/script/report", {key = KEY, hwid = HWID, job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found, selfbot = true})
        local anyShown = false
        for _, b in ipairs(found) do
            local pseudoLog = {
                name = b.name,
                mutation = b.mutation,
                value_text = b.generation,
                job_id = game.JobId
            }
            local shown = addRow(ui, ("%s [%s] %s"):format(b.name, b.mutation, b.generation), WHITE, nil, nil, b.name, nil, false, pseudoLog)
            if shown then
                anyShown = true
            end
        end
        if anyShown then
            playAlarm(false)
        end
        if r then
            totalRuns = tonumber(r.runs) or (totalRuns + 1)
            totalLogged = tonumber(r.logged) or totalLogged
            setStats({runs = totalRuns, logged = totalLogged})
            setStatus(("%d brainrots scanned, %d shared in %.1fs (staying in server)"):format(#found, r.inserted or 0, took), WHITE)
        else
            setStatus("Report failed: " .. tostring(e), GREY)
        end
    else
        setStatus(("No change (%d brainrots) - staying in server"):format(#found), GREY)
    end
    scanning = false
end

task.spawn(function()
    local first = true
    while true do
        if enabled then
            if first or dirty then
                runOnce(first)
                first = false
            end
        end
        task.wait(1.5)
    end
end)

ui.button.MouseButton1Click:Connect(function()
    local r = call("POST", "/script/selfbot/set", {key = KEY, hwid = HWID, enabled = not enabled})
    if r then
        enabled = r.enabled
        refreshBtn()
        if enabled then
            dirty = true
            runOnce(true)
        else
            setStatus("Self bot stopped. Press START to run.", GREY)
        end
    end
end)

if not enabled then
    setStatus("Self bot stopped. Press START to run.", GREY)
end
'''

BOT = COMMON + r'''
local TOKEN = "__BOT_TOKEN__"
local ui = buildUI("Horloge Bot")

local function snapshotSignature(list)
    local parts = {}
    for _, b in ipairs(list or {}) do
        table.insert(parts, tostring(b.name or "") .. "|" .. tostring(b.mutation or "") .. "|" .. tostring(b.generation or ""))
    end
    table.sort(parts)
    return table.concat(parts, ";")
end

local dirty = true
local lastSig = ""
local scanning = false
local totalRuns = 0
local totalShared = 0

local function syncBotStats()
    ui.stats.Text = ("Scans: %d  |  Brainrots shared: %d  |  Server: %s"):format(
        totalRuns,
        totalShared,
        string.sub(tostring(game.JobId or ""), 1, 8)
    )
end
syncBotStats()

local function markDirty()
    dirty = true
end

local function hookServerChanges()
    local plots = workspace:FindFirstChild("Plots")
    if plots then
        plots.DescendantAdded:Connect(markDirty)
        plots.DescendantRemoving:Connect(markDirty)
        plots.DescendantChanged:Connect(markDirty)
    end
    workspace.DescendantAdded:Connect(function(d)
        if d.Name == "AnimalOverhead" or (ANIMALS and ANIMALS[string.lower(d.Name)]) then
            markDirty()
        end
    end)
    workspace.DescendantRemoving:Connect(function(d)
        if d.Name == "AnimalOverhead" or (ANIMALS and ANIMALS[string.lower(d.Name)]) then
            markDirty()
        end
    end)
end
pcall(hookServerChanges)

local function runBotScan(forceReport)
    if scanning then return end
    scanning = true
    dirty = false
    ui.status.Text = "Scanning (staying in server)..."
    local found, took = deepScan()
    totalRuns = totalRuns + 1
    if #found == 0 then
        lastSig = ""
        syncBotStats()
        ui.status.Text = ("Empty server (0 brainrots) - nothing sent in %.1fs"):format(took)
        scanning = false
        return
    end
    local sig = snapshotSignature(found)
    if forceReport or sig ~= lastSig then
        lastSig = sig
        local r = call("POST", "/logs/ingest", {job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found}, {["X-Bot-Token"] = TOKEN})
        local inserted = (r and tonumber(r.inserted)) or 0
        totalShared = totalShared + inserted
        syncBotStats()
        ui.status.Text = ("%d scanned, %d shared in %.1fs (watching changes)"):format(#found, inserted, took)
    else
        syncBotStats()
        ui.status.Text = ("No change (%d scanned) - watching changes"):format(#found)
    end
    scanning = false
end

task.spawn(function()
    runBotScan(true)
    while true do
        if dirty then
            runBotScan(false)
        end
        task.wait(1.5)
    end
end)
'''


def _lua_str(val: str) -> str:
    return json.dumps(str(val or ""), ensure_ascii=False)


def _build_catalog_lua(brainrots_list) -> tuple[str, str]:
    names_lua = []
    meta_lua = []
    seen = set()

    for item in (brainrots_list or []):
        raw_name = item.get("name", "") if isinstance(item, dict) else str(item or "")
        cleaned = " ".join(raw_name.strip().split())
        if not cleaned:
            continue
        low = cleaned.lower()
        if low in seen:
            continue
        seen.add(low)
        names_lua.append(_lua_str(cleaned))

        if isinstance(item, dict):
            rarity = _lua_str(item.get("rarity", ""))
            income = float(item.get("income", 0) or 0)
            image = _lua_str(item.get("image", ""))
            meta_lua.append(
                f"[{_lua_str(low)}] = {{rarity = {rarity}, income = {income}, image = {image}}}"
            )

    return ", ".join(names_lua), ", ".join(meta_lua)


def render(template: str, api: str, bot_token: str = "", brainrots_list=None) -> str:
    source_list = brainrots_list if brainrots_list is not None else BRAINROTS
    catalog_lua, meta_lua = _build_catalog_lua(source_list)
    return (
        template.replace("__API__", api)
        .replace("__BOT_TOKEN__", bot_token)
        .replace("__BRAINROT_CATALOG__", catalog_lua)
        .replace("__BRAINROT_META__", meta_lua)
    )