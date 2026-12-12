# Speaker notes for the earlier talk

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University

The 10-minute slot uses 13 slides and a nine-minute speaking route, leaving one minute for pauses.

1 → 2 → 3 → 5 → 6 → 7 → 10 → 11 → 13 → 14 → 18 → 20 → 22

### The spoken route

- **0:00 · Opening** — Where would you wait?
- **0:38 · Economics** — How do we find each other?
- **1:55 · Human–AI decisions** — Who can see which record?
- **4:05 · Quantum physics** — Can two local readings help?
- **5:35 · Methods and results** — When is the pair worth buying?
- **8:35 · Closing** — What would you pay for?

[13-slide presentation PDF](Q-CoTrust-SaTQuML-10min.pdf) · [Original speaking cards](Q-CoTrust-SaTQuML-10min-Notes.pdf)

[Slides and films](README.md) · [Print the original script](Q-CoTrust-SaTQuML-Speaker-Script.pdf) · [Four Nobel laureates in economics](../../tutorials/econ-101.md#history) · [The distributed human–AI system](../../tutorials/ai-101.md#distributed-first)

<a id="slide-1"></a>

### Opening · Where would you wait?

## 01 · Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

**0:00–0:38** · Economics of coordination

**English**  
Imagine we lose each other at Grand Central. Our phones are dead. Where would you wait? I would try the clock, because I can picture you looking for it too. Today, let’s take that idea from economics to a human and an AI checking a payment. Then we can ask what quantum physics adds, and whether it is worth paying for.

*Pause for a meeting place before mentioning the clock.*

[How economic coordination developed](../../tutorials/econ-101.md#history)

Sources  [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Schelling and Aumann, 2005 Nobel Prize in Economics](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf) · [Schelling’s meeting puzzle, historical background](https://doi.org/10.1111/nejo.12220) · [Official name of the Nobel Prize in Economics](https://www.nobelprize.org/uploads/2021/10/Speakersmanuscript_Economicsciences_2021_Nobelprizelessons.pdf)

<details><summary>Further explanation

The Grand Central scene is an original illustration of Schelling’s focal-point question. His historical example concerned expectations across people, not a rule that requires everyone to meet at the clock.

</details>

The formal name of the award commonly called the Nobel Prize in Economics is The Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel. Thomas Schelling shared the 2005 award with Robert Aumann.

<a id="slide-2"></a>

### Economics · How do we find each other?

## 02 · Four Nobel laureates in economics on coordination

**0:38–1:10** · Economics of coordination

**English**  
Let’s start with economics. Thomas Schelling, a Nobel laureate in economics, asked why some places come to mind for both of us. Three fellow laureates help us go further. John Nash asked whether either of us would change our choice alone. John Harsanyi let us see different things. Robert Aumann asked when we would follow advice. Try their questions with two gates.

*Point to the gate, clock, sealed bid and recommendation.*

[How economic coordination developed](../../tutorials/econ-101.md#history)

Sources  [von Neumann & Morgenstern (1944), as discussed in Harsanyi’s Nobel lecture in economics](https://www.nobelprize.org/uploads/2018/06/harsanyi-lecture.pdf) · [Nash (1950), equilibrium points](https://doi.org/10.1073/pnas.36.1.48) · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Harsanyi (1967), games with incomplete information](https://doi.org/10.1287/mnsc.14.3.159) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Harsanyi, Nash and Selten, 1994 Nobel Prize in Economics](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [Schelling and Aumann, 2005 Nobel Prize in Economics](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf)

<details><summary>Further explanation

Von Neumann and Morgenstern published their foundational book in 1944. Nash studied stability, Schelling equilibrium selection, Harsanyi incomplete information and Aumann the incentive to obey correlated recommendations. The four images illustrate the questions.

</details>

<a id="slide-3"></a>

## 03 · If both people want to meet, why can they still miss?

**1:10–1:55** · Economics of coordination

**English**  
Suppose you pick East. If I pick East too, we meet and each earn one point. West works just as well if we both go there. That’s the green diagonal. Even a coin we toss together beforehand could settle which gate to use. But what if something happens after we toss it, and only one of us sees it?

*Trace the two paths to East, then compare the two diagonal cells. East = 0  ·  West = 1  ·  A chooses a, B chooses b*

[How economic coordination developed](../../tutorials/econ-101.md#history)

Sources  [Nash (1950), equilibrium points](https://doi.org/10.1073/pnas.36.1.48) · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [History of the coordination game, with sources and the meeting matrix](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/econ-101.md#history)

<details><summary>Further explanation

A is the row player and B the column player. A’s payoff is listed first. Both pure matching profiles are Nash equilibria. An advance convention can select either gate; it cannot report a newly discovered closure unless there is a timely message.

</details>

<a id="slide-4"></a>

## 04 · Why can a team with one goal still fail?

**Backup** · Economics of teams

**English**  
Stay in the station. A dispatcher sees train times and sets departure. An attendant sees the crowd and controls the gate. Both want orderly boarding. Marschak and Radner asked which local rules maximize a team's expected payoff. Simon asked how organizations assign decisions when time and attention are scarce. Who acts at the second site?

*Point to the timetable and the queue, then introduce the executor. From meeting to two jobs at the station*

[How economic coordination developed](../../tutorials/econ-101.md#history)

Sources  [Marschak (1955), Elements for a Theory of Teams](https://doi.org/10.1287/mnsc.1.2.127) · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Newell and Simon, 1975 ACM Turing Award lecture](https://doi.org/10.1145/360018.360022) · [Simon (1978), decisions in organizations](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf)

<details><summary>Further explanation

The station is a teaching illustration of decentralized team decisions. Marschak and Radner formalized common payoffs with different information. Simon shared the 1975 ACM A.M. Turing Award in computing with Allen Newell and won the 1978 Nobel Prize in Economics.

</details>

Herbert Simon shared the 1975 ACM A.M. Turing Award in computing with Allen Newell. He received the 1978 Nobel Prize in Economics for his research on decision-making within economic organizations.

<a id="slide-5"></a>

### Human–AI decisions · Who can see which record?

## 05 · What is a distributed human–AI decision system?

**1:55–2:35** · Distributed human–AI decisions

**English**  
That brings us to human–AI decisions. A customer asks, “Why was I charged twice?” The person at the shop sees the receipt. The platform’s AI sees the ledger. By the deadline each can act only at its own desk. That is what distributed means here. Two people could face the same separation. With software at one desk we can vary how quickly and accurately that desk acts. Could it simply ask the shop?

*Let the G1 extend its arm. Advance when both desks return to the shared still. Two local choices still determine one outcome*

[Distributed information and authority](../../tutorials/ai-101.md#distributed-first) · [Humanoid animation](../../../media/tutorials/humanoid-handoff.mp4)

Sources  [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fügener, Walzner & Gupta (2026), automation and augmentation](https://doi.org/10.1287/mnsc.2024.05684) · [Vaccaro, Almaatouq & Malone (2024), human–AI combinations](https://doi.org/10.1038/s41562-024-02024-1) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Definition and comparison of human–AI decision systems](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/ai-101.md#distributed-first) · [Unitree G1 model, MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/98a70c569c4c1b6da467a20012f766ee1f8dc521/unitree_g1)

<details><summary>Further explanation

The Unitree G1 is a scripted, kinematic stand-in for a local executor, rendered with MuJoCo. The benchmark can also use software alone or a second human. A physical robot is optional. Shared entanglement may change how the two actions line up although neither desk receives the other’s current evidence. The matched two-human comparison holds information, timing and review rights fixed.

Unitree G1

</details>

<a id="slide-6"></a>

## 06 · Can the platform just combine the two warnings?

**2:35–3:15** · Application

**English**  
Yes, if the reply arrives in time. Say the receipt shows a warning. The shop sends “yes”. The platform asks, “Did either record warn?” That little word “or” is the whole rule. With timely, truthful reports, all four cases come out right. So if a real platform can do this, use it. What happens when the two desks have to commit before a reply can arrive?

*Trace the single merchant bit to the platform. Pause at four out of four. A timely message can carry a new fact*

[Direct OR and fixed XOR](../../tutorials/one-claim.md#decode) · [Test the receivers in the Colab notebook](../../tutorials/notebooks/econ-101.ipynb) · [Play the scene](../../../media/tutorials/opening.mp4)

Sources  [Timely raw-OR control and executable comparison](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md#decode) · [Q-CoTrust ClaimVerify target and input model](https://github.com/sunshineluyao/Q-CoTrust/blob/main/src/qcotrust/adapters.py) · [Q-CoTrust working paper and benchmark](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/working-paper/README.md) · [Unitree G1 model, MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/98a70c569c4c1b6da467a20012f766ee1f8dc521/unitree_g1)

<details><summary>Further explanation

Let x and y denote the local warning flags. The operational question in this illustration is t = x OR y. Set the transmitted actions to a = x and b = y and let an authorized common receiver compute a OR b by the deadline. The four flags 00, 01, 10, 11 give 0, 1, 1, 1. This also works when B is the common receiver because B already has y. The success rate for reproducing the OR of the observed flags is 1 under any input distribution with faithful delivery. This is not a claim about the accuracy of fraud detection or the customer’s ultimate legal entitlement. No-upload rules for whole documents alone do not rule out sending one authorized bit. The study would need to establish deadlines, permissions and interface constraints in a particular institution before drawing an adoption conclusion.

x、y

</details>

<a id="slide-7"></a>

## 07 · Can we win by matching, just as at the station?

**3:15–4:05** · Application

**English**  
Look for the same green diagonal. At the station, our destinations had to match. Here, the team’s report must match what the records show. If both records warn and the team reports a warning, it wins. Our benchmark assigns a code to the buttons: different means warning, same means no warning. That’s exclusive OR, or XOR, ordinary logic. A platform free to use ordinary OR could still solve every case. Under our fixed code, how often can two separated desks get the answer right?

*Compare the two green diagonals.*

[Direct OR and fixed XOR](../../tutorials/one-claim.md#decode) · [Test the receivers in the Colab notebook](../../tutorials/notebooks/econ-101.ipynb) · [Play the scene](../../../media/tutorials/claim-round.mp4)

Sources  [Timely raw-OR control and executable comparison](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md#decode) · [Warren et al. (2026), two arbitration rules, Nature Cancer](https://doi.org/10.1038/s43018-026-01128-z) · [John Watrous, CHSH game, IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game) · [Q-CoTrust ClaimVerify target and input model](https://github.com/sunshineluyao/Q-CoTrust/blob/main/src/qcotrust/adapters.py) · [NIST, classical exclusive OR truth table](https://csrc.nist.gov/glossary/term/exclusive_OR)

<details><summary>Further explanation

A and B are desks. The lower-case x and y are what they see. The lower-case a and b are the two actions they choose. Write East as 0 and West as 1 on slide 3. A team meets when a XOR b = 0. ClaimVerify instead sets the required relation from the two observed records: a XOR b = x OR y. The platform can miss a warning, or raise a false warning when neither record warns. “No warning” says only that the records show no flag. The +2 and −2.10 examples are shared scoring points, before resource fees, not business profit. The experiment asks whether separated sites can output a and b such that their parity a XOR b equals the target x OR y. This is an imposed decision interface. It does not follow from the one-bit budget, from the presence of AI, or from the privacy of full records. Each site can use any local rule of its own flag and any shared classical randomness. Across the four types, every deterministic local rule pair has even parity over its four predicted answers, while the target sequence 0,1,1,1 has odd parity. At least one type is missed; truthful reporting already wins three. Shared lotteries cannot improve that 75% uniform ceiling. With no timely communication, perfect execution, no review and an ideal Bell pair, the optimum is (1 + 1/√2)/2. This is a conditional gain of 10.36 percentage points over the fixed-interface classical strategies. If the platform can pool the raw bits and apply OR at decision time, classical accuracy already reaches 100%. The numerical comparison is gross accuracy before fees. In Warren et al. (Nature Cancer, 2026), the retrospective human–AI arm paired the historical first reader with an AI reader. Center 1 arbitrated if the recall recommendations differed for either breast. Center 2 arbitrated if either reader recommended recall. The first is XOR on binary recommendations for each breast, followed by OR across breasts; the second is an any-recall rule. Both use a classical comparison, and patient care was unaffected by this reader study. Detecting a difference between two judgments is a different target from detecting any warning across merchant and ledger. Field adoption requires evidence for the actual decision rule, the deadline and the cheapest timely classical comparator.

</details>

The two matrices have different axes. The station table uses one choice per traveler. In the claim table the row is fixed by the two records and the column is the team report. The row is not a third player or a clue shown to either worker. The original action payoff matrix on page 8 remains valid. If equal local buttons always won independently of the records, both desks could press zero and win every time using a classical rule. Slide 27 is a genuine two-agent same-destination task.

<a id="slide-8"></a>

## 08 · What can each office know when it chooses?

**Backup** · Application

**English**  
Follow one case. The receipt warns and the ledger shows no warning. The dotted line joins two points B cannot distinguish. It cannot see which action A chose, so its local rule must work at both points. Even with the same goal, information limits the team.

*Trace the information set before choosing a leaf. Read the four leaves like four gate choices*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees](../../tutorials/one-claim.md)

Sources  [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808)

<details><summary>Further explanation

Follow one case down this tree. A sees a warning, B sees a clear record. The dotted line joins what B cannot distinguish: whether A chose zero or one. B must use the same local rule at both nodes. The four endings show both actions. A rule that always gives opposite answers wins this case and loses when both records are clear.

</details>

<a id="slide-9"></a>

## 09 · What does measuring one qubit tell us?

**Backup** · Quantum physics

**English**  
A qubit gives one of two readings when measured in a chosen direction. The arrow shows how a prepared qubit responds to different directions. In the state shown, a vertical measurement gives zero or one with equal probability. What changes if two such systems are prepared together?

*Show the arrow and the vertical measurement direction. A measurement can supply one local choice*

[Quantum 101](../../tutorials/quantum-101.md#qubit) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/qubit.mp4)

Sources  [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html)

<details><summary>Further explanation

Physicists offer a different kind of shared resource. Before putting two pieces together, take one qubit. It is a system with two possible readings when we ask a particular yes-or-no question. The arrow on the sphere records how this prepared state will respond to different measurement directions. For the state shown, measure along the usual vertical direction and zero and one are equally likely. A single such reading gives either office just one local bit. Why would having two help?

</details>

<a id="slide-10"></a>

### Quantum physics · Can two local readings help?

## 10 · What do two desks read from one Bell pair?

**4:05–4:48** · Quantum physics

**English**  
Now for the physics. Aspect, Clauser and Zeilinger shared the 2022 Nobel Prize in Physics for experiments on entanglement. A qubit is a unit of quantum information. Measure it and you read zero or one. Physicists call two qubits prepared together in this particular state a Bell pair. Give one half to each desk. With the same standard setting their readings match, like a shared coin. The surprise comes when each desk picks a setting using its own record. Watch what happens to the two readings together.

*Play the pair and point to both zeros.*

[Read the two digits and count 100 trials](../../tutorials/quantum-101.md#hundred) · [PennyLane Colab](../../tutorials/notebooks/quantum-101.ipynb)

Sources  [Quantum 101, paired readings and repeat-trial lab](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/quantum-101.md#hundred) · [CERN on Bell and the 2022 Nobel Prize in Physics](https://home.cern/news/news/knowledge-sharing/cern-congratulates-winners-2022-nobel-prize-physics) · [Aspect, Clauser and Zeilinger, 2022 Nobel Prize in Physics](https://www.nobelprize.org/prizes/physics/2022/press-release/)

<details><summary>Further explanation

John Bell was the physicist who showed how correlations across several settings test local shared-instruction models. Alain Aspect, John Clauser and Anton Zeilinger shared the 2022 Nobel Prize in Physics for experiments with entangled photons. The prepared state is Φ⁺ = (|00⟩ + |11⟩)/√2. In |01⟩ the first digit describes the left qubit and the second the right. The square of each nonzero amplitude 1/√2 is 1/2. Preparing a fresh pair for each measurement gives these probabilities across trials. One can prepare the state by applying H to the first qubit and a controlled flip to the second. The joint state cannot be factored into two single-qubit pure states. A shared coin reproduces the one-setting observation; the four-setting Bell comparison is the test.

</details>

<a id="slide-11"></a>

## 11 · What happens in 100 repeats of one warning case?

**4:48–5:35** · Quantum physics

**English**  
Take one case: only the receipt warns. Over a hundred fresh ideal pairs, about eighty-five reports correctly say “warning” and the rest miss it. Each desk still sees a random bit. Across all four equally likely cases, the ideal pair gets about 85 in 100 right. The best advance plan using a shared coin gets 75 under the same rules. The receipt never travels. Better odds might help the customer. Are they worth the price?

*Point once to a hit and once to a miss.*

[Read the two digits and count 100 trials](../../tutorials/quantum-101.md#hundred) · [PennyLane Colab](../../tutorials/notebooks/quantum-101.ipynb)

Sources  [Quantum 101, paired readings and repeat-trial lab](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/quantum-101.md#hundred) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [John Watrous, CHSH game, IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game)

<details><summary>Further explanation

A local flag chooses a measurement setting; a button action is its local measurement result. For this receipt-only warning the left axis is 90° and the right axis −45°, measured as Bloch-axis directions in the same real plane. Their separation θ is 135°. For Φ⁺, P(match)=(1+cos θ)/2 and P(differ)=(1−cos θ)/2. Here P(differ)=(1+1/√2)/2≈0.853553. Two equally likely ways to differ, 01 and 10, each occur with probability 0.426777. The matching pairs 00 and 11 each occur with probability 0.073223. About 85 and 15 per 100 are rounded expectations. The demonstration is conditional on one input type. One classical plan could always win this known type; the 75% classical ceiling is across all four equally likely types under a single fixed pair of local rules. A timely authorized OR receiver is 100% accurate on this target. Each separate reading remains fair at every setting.

</details>

<a id="slide-12"></a>

## 12 · What can the offices coordinate without a call?

**Backup** · Economics and AI

**English**  
Consider all four equally likely pairs of private records. Every classical local plan misses at least one pair. Even a lottery over plans reaches at most 75 percent. With the Bell pair and these measurement settings, success reaches 85.36 percent on each type. Both offices still act separately.

*Point to the four record types. From one gate rule to four warning cases*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

Sources  [Harsanyi's Nobel lecture in economics, private information](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171)

<details><summary>Further explanation

What can the offices coordinate without a call? John Harsanyi, a recipient of the 1994 Nobel Prize in Economics, called information known privately before acting a type. With four equally likely type pairs, every classical local plan misses at least one. Drawing a plan together in advance gives at most 75 percent. Each Bell measurement depends on its own flag and reaches 85.36 percent on every type. Both offices still act separately.

</details>

<a id="slide-13"></a>

### Methods and results · When is the pair worth buying?

## 13 · What does it mean to separate the three roles?

**5:35–6:20** · Economics and AI

**English**  
That price question leads to our experiment. Follow the same payment through three decisions. First, what rule should each desk follow? That’s analysis, A. Next, do we have a usable pair when this payment arrives? That’s supply, I. Finally, should we use it, use the usual rule, or send an eligible case to an expert? That’s oversight, T. Separating the roles lets us give both teams the same right to review, then test what the plan and the pair supply add together.

*Trace A, I and T on the original poster.*

[Original poster, Figure 1](https://github.com/sunshineluyao/Q-CoTrust/blob/main/figures_camera_ready/poster/Q-CoTrust-NeurIPS-2026-Poster.pdf) · [AI 101](../../tutorials/ai-101.md)

Sources  [Zhang, original NeurIPS 2026 poster, Figure 1](https://github.com/sunshineluyao/Q-CoTrust/blob/main/figures_camera_ready/poster/Q-CoTrust-NeurIPS-2026-Poster.pdf) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668)

<details><summary>Further explanation

Figure 1 is reproduced directly from the Q-CoTrust NeurIPS 2026 poster. Capital A in this figure means the analytical institutional role, I means infrastructure and T means trust controls. The site names A and B label the two desks elsewhere. The lower-case a and b always denote local choices. When comparing resources, both teams retain the same feasible classical choices, fallback and review rights.

</details>

Each of the three switches can be on or off, giving eight configurations. A alone models an ideal correlation policy without consuming a pair. I models finite stock, declining quality and a per-use cost. T checks availability and quality and can select a strong classical fallback or eligible high-risk review. The 111 versus 001 comparison enables A and I together while holding T and expert eligibility fixed. It estimates their combined incremental value.

<a id="slide-14"></a>

## 14 · Where does a pair strictly improve team value?

**6:20–7:05** · Team theory

**English**  
Imagine you pay the bill. Watch the pair’s bar shrink as its price rises. At some point the expert is the better buy. The 96 percent here means the expert gets 96 out of 100 referred cases right, on average. Our adoption rule follows: buy the pair only when a plan using it beats every available alternative after costs. Does that ever happen in the simulation?

*Let the bar shorten as you ask who pays.*

[Theorem, notation and proof](../../tutorials/adoption-theory.md#region)

Sources  [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Quantum 101, paired readings and repeat-trial lab](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/quantum-101.md#hundred) · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455)

<details><summary>Further explanation

Row 1 applies to the prepared Φ⁺ state with coplanar real measurement directions separated by θ. The winning probability is P(match) when matching earns the reward and 1−P(match) when differing earns the reward. Row 2 prices each feasible policy π. Its base value bπ averages the gross score and deducts other costs. nπP and nπR are expected pairs and reviews per case; cP and cR are the per-use prices. Under a finite menu, fixed input mix and expert quality, equal classical options and additive per-use prices, one pair-consuming π strictly beats every conventional ρ exactly when nπP cP + (nπR − nρR)cR < bπ − bρ for every ρ (nρP=0). Intersect comparisons for one π and take the union across consuming π. Equality with the best classical option is a tie. A conventional menu with perfect direct OR can already be optimal.

</details>

<a id="slide-15"></a>

## 15 · Which values of one parameter favor the pair?

**Backup** · Team theory

**English**  
Read one green range at a time. At review fee 0.50 and expert accuracy 96 percent, the pair price must be under about 0.06357. At pair price 0.055 and the same accuracy, review must cost over about 0.49143. Hold both prices: the expert threshold is about 96.209 percent.

*Read the two fixed conditions before each interval. How much is a better coordination rule worth?*

[Team optimum and proofs](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources  [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Milgrom & Segal (2002), value envelopes](https://doi.org/10.1111/1468-0262.00296) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation

Read the green part of each line. Keep review at 0.50 and expert success at 96 percent: a pair earns its price below about 0.06357. Keep pair price at 0.055 and expert success at 96 percent: review must cost more than about 0.49143. Hold both prices: the expert must succeed less than about 96.209 percent. The fourth line uses a different menu. Two policies with different review workloads can win at opposite ends.

</details>

<a id="slide-16"></a>

## 16 · When does a better expert change the decision?

**Backup** · Team theory

**English**  
Which success rate is this? Among referred high-risk cases the expert resolves 96 percent correctly. At these prices the local pair narrowly wins. Replace that expert with one who always succeeds and review wins. This is the quality an institution would need to measure.

*Read across a row and compare the net points. Compare a local rule with asking for help*

[Team optimum and proofs](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources  [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation

Suppose both prices are posted. The pair earns 1.3446 points per claim and already beats the local classical rule at 0.975. Against a 96-percent expert, it also beats review. Against a perfect expert it loses. The crossing is 96.209 percent to three decimals. The denominator here is the set of referred high-risk cases. It tells an institution precisely which accuracy to measure.

</details>

<a id="slide-17"></a>

## 17 · Who gains, and how much expert work is saved?

**Backup** · Team theory

**English**  
In the ideal four-type case, the pair raises the success of the hardest type from 75 to 85.36 percent against a balanced classical lottery. To reach 90 percent accuracy with random referral, expert workload falls from about 71 to 44 percent. These are case types. Demographic fairness requires data about applicants.

*Compare the worst-case level and the equality gap separately. Who misses out, and how much help is needed?*

[Team optimum and proofs](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources  [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<details><summary>Further explanation

Who benefits? In the four-type example we can protect the hardest type. Fairly mixing classical rules serves each type correctly 75 percent of the time; the ideal pair serves each at 85.36 percent. Both type gaps are zero. If the institution wants 90 percent correct and assigns review by lottery, the required expert workload drops from 71.43 to 43.63 percent. Demographic fairness needs applicant-level outcomes.

</details>

<a id="slide-18"></a>

## 18 · When did the full system earn more?

**7:05–7:53** · Study results

**English**  
Yes, in nine of the ninety settings. Each dot stands for one combination of prices and expert accuracy. All nine wins came at the two lowest pair prices. Twenty-four settings favored ordinary handling with the same review rights. In the other fifty-seven, the data leave the winner uncertain. So the price of a pair mattered here. The simulations leave open whether low and high review fees systematically favor it.

*Point to one filled dot and one open circle.*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources  [90 trained comparisons](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/trained_grid.csv) · [Three conditional theorems and validation](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/README.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md)

<details><summary>Further explanation

How much survives in the trained system? We tested all six pair prices, three review fees and five expert accuracies on three tasks and thirty paired seeds. Each number is the full system’s extra net points per thousand cases. Using intervals that cover all ninety comparisons together, nine settings favor the full system, twenty-four favor the classical team, and fifty-seven remain uncertain. All nine leads occur at the two lowest pair prices.

</details>

<a id="slide-19"></a>

## 19 · Why is the middle review price uncertain?

**Backup** · Study results

**English**  
With free pairs and a 96-percent expert, the trained gain falls then rises as review gets dearer. Different referral policies can produce that shape in theory. In these data the direct comparison between the endpoints and the middle includes zero, so this dip remains uncertain.

*Compare a test of the dip with a test of one cell. Does paying for help change the best plan?*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources  [90 trained comparisons](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/trained_grid.csv) · [Direct tests of the review-fee dip](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/review_shape.csv) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation

Hold the pair price at zero and the expert at 96 percent. Across the three review fees the trained gains first fall and then rise. A separate theory example has two strict bands because two policies refer different numbers of cases. Here the direct endpoint-versus-middle comparison includes zero, and no price-and-quality slice has both endpoints above the middle at simultaneous 95 percent coverage. The pattern remains uncertain in these data.

</details>

<a id="slide-20"></a>

## 20 · What does this benchmark add to coordination research?

**7:53–8:35** · Study results

**English**  
Why put those comparisons in one paper? Look at the original figure. On the left, physicists study how readings line up, network researchers ask whether a pair arrives, and work on trust asks when to rely on someone else. Follow our row on the right. One customer experiences all three decisions on the same payment. Bringing them together lets us see when better coordination is worth buying and when review is the better choice.

*Start at panel A, then point to the last row of panel B.*

[AI 101](../../tutorials/ai-101.md#staffing) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources  [Working paper, Fig. 1 (p. 6), landscape and evidence coverage](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/working-paper/Q-CoTrust-Singapore-Working-Paper.pdf#page=6) · [Zhang, original NeurIPS 2026 poster, Figure 1](https://github.com/sunshineluyao/Q-CoTrust/blob/main/figures_camera_ready/poster/Q-CoTrust-NeurIPS-2026-Poster.pdf) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md)

<details><summary>Further explanation

Why employ an AI at one desk? Either a person or software can operate the same reader. Their wages and execution errors can differ. In this staffing example a more reliable worker becomes worth hiring once the joint plan improves. The maximum worthwhile pair price is 0.049 points per case. Change reliability or wages and the team can choose differently.

</details>

Panel A groups selected work into quantum coordination, network resources and strategic trust. Panel B distinguishes explicit, partial or simulated, and unevaluated coverage. The map is categorical and makes no ranking or priority claim. Pair infrastructure is simulated. The working manuscript labels this Figure 1 (p. 6); the NeurIPS poster labels the same map Appendix Figure 8. The staffing example remains in the AI notebook, in the supplementary notes below, and as a separate exercise.

<a id="slide-21"></a>

## 21 · Does a human–AI team gain more from a pair?

**Backup** · Field test and discussion

**English**  
A field test would compare two humans and a human–AI team, each with and without a ready pair. Give them the same cases and review rights. Record timing, errors, waiting and cost. A difference in gains then has an organizational explanation we can investigate.

*Describe this as a proposed field comparison. Keep the game fixed and change one worker*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees](../../tutorials/one-claim.md)

Sources  [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation

How could a real institution tell? Keep case mix and review rights fixed. Compare two humans and a human–AI team, each with and without a ready pair. Record handoff time, failures to execute, who waits, who receives review and who bears a mistaken decision. Identical handoff and worker reliability produce the same gain for both teams. A measured difference would tell us where AI matters.

</details>

<a id="slide-22"></a>

### Closing · What would you pay for?

## 22 · What would a quantum pair be worth to your team?

**8:35–9:00** · Field test and discussion

**English**  
Back at the station, the clock was enough. At the two desks, a timely message may be enough. And when a message cannot arrive, a pair may help. Schelling asked what lets us find each other. With an AI at one desk, we can ask one question more: which way of working together is worth paying for? Thank you.

*Finish on the person waiting for a correct decision. Would the travelers pay for this resource?*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources  [Ronald Coase, 1991 Nobel Prize in Economics](https://www.chicagobooth.edu/faculty/nobel-laureates/ronald-coase) · [Schelling and Aumann, 2005 Nobel Prize in Economics](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare)

<details><summary>Further explanation

Return to the customer. Schelling taught us to ask which plan people can coordinate on; Aumann, whose advice they will follow. AI changes who can execute a decision and how quickly. Entanglement changes which joint outcomes separated desks can attain. Ronald Coase, winner of the 1991 Nobel Prize in Economics, supplies our closing question: once we count the costs, which arrangement earns a place in this institution?

</details>

<a id="slide-23"></a>

## 23 · What advice could the two offices agree on in advance?

**Backup** · Audience questions

**English**  
Return to Aumann’s question about advice. A signal drawn in advance can recommend different actions to the two offices. Each office still uses its own record. In the equal-type teaching game no mixture of local classical plans can beat three successes out of four. A correlated equilibrium adds an incentive check: each participant must want to follow its recommendation.

*Play the advance-plan clip and identify the information it uses. Would each traveler follow the recommendation?*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/econ.mp4)

Sources  [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-24"></a>

## 24 · How do a human and an AI execute the same rule?

**Backup** · Audience questions

**English**  
Here is a replay of the distributed system. One record stays with the merchant and one with the platform. Each site has authority over a local action. The benchmark can assign a person or software to either site. The replay shows one human and one AI executing the rule. The same separation and the same rights apply when two people execute it.

*Replay once, naming the observation, executor and action at each site. A good gate plan still needs reliable execution*

[AI 101](../../tutorials/ai-101.md#human-ai) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/human-ai-claim.mp4)

Sources  [Definition and comparison of human–AI decision systems](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/ai-101.md#distributed-first) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Fügener, Walzner & Gupta (2026), automation and augmentation](https://doi.org/10.1287/mnsc.2024.05684)

<a id="slide-25"></a>

## 25 · When does sending one bit beat using a pair?

**Backup** · Audience questions

**English**  
What if we buy a phone line? A sends its own warning bit. When it arrives before the deadline, B can choose the right joint answer every time. When it is late, use the best advance plan. With four equally likely cases, timely arrival on about 41.42 percent of calls ties a ready ideal pair. With the repository’s actual simulated claim mix, the tie falls to 38.02 percent. Both calculations assume equal costs and arrival independent of the clues. That gives the institution a number it can measure directly.

*If asked about 25%, it belongs to the three-room task on slide 27. Could one timely message coordinate the desks?*

[Econ 101](../../tutorials/econ-101.md#message-deadlines) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Three game trees](../../tutorials/one-claim.md)

Sources  [Yao (1979), communication complexity](https://doi.org/10.1145/800135.804414) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-26"></a>

## 26 · What if the offices can send one bit in time?

**Backup** · Audience questions

**English**  
Could we just agree to give different answers? Yes, that wins today, but loses when neither desk sees a warning. Across the four equally likely cases, the best advance plan wins 75 percent. Now try calling. Suppose a message between two people arrives on time four times out of five: the team wins 95 percent. If an automated desk commits early and only one call in five gets through in time, messaging wins 80 percent. The ready pair wins 85.36 percent for either team. Speed up the AI’s handoff and calling wins again.

*Keep the case fixed and compare the two handoff deadlines. One timely bit changes what a desk can know*

[AI 101](../../tutorials/ai-101.md#when-quantum-helps) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources  [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-27"></a>

## 27 · Why do the robots meet only 3/8 of the time?

**Backup** · Audience questions

**English**  
For a second illustration, picture two people in rooms one and two of a triangle. Both must move. They meet only if both choose room three. Here the local measurement directions are sixty degrees apart. Equal readings occur three quarters of the time. Equal includes both zero-zero and one-one. Each has half the probability; only one-one takes both people to room three. That is three eighths for these starting rooms. Averaging over all nine starts gives seven twelfths. Always state what was averaged.

*Point first to both matching readouts and then to the single meeting leaf. Meet at the same place, with different exits*

[Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/triangle.mp4)

Sources  [Tucker et al. (2024), quantum-assisted rendezvous on graphs](https://arxiv.org/abs/2405.14951)

<a id="slide-28"></a>

## 28 · Does the pair’s gain depend on the worker?

**Backup** · Audience questions

**English**  
Here is the direct comparison that could disprove the idea that an AI always makes a pair more valuable. A human at the first desk carries out the intended bit correctly 95 percent of the time. With an equally reliable second human, using the pair adds 8.39 percentage points of success. Put an AI at the second desk: at 80 percent reliability the gain shrinks; at 95 it is identical; at 99 it grows. These are deliberately chosen teaching examples. Which number belongs to your workplace is an open measurement question.

*Compare each row with the human–human baseline; these are gross percentage points. Compare two teams using the same gate rule*

[Worked case](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources  [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-29"></a>

## 29 · What does each field already know?

**Backup** · Audience questions

**English**  
What is the frontier we inherit? Economists studying recommendations ask which information a mediator sees and why people listen. Quantum researchers already showed when distant correlations can improve games or team decisions. Organizational researchers have randomized who works with whom and who may use AI. We borrow those methods and ask one further question. Once the employer pays for the resource and gives both teams the same right to challenge a decision, when would it choose to adopt? Our simulated answers can be tested against real deadlines, costs and errors.

*Use the bibliography and the three notebooks for questions after the talk. What did each field add to the meeting puzzle?*

[Worked case](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources  [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-30"></a>

## 30 · What can I change in each open-source lab?

**Backup** · Audience questions

**English**  
Where can you try it yourself? Start with a payoff table in Nashpy, or give one office more information in Gambit. Open the same decision tree in Game Theory Explorer and change what the second office can see. PennyLane lets you turn a measurement dial. Mesa lets you replace a worker under identical review rules. MuJoCo then moves two simulated robots according to an already recorded decision. Each tool answers a different question about that same decision.

*Open the lab links and ask the audience to predict the result before changing a control. Start the labs at the East and West gates*

[Worked case](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources  [Nashpy, a Python library for two-player games](https://doi.org/10.21105/joss.00904) · [Gambit Project, finite games and PyGambit](https://www.gambit-project.org/) · [Game Theory Explorer browser editor and source](https://github.com/Martin-Antonov/GTE-ng) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668) · [MuJoCo physics engine, open source](https://github.com/google-deepmind/mujoco) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-31"></a>

## 31 · Which game-theoretic solution do we compute?

**Backup** · Audience questions

**English**  
The solution is a team optimum for a common-payoff Bayesian game. Enumerating the 16 classical policies gives the team optimum. Nashpy checks whether unilateral deviations pay. A global optimizer is a Bayesian Nash equilibrium in the feasible strategy space; other equilibria can score less. Perfect Bayesian equilibrium would additionally specify beliefs and sequentially optimal actions. Aumann's correlated equilibrium tests whether each private recommendation is worth following; an entangled correlation alone does not establish that. With identical desk preferences the best score is Pareto efficient for the desks. Applicant fairness is a separate outcome.

*Use the same optimization question for each resource menu. A stable gate choice and the best team plan*

[Team optimum and proofs](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources  [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fudenberg & Tirole (1991), perfect Bayesian equilibrium](https://doi.org/10.1016/0022-0531(91)90155-W) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123)

<a id="slide-32"></a>

## 32 · What does the workload–accuracy frontier show?

**Backup** · Audience questions

**English**  
Read a point on one curve as a promise to the applicant and a demand on the review office. At a fixed fraction reviewed, the higher curve answers more cases correctly. At a 90 percent accuracy target, move horizontally: an ideal ready pair reduces the required referral share by 27.79 percentage points. At full review the two meet. This frontier holds for a type-independent referral lottery. Prices enter net value separately.

*Fix workload to compare vertically, then fix accuracy to compare horizontally. How often can every type of team succeed?*

[Team optimum and proofs](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources  [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<a id="slide-33"></a>

## 33 · Where is the strict quantum advantage region?

**Backup** · Audience questions

**English**  
Each panel holds local pair success fixed. Each curve chooses one expert accuracy. The horizontal axis is the fee for expert review and the vertical axis is the price of one ready pair. Below the relevant curve the pair beats both local classical decisions and expert review. Once the curve levels off, the classical local plan is the strongest competitor. A practical test would measure both accuracy rates, deadline reliability and costs before locating one institution on this diagram.

*Trace the boundary and name the binding alternative. Which coordination resource earns its cost?*

[Team optimum and proofs](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources  [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Three conditional theorems and validation](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/README.md) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057)
