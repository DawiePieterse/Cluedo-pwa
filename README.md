# Cluedo (family version)

A mystery game for 3 to 6 players on iPads, phones or computers.

Each player uses their own device. The host shares a 4-letter code; the devices find each other over the internet and then talk directly (PeerJS). All libraries and fonts ship with the game in `lib/`.

If a player loses connection, the game shows a card for them when needed, and the host can skip their turn. They can come back with the same code on the same device.

`lib/base.css` is built with Tailwind from the classes in `index.html`; rebuild it when you add new Tailwind classes.

## Artwork
Everything in `art/` is original and rendered from 3D models written in code. The models and the renderer are in the `cluedo-pwa` repository under `tools/`:

```
g++ -O3 -march=native -ffast-math -fopenmp boardart.cpp -o boardart
mkdir raw && cd raw && ../boardart > list.txt
python3 ../pack.py . <repo>/art cl_ w_ r_ d_ c_
```
`pack.py` needs numpy and pillow.
