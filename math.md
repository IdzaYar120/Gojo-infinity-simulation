## **Mathematics Behind Jujutsu Kaisen: Gojo Satoru’s Infinity** 

## Achmad Roykhan Sabiq 

Oxford University Mathematics Essay Competition 2026 

March 2026 

## **1 Introduction** 

In Jujutsu Kaisen, there is a scene that Gojo Satoru, the most powerful sorcerer alive, explains his technique with unsettling calm: Infinity. The concept is simple. Between any attacker and Gojo, there is always a distance. That distance can be halved, then halved again, then again, forever. No matter how fast the attack travels, it must first cross half the remaining distance, then half of that, then half of that, an infinite sequence of steps that, Gojo claims, can never be completed. Every attack slows asymptotically, and he is never reached. 

Figure 1: Gojo Satoru’s Infinity stopping an incoming attack. Image source: Jujutsu Kaisen Wiki (Fandom), _Limitless_ , retrieved March 2026. Original work by Gege Akutami, Shueisha. 

It sounds like the perfect defence. It also sounds deeply familiar to anyone who knows Zeno of Elea. The ancient Greek philosopher made the same argument, and mathematicians eventually proved him both right and wrong in ways far subtler than either he or Gojo Satoru fully appreciated. 

**==> picture [333 x 100] intentionally omitted <==**

