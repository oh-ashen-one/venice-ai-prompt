Build Venice, Italy as a voxel city that builds itself, as ONE self-contained file named game.html, using three.js (load it from https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js, no other libraries, no external images, models or fonts). Do not ask questions.

It will be recorded as a 30 second video in a wide strip of 1080x360 pixels, placed next to the same city built by other AI models. Make yours the one people pick.

THE CITY
- It must be instantly recognizable as Venice, not a generic Italian town and not an island fantasy city. The city sits on the water of the lagoon. The Grand Canal snakes through the middle in a big reversed S, with many small side canals and little arched stone footbridges between the buildings. There are no car roads in the city.
- St Mark's Campanile is the landmark: the tall square red-brick bell tower with its white open belfry and green pyramid spire topped by a golden angel, standing beside St Mark's Square at the edge of the lagoon.
- Typical Venice look: narrow 3 to 5 floor palazzi packed tight along the water, painted in warm terracotta, ochre, salmon pink and cream, with pointed Gothic arched windows, small balconies, terracotta tile roofs, chimney pots and wooden roof terraces, their doors opening straight onto the canals with striped mooring poles in front. St Mark's Square with its long arcades and the five domes of St Mark's Basilica, the pink and white Doge's Palace beside it with the Bridge of Sighs behind, the white stone Rialto Bridge with its covered arcade over the Grand Canal, and the big white dome of Santa Maria della Salute at the mouth of the Grand Canal.
- The city has distinct, readable districts the camera will fly through: the Grand Canal and the Rialto Bridge with its market, the small side canals with footbridges, St Mark's Square with the Basilica and the Campanile, the Doge's Palace and the Bridge of Sighs, and the Salute church at the canal mouth facing the lagoon.
- At 0 s it is almost empty lagoon water with the first wooden piles, canal banks and stone foundations being laid and the first construction already happening. Over the 30 seconds it grows into the full city: canal banks, piles and bridges come first and buildings rise along the canals floor by floor. Construction must be clearly visible (cranes, blocks dropping into place, scaffolding, dust, barges bringing stone), not objects just popping in. The Campanile rises section by section through the video, brick shaft first, then the belfry, then the spire.
- At least 5 building types, plus trees in small courtyards, monuments and bridges. Gondolas with standing gondoliers, water taxis and vaporetto water buses move on the canals and stay on the water, people walk over the bridges and through the square, pigeons flock over St Mark's Square, sea gulls cross the sky.
- Day turns into golden sunset, then night: during the final hero shot windows and lanterns light up and reflect in the canals, the bridges glow, and the Campanile is lit warm gold.
- The golden angel on top of the Campanile is placed near the end.
- A small HUD in the top left corner: YEAR, PEOPLE, BUILDINGS, GONDOLAS. The numbers follow what happens on screen.

TIMING AND CAMERA
- 0 to 6 s: the whole city, the S curve of the Grand Canal, the lagoon and the Campanile site are in frame, the camera orbits slowly. Building is already going on at 0 s.
- 6 to 10 s: the camera swoops low along the Grand Canal between the palazzi, past the gondolas, and under the Rialto Bridge.
- 10 to 15 s: fly through the narrow side canals, under the small footbridges, past the Bridge of Sighs.
- 15 to 20 s: burst out over St Mark's Square, sweep past the domes of the Basilica and the Doge's Palace with the pigeons below.
- 20 to 25 s: the camera rises up the side of the Campanile, past the belfry to the spire.
- 25 to 30 s: final hero reveal of the finished city at night from over the lagoon, the dome of the Salute glowing at the canal mouth, ending on the gold-lit Campanile and its reflection in the water.

TECHNICAL RULES
- The page fills the window. Draw only the city and the HUD: no titles, buttons or captions.
- Keep the top right corner (530x80 px, inset 70 px from the right edge) and the bottom left corner (490x120 px, inset 70 px from the left edge) free of the HUD, labels will be placed there.
- Expose window.setTime(t), t in seconds from 0 to 30. It sets the whole scene (construction, boats, people, camera, particles, light, HUD) for that moment. The same t must always give the same picture: simulate with a fixed time step and a seeded random generator, with no dependence on real time. It must work when called with increasing t in steps of 1/30.
- When setTime is not being called, play automatically and loop.

CHECK YOUR WORK
Run `python shot.py 0 6 10 15 20 25 29.9` in this folder. It renders game.html at those moments into shots/ and prints console errors. Look at the pictures, fix what is broken, ugly, hard to see, unrecognizable or empty, and check again. Stop when you are satisfied.

Everything not written above is your decision: art style details, colours, sky, lighting, effects, animation, extra life in the city. Make it as detailed, colourful and polished as you can.

Your city will look different from mine. Each run gives a new result.
