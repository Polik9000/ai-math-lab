**Konvence:** maximální běh po sobě jdoucích prvočísel téhož zbytku mod 4; prvočíslo 2 běhy přerušuje. Běh se počítá pod 10^n, když je pod 10^n jeho poslední prvočíslo.
Programy počítají i variantu „první prvočíslo < 10^n“ (poslední sloupec výstupu); pro použité členy viz níže, zda se varianty liší.
**Metoda 1 (`prog1.c`):** vlastní segmentové síto, běhy se spojují přes hranice bloků.
**Metoda 2 (`prog2.cpp`):** prvočísla z knihovny primesieve, každý blok počítá běhy, které v něm začínají; nic se nespojuje.