**----- Start of picture text -----**<br>
Gojo’s Infinity 1 Zeno’s Paradox<br>1 8 · · · A T<br>- 12 -—— 4 t 1<br>A T<br>[4 t 2 _-------------@----@------<br>A T<br>Attacker Gojo t 3<br>Distance is always halved again.<br>The attacker never arrives.<br>A = Achilles T = Tortoise<br>**----- End of picture text -----**<br>


Figure 2: The same mathematical structure, separated by 2500 years. _Left_ : Gojo’s _Infinity_ subdivides the distance to the attacker indefinitely, each step covering half the remaining gap. _Right_ : Zeno’s paradox places Achilles ( _A_ ) and the tortoise ( _T_ ) in the same logical trap: at each stage, Achilles reaches the tortoise’s previous position, only to find it has moved on. In both cases, infinitely many steps stand between the pursuer and the target, and in both cases, the same mathematical question arises: can an infinite sequence of steps ever be completed? 

What follows is an attempt to take Gojo’s Infinity seriously as a mathematical object. The question is what mathematics actually says about infinite subdivision of space, and the answer, built from geometric series and a remarkable theory of measurement due to Henri Lebesgue, will reveal that Infinity is stranger and more fragile than it first appears. It will also explain, with some precision, why Ryomen Sukuna was able to defeat it. 

1 

## **2 Zeno’s Paradoxes** 

Around 450 BCE, the Greek philosopher Zeno of Elea proposed a series of paradoxes designed to prove that motion is an illusion. The most famous involves Achilles, the greatest runner in the ancient world, and a tortoise given a head start in a race. Achilles, being faster, will obviously catch up. But consider what must happen first. Before Achilles can reach the tortoise, he must cover half the distance between them. Then, from that new position, he must cover half the remaining distance. Then half again. And again, forever. At every stage, the tortoise has moved a little further. Achilles must complete an infinite number of steps before he can draw level, and how can anyone ever complete an infinite number of anything? 

The argument is logically watertight. It is also, as everyone knows from experience, completely wrong in its conclusion: Achilles does catch the tortoise, and we do cross rooms without difficulty. Gojo Satoru’s technique places exactly this paradox between himself and anyone who tries to reach him. The distance is always halved. The steps are always infinite. The attacker, like Achilles, is always just short of arrival. In the world of jujutsu sorcery, the paradox is a weapon. And to understand whether it can be defeated, we need to understand what is wrong with Zeno’s argument and what is right about it. 

**==> picture [112 x 129] intentionally omitted <==**

**----- Start of picture text -----**<br>
1<br>4<br>1<br>2 1<br>8<br>1<br>· · ·<br>16<br>1 [1] [1] [1]<br>2 [+] 4 [+] 8 [+] 16 [+] [ · · ·] [ = ?]<br>**----- End of picture text -----**<br>


Figure 3: Each region represents one term of the series[1] 2[+][1] 4[+][1] 8[+] _[ · · ·]_[The][subdivisions][fit][together][to] tile the unit square without overlap, suggesting that their sum may be finite. But is it exactly 1? And if so, what does that mean for Zeno’s infinitely many steps? 

## **3 Geometric Series** 

The square in Figure 3 already contains the answer. The regions fit together perfectly. The sum of their areas must therefore equal the area of the whole square, which is exactly 1. An infinite number of pieces, fitting into a finite whole. 

This is the key insight that Zeno lacked. The series 2[1][+][1] 4[+][1] 8[+] _[ · · ·]_[does][not][grow][without][bound.][It] converges to a finite value, and that value is 1. To see why, consider the partial sums. Let _Sn_ denote the sum of the first _n_ terms: 

**==> picture [147 x 21] intentionally omitted <==**

1 As _n →∞_ , the term 2 _[n]_[approaches][zero,][and][so] _[S][n][→]_[1.][The][infinite][series][converges,][and][its][limit][is] exactly 1. More generally, for any real number _r_ with _|r| <_ 1, the geometric series satisfies 

**==> picture [83 x 28] intentionally omitted <==**

The series[1] 2[+][1] 4[+] 8[1][+] _[ · · ·]_[is][the][special][case] _[a]_[ =][1] 2 _[, r]_[=][1] 2[,][giving] 1 _−_ 1 _/_ 12 _/_ 2[= 1.] 

2 

**==> picture [394 x 157] intentionally omitted <==**

**----- Start of picture text -----**<br>
Partial sums Sn = 1  − � 12 � n Convergence to the limit<br>1 0 . 938 1 1 1<br>0 . 875<br>3 0 . 750<br>4<br>1 0 . 500 1<br>2 2 approaches 1<br>1<br>4<br>0 0<br>S 1 S 2 S 3 S 4 S 5 S 6 S 7 S 8 0 2 4 6 8 10 n<br>**----- End of picture text -----**<br>


Figure 4: The partial sums _Sn_ =[1] 2[+] 4[1][+] _[· · ·]_[+] 2[1] _[n]_[= 1] _[−]_ � 12 � _n_ of the geometric series, shown as a bar chart (left) and as a continuous curve (right). In both panels, the red dashed line marks the limit _S_ = 1. The partial sums increase steadily towards this limit but never exceed it, confirming that the infinite series converges to exactly 1. 

This resolves Zeno’s paradox precisely. Achilles must complete infinitely many steps to reach the tortoise, and he does complete infinitely many steps. But the total time required to do so is itself a geometric series, with each successive step taking half as long as the previous one. The sum of those times is finite. Infinity, here, is not an obstacle. It is a description of how the journey is divided, not a limit on whether it can be completed. 

Gojo’s Infinity is no different. An attacker approaching Gojo must cross infinitely many subdivisions of the remaining distance, but the total distance is finite, and the total time to cross it is finite. In the language of geometric series, Infinity offers no defence whatsoever. As a mathematical barrier against motion, Infinity simply collapses. 

And yet something is missing from this picture. The points at which the attacker must pass, the subdivision points 12 _[,]_[3] 4 _[,]_[7] 8 _[, . . .]_[between][the][attacker][and][Gojo,][form][an][infinite][set.] How large, in a precise mathematical sense, is that set? The answer turns out to require a completely different kind of mathematics. 

## **4 The Lebesgue Measure** 

The subdivision points[1] 2 _[,]_[3] 4 _[,]_[7] 8 _[, . . .]_[ are countably infinite:][they can be listed one by one, indexed by the] natural numbers. To measure the size of such a set, we need a theory of measurement that goes beyond simply counting elements. The framework that makes this precise is the Lebesgue measure, developed by Henri Lebesgue in the early twentieth century, which assigns to every sufficiently well-behaved subset of R a non-negative number representing its total length. The definition proceeds by covering. Given a set _A ⊆_ R, we consider all possible ways to cover _A_ by a countable collection of open intervals _{In}_ , and we ask: what is the smallest total length such a covering can achieve? Formally, the Lebesgue outer measure of _A_ is 

**==> picture [165 x 31] intentionally omitted <==**

where the infimum is taken over all countable coverings by open intervals. For sets that are well-behaved enough to be measurable, this outer measure coincides with the Lebesgue measure _m_ ( _A_ ). Intervals behave 

3 

as expected: 

_m_ ([ _a, b_ ]) = _b − a_ and _m_ ( _∅_ ) = 0 _._ 

Furthermore, for any disjoint measurable sets ( _En_ ), we have _m_ ( _∪[∞] n_ =1 _[E][n]_[) =][ �] _[∞] n_ =1 _[m]_[(] _[E][n]_[).] 

The set _Z_ = _{_ 2[1] _[,]_[3] 4 _[,]_ 8[7] _[, . . .][}]_[of][Zeno][subdivision][points][is][countably][infinite:][its][elements][can][be][listed] one by one as _zn_ = 1 _−_ 21 _[n]_[for] _[n][∈]_[N][.][We][claim][that][this][set,][despite][containing][infinitely][many][points,] has Lebesgue measure zero. The proof is a direct application of the covering definition, and it is worth spelling out in full. 

_Proof._ Let _ε >_ 0 be arbitrary. For each _n ≥_ 1, cover the point _zn_ = 1 _−_ 21 _[n]_[with][the][open][interval] 

**==> picture [138 x 20] intentionally omitted <==**

which has length _|In|_ = 2 _ε[n]_[.][The collection] _[ {][I][n][}][∞] n_ =1[covers] _[ Z]_[entirely, and the total length of the covering] is 

**==> picture [181 x 28] intentionally omitted <==**

Since _ε >_ 0 was arbitrary, the infimum of the total lengths of all such coverings is zero. Therefore _m_ ( _Z_ ) = 0. 

This result holds for any countably infinite set, not just the Zeno subdivision points. A set can contain infinitely many elements and yet occupy no length whatsoever on the real line. The infinity of the elements and the size of the set, measured by length, are completely independent notions. 

The implication for Gojo’s Infinity is striking. The barrier does not consist of a solid interval of space. It consists of countably many points, and countably many points have Lebesgue measure zero. Measured with the full precision of modern mathematics, the obstacle that Infinity places between the attacker and Gojo occupies no space at all. It is, in the language of measure theory, a negligible set. 

**==> picture [344 x 101] intentionally omitted <==**

Figure 5: The covering construction in the proof that _m_ ( _Z_ ) = 0. Each point _zn ∈ Z_ is enclosed in an open interval _In_ of length 2 _ε[n]_[.][The][intervals][shrink][rapidly][as] _[n]_[increases,][and][their][total][length][is] � _∞n_ =1 2 _ε[n]_[=] _[ ε]_[.][Since] _[ε >]_[ 0][is][arbitrary,][the][infimum][of][all][such][coverings][is][zero,][and][so] _[m]_[(] _[Z]_[) = 0.] 

4 

**==> picture [387 x 149] intentionally omitted <==**

**----- Start of picture text -----**<br>
What Infinity appears to be What measure theory reveals<br>barrier?<br>Solid<br>attack z 1 z 2 z 3 · · ·<br>Attacker Gojo Attacker Gojo<br>m ( Z ) = 0<br>infinitely many points,<br>Perceived barrier: solid zero total length<br>blocked<br>**----- End of picture text -----**<br>


Figure 6: Gojo’s Infinity appears solid (left), but measure theory reveals it consists of countably many points with _m_ ( _Z_ ) = 0 (right). If the barrier is negligible in length, what actually stops the attack? The answer lies in the geometry of space itself. 

## **5 Riemannian Geometry: Infinity as a Metric Transformation** 

The Lebesgue measure tells us that the points of Infinity occupy no space. But this raises an immediate question. If the barrier has measure zero, why does every attack still slow to a halt before reaching Gojo? The answer came from the author of Jujutsu Kaisen himself. 

In a 2021 collaboration with researchers from the RIKEN institute published in Jump GIGA, Gege Akutami worked with a team of mathematicians and engineers to formalise the mechanism behind Infinity. They concluded that Infinity is not merely a subdivision of distance. It is a transformation of the metric by which distance is measured. 

To understand what this means, it helps to think about how distances are measured in curved spaces. In ordinary Euclidean space, the distance between two nearby points is given by _ds_[2] = _dx_[2] + _dy_[2] + _dz_[2] . In a Riemannian manifold, this is replaced by 

**==> picture [92 x 23] intentionally omitted <==**

where _gij_ is the metric tensor, a matrix that encodes how distances are measured at each point in space. Think of _dx_ as the physical step the attacker takes, and _ds_ as the actual distance the universe forces them to travel. 

The RIKEN team proposed a specific form for this tensor, constructed via a Gaussian kernel function: 

**==> picture [275 x 25] intentionally omitted <==**

This is a masterstroke of mathematical modelling. The Gaussian kernel _K_ ( _x, y_ ) measures similarity: it equals 1 when _x_ = _y_ and decays exponentially as the Euclidean distance _|x − y|_ grows. By placing this exponential function inside the definition of the metric tensor _gij_ , the geometry of space becomes highly non-linear. 

Far from Gojo, _gij_ approximates the standard identity matrix, meaning _ds ≈ dx_ ; space behaves normally. But as an attacker’s coordinates approach Gojo’s ( _x → y_ ), the tensor _gij_ forces the metric to blow up. In practical terms, as Sonoda explained, it is as if the density of the ruler has changed. A physical step of _dx_ = 0 _._ 1 metres far from Gojo might translate to a felt distance of _ds_ = 0 _._ 1. But near Gojo, that exact same physical step of _dx_ = 0 _._ 1 is stretched by the exponential weight of the metric 

5 

tensor into a staggering distance of _ds_ = 10, then _ds_ = 100, scaling infinitely. The attacker experiences the distances as expanding without limit, even as their Euclidean position barely changes. 

Figure 7: Image: Hino (RIKEN), reproduced from Gege Akutami, _Jujutsu Kaisen Abyss of Math Course_ , Jump GIGA Summer 2021, Shueisha. 

What makes this particular choice of kernel striking is that it comes from machine learning rather than physics: the same mathematical tool used to define similarity between images or music recommendations is what defines the geometry of space around Gojo. 

**==> picture [450 x 186] intentionally omitted <==**

**----- Start of picture text -----**<br>
The metric function g ( x )<br>5<br>i Same dx , different felt distance ds<br>steep |<br>≈ 4 . 1 4 eee ee ee LLL LLL I|<br>|<br>|<br>3 i]i Step A Step B<br>(far from Gojo) (near Gojo)<br>1 ds ≈ 0 . 10 ds ≈ 0 . 20<br>2 ——_e—_¢—__+____—__-—__+>—_®-—_ —_—— Gojo x<br>|<br>≈ 1 . 0 1 | 0 0 . 2 0 . 4 0 . 6 0 . 8 0 . 9 1<br>4 or<br>flat i] dx = 0 . 1 dx = 0 . 1<br>0<br>x<br>0 0 . 2 0 . 4 0 . 6 0 . 8 1<br>— — Gojo Same Euclidean step dx = 0 . 1,<br>Step A Step B but Step B feels twice as long.<br>)<br>x<br>(<br>g<br>**----- End of picture text -----**<br>


Figure 8: Left: the metric function _g_ ( _x_ ) is nearly flat far from Gojo but rises steeply as _x_ approaches his position. Right: two steps of identical Euclidean length _dx_ = 0 _._ 1 at different locations. Step A, taken far from Gojo where _g ≈_ 1 _._ 0, produces a felt distance _ds ≈_ 0 _._ 10, indistinguishable from ordinary space. Step B, taken near Gojo, where _g ≈_ 4 _._ 1, produces _ds ≈_ 0 _._ 20 despite the same physical displacement. As the attacker draws closer, _g_ ( _x_ ) grows without bound, and each successive step feels longer than the one before. 

The set _Z_ of subdivision points has Euclidean measure zero. But under the kernel-induced metric, distances near Gojo’s position are amplified by the factor _gij_ , and the measure of the same set in the distorted geometry can be infinite. The barrier that appears negligible in the flat geometry of Lebesgue theory becomes, in the curved geometry that Infinity creates, an impenetrable wall. The same set of points, measured by two different rulers, yields two completely different answers. 

There is a simpler way to picture what the kernel-induced metric does. Think of a single function Ω( _x_ ) that measures how much the ruler is stretched at each point _x_ between the attacker and Gojo. Figure 10 shows this directly. Far from Gojo, Ω( _x_ ) is flat, and distances are measured normally. Closer to Gojo, Ω( _x_ ) rises steeply, making every step feel longer. What matters most is that this curve is smooth and unbroken across the entire space, and it is precisely this smoothness that the next section will put under pressure. 

6 

## **6 Mahoraga’s Adaptation and the World Cutting Slash** 

Two things are now clear about Gojo’s Infinity. Its subdivision points form a set of Lebesgue measure zero, negligible in the flat geometry of the real line. And the kernel-induced metric amplifies distances near Gojo’s position, making the barrier feel impenetrable from within the distorted geometry. But Ryomen Sukuna found a way through, and the path he took reaches deeper than either geometric series or Lebesgue measure. 

Figure 9: Mahoraga adapting to Gojo’s Infinity during their battle. Image source: Jujutsu Kaisen Wiki (Fandom), _Eight-Handled Sword Divergent Sila Divine General Mahoraga_ , retrieved March 2026. Original work by Gege Akutami, Shueisha. 

Sukuna’s strategy was to use Mahoraga. Mahoraga adapts to any technique it encounters. Against Gojo’s Infinity, the wheel turned five times before Mahoraga found an answer. After a few adaptations, Mahoraga stopped targeting Gojo and started targeting the space around him. By aiming at the space that contained him rather than the person inside it, Mahoraga bypassed Infinity entirely. Sukuna modified his Dismantle technique to do the same. By expanding his target from Gojo to reality itself, the resulting slash severed Infinity, space, and Gojo simultaneously. 

**==> picture [405 x 140] intentionally omitted <==**

**----- Start of picture text -----**<br>
Continuous metric (Infinity intact) Discontinuous metric (World Cutting Slash)<br>cut<br>i<br>steep near Gojo |<br>|<br>|<br>! |<br>! |<br>! |<br>! |<br>! |<br>! |<br>! |<br>! |<br>flat !!! continuitydestroyed |||<br>/ y<br>x x<br>Gojo Gojo<br>) )<br>x x<br>Ω( Ω(<br>**----- End of picture text -----**<br>


Figure 10: The conformal factor Ω( _x_ ) defining Infinity’s metric (left): smooth and continuous, it grows rapidly as the attacker approaches Gojo, making every step feel longer. The World Cutting Slash (right) severs the continuity of Ω( _x_ ) at a single point, rendering the metric undefined across the cut. Infinity is not penetrated; the space carrying it is destroyed. 

What Mahoraga discovered, and what Sukuna then replicated, is a single operation with a precise mathematical meaning. Infinity depends, at its foundation, on Ω( _x_ ) being continuous across space. Any ordinary attack must cross the points of _Z_ one by one, and the distorted metric makes each crossing feel longer than the last. But Mahoraga’s adaptation ignored _Z_ entirely. It aimed at the spatial fabric itself, 

7 

severing the continuity of Ω( _x_ ) at a single point. A cut that destroys continuity does not need to cross any particular distance. It renders the metric undefined across the severed region. The barrier ceases to exist not because it was penetrated but because the space that carried it was torn apart. 

Sukuna only need to watch Mahoraga long enough. Mahoraga had found, through five rotations of a wheel rather than any calculation, that Infinity has a blind spot that it cannot defend against an attack aimed not at its points but at the topology of the space that holds them. Nothing in Infinity’s construction protects against an operation that ignores its points and severs its space. Sukuna did not overpower Gojo’s technique. He asked a question that was never built to answer. 

Figure 11: Ryomen Sukuna using the World Cutting Slash to defeat Gojo’s Infinity. Image source: Jujutsu Kaisen Wiki (Fandom), _Ryomen Sukuna_ , retrieved March 2026. Original work by Gege Akutami, Shueisha. 

## **7 Conclusion** 

So, is Gojo’s Infinity mathematically undefeatable? The answer depends entirely on which mathematical language you use to ask the question. 

In the languages of geometric series and Lebesgue measure, the technique is fragile. It is merely a paradox of limits and a set of measure zero ( _m_ ( _Z_ ) = 0) that can be surrounded and rendered negligible, just as Mahoraga accomplished through adaptation. However, under the lens of Riemannian geometry, Infinity becomes a formidable defence that exponentially distorts the metric space itself. Finally, topology reveals that even such a robust structure can fall if one severs the continuity of the space that supports it, exactly as Sukuna’s World Cutting Slash did. 

Of course, applying pure mathematics to a fictional universe has its inherent limitations. In Jujutsu Kaisen, variables like ’Cursed Energy’ and authorial intent do not obey the strict axioms of real analysis. The RIKEN model is a brilliant translation of the manga’s logic, but it still tries to cage magic inside an equation. No matter how beautiful the geometry, math simply cannot map the unpredictable nature of cursed energy. 

Yet, this does not diminish the brilliance of the technique. Gojo Satoru built his ultimate defence on what sounded like a simple division of space. It took four of the deepest ideas in modern mathematics, such as convergence, measure, metric geometry, and topology, to fully understand why it stood, and ultimately, why it could fall. That, in the end, is what mathematics does best. It does not just calculate, but it illuminates. 

8 

## **References** 

- [1] R. G. Bartle, _The Elements of Integration and Lebesgue Measure_ , John Wiley & Sons, 1996, p. 19. 

- [2] R. G. Bartle and D. R. Sherbert, _Introduction to Real Analysis_ , 4th ed., John Wiley & Sons, 2011, pp. 94–101. 

- [3] J. M. Lee, _Introduction to Riemannian Manifolds_ , 2nd ed., Springer, 2018. 

- [4] J. R. Munkres, _Topology_ , 2nd ed., Prentice Hall, 2000. 

- [5] Jujutsu Kaisen Wiki, _Satoru Gojo_ , `https://jujutsu-kaisen.fandom.com/wiki/Satoru_Gojo` , retrieved March 2026. 

- [6] Jujutsu Kaisen Wiki, _Limitless_ , `https://jujutsu-kaisen.fandom.com/wiki/Limitless` , retrieved March 2026. 

- [7] Jujutsu Kaisen Wiki, _Eight-Handled Sword Divergent Sila Divine General Mahoraga_ , `https://jujutsu-kaisen.fandom.com/wiki/Eight-Handled_Sword_Divergent_Sila_Divine_ General_Mahoraga` , retrieved March 2026. 

- [8] Jujutsu Kaisen Wiki, _Ryomen Sukuna_ , `https://jujutsu-kaisen.fandom.com/wiki/Sukuna` , retrieved March 2026. 

- [9] Tempenensis, _Jujutsu Kaisen: Abyss of Math Course, Part 2_ (translation of Jump GIGA Summer 2021, Shueisha), `https://tempenensis.tumblr.com/post/658588987455422464` , retrieved March 2026. 

9 

