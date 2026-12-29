**Konvence (ověřená na všech datech A287220, A287221, A287222 i A005316):** cesta 0 -> p(1) -> ... -> p(n) -> n+1, oblouky střídavě pod a nad přímkou, první pod;
kříží se dva oblouky na téže straně, jejichž konce se prokládají. Oba krajní oblouky (z 0 a do n+1) se počítají.
**Metoda 1 (`prog1.cpp`):** přenos stavů zleva doprava, stav = dva zásobníky otevřených oblouků s komponentami; uzavření v hloubce d stojí d křížení.
**Metoda 2 (`prog2.c`):** výčet permutací po krocích, křížení přímo z definice, větev končí při překročení limitu.
**Vedlejší kontrola:** sloupec 0 dává meandrická čísla A005316.
