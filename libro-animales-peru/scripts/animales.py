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
 "condor": dict(es="Cóndor andino", en="Andean Condor", seed=21, desc=
  "One single adult male Andean condor perched on a rock, body in three-quarter view, centered and very large, filling the page. "
  "Bald wrinkled head with a fleshy comb on top of the head, strong hooked beak, a fluffy white ruff collar of feathers around the base of the neck, "
  "exactly two broad wings half open with large simple finger-like flight feathers, short tail, exactly two legs with feet standing on the rock, "
  "big friendly eye, kind expression. Feathers are white empty shapes with outlines only, not filled with black. "
  "Simple background: Andean canyon mountains and two small clouds."),
 "oso": dict(es="Oso de anteojos", en="Spectacled Bear", seed=31, desc=
  "One single full-body spectacled bear, the Andean bear, sitting on the ground facing the viewer, centered and very large, filling the page. "
  "Pale ring-shaped markings around both eyes like eyeglasses, joining down to the short light muzzle, throat and chest patch, drawn only as outlines, "
  "small round ears, round black nose, two friendly eyes, gentle smile, exactly two front paws and two hind paws with small claws, stocky furry body with a few simple fur tufts. "
  "Simple background: Andean cloud forest with a few large bromeliad leaves, ferns and one tree."),
}
