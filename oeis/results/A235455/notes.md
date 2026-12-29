**Metoda 1 (`prog1.py`):** Burnsideovo lemma pro D_4; špatné čtveřice se odečtou jako součet přes přímky mřížky (C(m,3)(n^2-m) + C(m,4) pro přímku s m body).
**Metoda 2 (`prog2.c`):** úplný výčet čtveřic s přímým testem kolinearity; součet velikostí stabilizátorů / 8.
**Rozsah:** výčet do n = 28 (C(784,4) = 1,56*10^10 čtveřic). Metoda 1 je spočítaná do n = 40, za ověřené se berou jen členy do 28.
