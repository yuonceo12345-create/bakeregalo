"""Datos de cada animal: nombres (texto real del libro) y descripción para el generador."""
ESTILO = ("coloring book, ColoringBookAF, black and white coloring page for young children, "
  "clean bold thick uniform black outlines on pure white background, closed simple shapes, "
  "large open white areas to color, no shading, no gray, no hatching, no solid black fills, no text, no border. ")
ANIMALES = {
 "alpaca": dict(es="Alpaca", en="Alpaca", seed=11, desc=
  "One single full-body adult alpaca standing in side three-quarter view, centered and very large, filling the page. "
  "Fluffy rounded woolly body drawn with simple scalloped wool curls, long upright neck, a puffy tuft of wool on the forehead, "
  "short spear-shaped ears, small short muzzle, big friendly eyes, gentle smile, exactly four sturdy legs all visible with two-toed feet, short fluffy tail. "
  "Simple background: Andean mountains with snowy peaks, a small sun, and a few tufts of ichu grass on the ground."),
 "condor": dict(es="Cóndor andino", en="Andean Condor", seed=23, desc=
  "One single adult male Andean condor standing on a rock, body in three-quarter view, head in side profile, centered and very large, filling the page. "
  "Vulture head, bald, with one low smooth solid rounded fleshy ridge running from the top of the beak to the forehead, a single plain bump with a smooth edge. "
  "Long heavy beak with a sharp hooked tip, bare wrinkled neck, a thick fluffy round ruff collar of white down feathers around the base of the neck, "
  "exactly two broad wings half open with large simple finger-like flight feathers, short tail, exactly two legs with feet standing on the rock, "
  "one round friendly eye, kind expression. Feathers are white empty shapes with outlines only. All lines equally thick, including the background. "
  "Simple background: two rounded Andean mountains and two small clouds."),
 "oso": dict(es="Oso de anteojos", en="Spectacled Bear", seed=32, desc=
  "One single full-body South American Andean bear, Tremarctos ornatus, a wild animal wearing nothing, sitting on the ground facing the viewer, centered and very large, filling the page. "
  "Natural face fur pattern: one irregular curved patch of pale fur with wavy furry edges arches over each eye like a crescent, runs down the cheeks beside the muzzle, "
  "and joins a pale furry bib on the throat and chest, all drawn as simple wavy outlines. "
  "Small round ears, short muzzle, oval nose, two friendly eyes, gentle smile, exactly two front legs and two hind legs, paws with small claws, stocky body with a few simple fur tufts. "
  "Simple background: Andean cloud forest with a few large bromeliad leaves, ferns and one tree."),
}
