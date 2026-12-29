// A045610, metoda 2: energie z autokorelace. Pro binarni slovo x delky m=2n je
// C_d = (m-d) - 2*popcount((x ^ x>>d) & (2^(m-d)-1)),  E = sum_d C_d/d.
// Ruzne hodnoty se pocitaji pres mnozinu vektoru: E*L jako i128 redukovane modulo dvou prvocisel ~2^61
// by slo, tady primo presna hodnota u64 (E*L + posun) a hesovaci tabulka s otevrenym adresovanim po castech.
// Vycet slov s n jednickami: Gosperuv trik. Navic jen slova x <= reverse(x) (zrcadleni E nemeni) a nejvyssi bit 1.
// rustc -O -C target-cpu=native prog2.rs && ./prog2 nmin nmax casti
use std::thread;
fn gcd(a: u64, b: u64) -> u64 { if b == 0 { a } else { gcd(b, a % b) } }
fn mix(mut x: u64) -> u64 { x ^= x >> 33; x = x.wrapping_mul(0xff51afd7ed558ccd); x ^= x >> 33; x = x.wrapping_mul(0xc4ceb9fe1a85ec53); x ^ x >> 33 }
fn part(n: u32, parts: u64, id: u64) -> u64 {
    let m = 2 * n;
    let mut l = 1u64; for i in 2..m as u64 { l = l / gcd(l, i) * i; }
    let w: Vec<u64> = (0..m as u64).map(|d| if d == 0 { 0 } else { l / d }).collect();
    let mut cap = 1usize << 16; let mut tab = vec![u64::MAX; cap]; let mut cnt = 0usize;
    // slova: nejvyssi bit 1, zbytek n-1 jednicek v m-1 bitech
    let top = 1u64 << (m - 1);
    let mut y: u64 = (1u64 << (n - 1)) - 1; let end = 1u64 << (m - 1);
    loop {
        let x = top | y;
        let r = x.reverse_bits() >> (64 - m);
        let rc = if r & top != 0 { r } else { !r & (2 * top - 1) }; // zrcadleni, pripadne se zamenou znamenek
        if x <= rc {
            // soucet nesouhlasnych paru vazenych L/d; E*L = const - 2*D, tedy E a D si odpovidaji 1:1
            let mut dsum = 0u64;
            for d in 1..m { dsum += ((x ^ (x >> d)) & ((1u64 << (m - d)) - 1)).count_ones() as u64 * w[d as usize]; }
            let h = mix(dsum);
            if (h >> 32) % parts == id {
                let mut i = (h & (cap as u64 - 1)) as usize;
                loop { let t = tab[i]; if t == dsum { break; } if t == u64::MAX { tab[i] = dsum; cnt += 1; break; } i = (i + 1) & (cap - 1); }
                if cnt * 10 > cap * 7 {
                    let nc = cap * 2; let mut nt = vec![u64::MAX; nc];
                    for &t in &tab { if t != u64::MAX { let mut i = (mix(t) & (nc as u64 - 1)) as usize; while nt[i] != u64::MAX { i = (i + 1) & (nc - 1); } nt[i] = t; } }
                    tab = nt; cap = nc;
                }
            }
        }
        if y == 0 { break; }
        let c = y & y.wrapping_neg(); let q = y + c; y = (((q ^ y) >> 2) / c) | q;
        if y >= end { break; }
    }
    cnt as u64
}
fn main() {
    let a: Vec<u64> = std::env::args().skip(1).map(|x| x.parse().unwrap()).collect();
    for n in a[0]..=a[1] {
        if n == 0 { println!("0 1"); continue; }
        let parts = if n < 14 { 4 } else { a[2] }; let mut tot = 0; let mut id = 0;
        while id < parts {
            let hs: Vec<_> = (id..(id + 4).min(parts)).map(|i| thread::spawn(move || part(n as u32, parts, i))).collect();
            for h in hs { tot += h.join().unwrap(); } id += 4;
        }
        println!("{} {}", n, tot);
    }
}
