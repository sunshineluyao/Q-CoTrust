# Quantum 101 · What can two qubits do for a team?

[Reading path](../../README.md#route) · [2 · Research questions](../../README.md#questions) · [Next → 3 · Application scenarios](../../README.md#scenarios)

**Quantum information asks which joint actions the same separated desks can physically produce.** Prepare one Bell pair in PennyLane, let each flag select a local axis, and measure. Compare the joint distribution with the classical game tree and the independent toqito XOR-game optimum. The payoffs, objective and reviewer remain the same.  [Worked circuit and bounds](one-claim.md) · [2022 Nobel Prize in Physics](https://www.nobelprize.org/prizes/physics/2022/press-release/) · [Brunner & Linden, *Nature Communications*](https://doi.org/10.1038/ncomms3057) · [Deshpande & Kulkarni, *IEEE TCNS*, 2026](https://doi.org/10.1109/TCNS.2026.3682171)

[Course map](README.md) · [Econ 101](econ-101.md) · [AI 101](ai-101.md)

[Follow one claim through three game trees](one-claim.md) · [Matched staffing experiment](notebooks/ai-101.ipynb)

[Open the PennyLane Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Notebook](notebooks/quantum-101.ipynb)

[Earlier talk and speaker notes · slides 9–12, 27](../talks/satquml/README.md) · [Watch the lesson film](../../media/tutorials/Quantum-101.mp4)

Before either desk sees its private flag, give each desk one half of a specially prepared pair. When the flags arrive, each desk chooses a local measurement and records one bit. Each person’s list of bits looks like fair coin tosses. Lay the two lists side by side afterward and the chance that the bits match depends on both measurement settings. The claim-verification game rewards precisely a relation between bits. How large an effect can that have?

| Questions | What you will work out |
| --- | --- |
| [1 · What is a qubit?](#qubit) | Read a state and a Bloch sphere. |
| [2 · How can a pair be entangled?](#pair) | Prepare a Bell pair and derive all four joint probabilities. |
| [3 · Which probabilities earn a payoff?](#games) | Distinguish 3/4, 3/8 and 7/12, and solve the two-desk case. |

<a id="hundred"></a>

### Read two digits, then count a hundred trials

The first digit is the left desk’s reading, the second is the right desk’s reading. On slide 3, 01 would mean East then West. For the Bell pair, 01 means left reads 0 and right reads 1. With the same standard setting, only 00 and 11 occur, each with probability one half. A shared coin can reproduce these two outcomes at one setting.

On slide 11 keep the receipt warning and the ledger free of a warning. A correct XOR answer now requires different readings. For the prepared Bell state and the local settings used for this case, 01 and 10 together account for about **85 of every 100** in expectation. Matching readings miss the warning about **15 times**. Counts in a sampled batch vary. The benchmark’s best classical **75%** uses all four equally likely record types; always pressing different buttons would solve this one known type.

[Run the expected-versus-sampled comparison](notebooks/quantum-101.ipynb) · [Bell game, IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game)

<a id="qubit"></a>

## 1 · What does one measurement of one qubit tell us?

A classical **bit** is a written 0 or 1. A **qubit** is a quantum system with two basis states, for example two energy levels of an atom. A **basis** is a pair of distinguishable reference states for a measurement. We name the standard pair $|0\rangle$ and $|1\rangle$. The bracket $|\ \rangle$, pronounced “ket,” labels a state. The Greek letter $\psi$ (“psi”) names the state under discussion. For a **pure state**, the most specific quantum preparation, write

$$
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\qquad
|\alpha|^2+|\beta|^2=1.
$$

Here $\alpha$ (“alpha”) and $\beta$ (“beta”) are **amplitudes**, numbers that may have a phase. For a complex number $z$, $|z|$ is its magnitude. The **Born rule** says that measuring in this basis yields 0 with probability $|\alpha|^2$ and 1 with probability $|\beta|^2$. For $\alpha=\beta=1/\sqrt{2}$, both probabilities equal $1/2$. The positive square root $\sqrt{2}$ is the number whose square is 2. A single measurement gives one ordinary bit. Repeat the same preparation many times to estimate its probabilities. [Watrous, *Single systems*](#references)

$\alpha,\beta$

![Bloch sphere with the Z axis vertical, X right, Y shown in projection, and a 60-degree measurement axis. A separate panel shows that either half of a Bell pair has a zero local Bloch vector.](figures/bloch-and-pair.svg)

*Reading the drawing* A Bloch sphere is a map for **one** qubit. The north and south poles label $|0\rangle$ and $|1\rangle$. A point on the surface labels a pure state. The centre represents a maximally mixed qubit, equally likely to give either outcome on any axis. In the example we turn an axis from north toward $+X$ through $60^\circ$ in the $X$–$Z$ plane. The angle describes which test the device performs.

<details>
<summary>Why a half-angle appears

Call the measurement-axis angle $\theta$ (“theta”). The state that would certainly give result 0 on that axis has standard-basis coordinates $|0_\theta\rangle=\cos(\theta/2)|0\rangle+\sin(\theta/2)|1\rangle$. The orthogonal companion giving result 1 is $|1_\theta\rangle=-\sin(\theta/2)|0\rangle+\cos(\theta/2)|1\rangle$. Orthogonal means perfectly distinguishable by this measurement. Sine and cosine give the two coordinates of a unit circle. The half-angle makes a full pole-to-pole turn of $180^\circ$ map $|0\rangle$ to $|1\rangle$. At $60^\circ$, squaring the two coordinates gives $3/4$ and $1/4$. The formulas use Bloch-axis angles. In Python the angle unit is radians, with $\pi$ radians equal to $180^\circ$.

$\theta$（theta）

</details>

<a id="pair"></a>

## 2 · What is entangled, and how do we calculate an outcome?

**Build the pair.** $|00\rangle$ means A’s qubit is in $|0\rangle$ and B’s is in $|0\rangle$. The first digit always belongs to A. The four basis labels are 00, 01, 10, 11. Start with $|00\rangle$. Apply a **Hadamard gate** to A, which in this input changes $|0\rangle$ to $(|0\rangle+|1\rangle)/\sqrt2$. Then apply a **controlled-NOT gate** to the two qubits while they can interact. It flips B’s basis bit on the part with A equal to 1. The steps are

$$
|00\rangle\ \longrightarrow\ (|00\rangle+|10\rangle)/\sqrt2\
\longrightarrow\ |\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2 .
$$

$\Phi^+$ (“Phi plus”) names this **Bell state**. A **product state** would allow a separate pure-state description for each qubit. To see why this pure pair cannot be split that way, suppose it had factors $(u|0\rangle+v|1\rangle)$ at A and $(s|0\rangle+t|1\rangle)$ at B. Their four joint amplitudes would be $us,ut,vs,vt$. Getting both $us$ and $vt$ nonzero requires all four factors to be nonzero. Then the unwanted $ut$ and $vs$ cannot vanish. This failure to factor is **entanglement** for a pure state. At either desk alone the state is maximally mixed, shown at the centre of its own Bloch ball. The full pair requires a joint state. [Watrous, *Multiple systems*](#references)

$\Phi^+$

**What changes upon measurement?** Measuring A in the standard basis returns 0 or 1 with probability $1/2$. Conditioned on A obtaining 0, the pair after this ideal measurement is $|00\rangle$; conditioned on 1, it is $|11\rangle$. A person at B who has not received A’s result still predicts a fair bit. A classical device that hands out two copies of a coin toss also matches perfectly in the standard basis. A diagnostic is to measure both along $X$ instead. For $\Phi^+$ the results still always match. For a classical 50–50 mixture of $|00\rangle$ and $|11\rangle$, measuring both along $X$ gives independent fair bits and matches half the time. This comparison distinguishes those two preparations. Establishing a bound on **every** classical advance strategy requires several choices of local setting, as in the games below. [Bell, 1964; Watrous](#references)

**Derive the two-bit probability.** Give A’s axis the angle $s$ and B’s the angle $t$ in the real $X$–$Z$ plane. In this calculation $s,t$ are angles. Put $\delta=s-t$ for their signed difference. A **projection** takes the overlap of the prepared state with the state corresponding to a particular readout. Write $\langle 0_s0_t|\Phi^+\rangle$ for the amplitude of reading 00. The two components of the Bell pair contribute before squaring. Using the basis in Question 1 gives

$$
\langle 0_s0_t|\Phi^+\rangle=
\frac{\cos(s/2)\cos(t/2)+\sin(s/2)\sin(t/2)}{\sqrt2}
=\frac{\cos(\delta/2)}{\sqrt2}.
$$

The last step uses the cosine-of-a-difference identity. Squaring gives $P(00)=\tfrac12\cos^2(\delta/2)$. The same projection for 11 gives the same probability. For 01 or 10, the sine of the half-difference replaces the cosine, up to a sign that disappears when squared. The notation $P(ab\mid s,t)$ means “probability of A reading $a$ and B reading $b$, given these settings.” $\cos^2 z$ means $(\cos z)^2$.

| Outcomes | Probability **of each listed pair** | At $\delta=60^\circ$ |
| --- | --- | ---: |
| 00, 11 | $(1+\cos\delta)/4$ | 3/8 each |
| 01, 10 | $(1-\cos\delta)/4$ | 1/8 each |

Adding 00 and 11 gives $P(a=b\mid s,t)=\cos^2(\delta/2)$. Adding 01 and 11 gives $P(b=1\mid s,t)=(1-\cos\delta)/4+(1+\cos\delta)/4=1/2$ for **every** $s,t$. A cannot choose a local result to encode its flag. This is **no-signalling**. Changing the angle changes the joint score while leaving B’s local odds fixed. [Brunner & Linden, 2013](#references)

<details>
<summary>Can this serve as Aumann’s advice device?

It can supply correlated recommendations. With one fixed basis both desks can get the same fair bit, as with a public coin. With several private inputs, the comparison concerns the **whole family** of joint distributions over the possible input pairs. An advance classical lottery independent of the clues has the form

$$
p_C(a,b\mid x,y)=\sum_{\lambda}\mu(\lambda)\,p_A(a\mid x,\lambda)\,p_B(b\mid y,\lambda).
$$

$p_C$ is the classical joint probability. The Greek letter $\lambda$ (“lambda”) denotes one draw specifying the local instructions, which may have private components. $\mu(\lambda)$ is its probability. $p_A,p_B$ are the local output probabilities given each clue and the relevant instructions. Multiplying combines the two local choices once the draw is fixed. The sum averages over draws.

The quantum rule can be written $p_Q(a,b\mid x,y)=\mathrm{Tr}[\rho(M_{a\mid x}\otimes N_{b\mid y})]$. Here $\rho$ is the **density matrix**, a table representing the joint quantum state. $M_{a\mid x}$ and $N_{b\mid y}$ are the local measurement operators for those outcomes and settings. The tensor product $\otimes$ combines the two local tests. The trace $\mathrm{Tr}$ adds the diagonal entries of the resulting matrix and gives a probability. The explicit projection above performs this calculation for our pure Bell pair.

An input-aware mediator who receives both clues and can reply before the deadline can sample the desired distribution directly. Equilibrium remains a separate question about incentives to follow each recommendation given one’s own clue. With conflicting payoffs or a different menu of deviations, check those incentives again. [Obedience inequality](econ-101.md#advice) · [Brunner & Linden, 2013](#references)

</details>

<a id="games"></a>

## 3 · Why does a changed probability help coordination?

### Return to the same claim

The clues select the angles. For the equally likely binary flags and perfect execution in Econ 101, set A’s axes for flags 0,1 to $0^\circ,90^\circ$ and B’s to $-45^\circ,-135^\circ$. Call the axes selected by $x,y$ respectively $s_x,t_y$. For **match** payoffs use $(1+\cos(s_x-t_y))/2$. For **differ** payoffs use $(1-\cos(s_x-t_y))/2$. [Brunner & Linden, 2013; Watrous, *CHSH game*](#references)

| Flags | Axis difference $s_x-t_y$ | To win | Chance |
| --- | ---: | --- | --- |
| 00 | 45° | Match | $(1+1/\sqrt2)/2$ |
| 01 | 135° | Differ | $(1+1/\sqrt2)/2$ |
| 10 | 135° | Differ | $(1+1/\sqrt2)/2$ |
| 11 | 225° | Differ | $(1+1/\sqrt2)/2$ |

All four cases win with probability about **85.36%**. The best classical advance device wins **75%**. This OR-parity game is the CHSH game (named for Clauser, Horne, Shimony and Holt) after local bit relabelling. With a success worth $D$ more than a failure, the extra gross value here is $D[(1+1/\sqrt2)/2-3/4]\approx0.1036D$. The payoff entries and clue frequencies stayed fixed. What changed was how often the team reached a winning cell. The benchmark’s measured net values include different clue frequencies, execution errors and costs. [Study-specific weighted bounds](../../results/camera_ready_sensitivity/weighted_game_bounds.csv)

### Why do the slides say 3/8 for two different rooms?

Try the same claim with a human analyst at A and an AI service at B. Compare a queued handoff with a fast interface, and rerun either timing with two human workers. [Worked human–AI comparison](ai-101.md#when-quantum-helps)

<a id="triangle-rooms"></a>

Keep the same Bell preparation. Now the [triangle scoring rule](econ-101.md#private-clues) rewards meeting after one move. Room 1 selects $0^\circ$, room 2 selects $60^\circ$, room 3 selects $120^\circ$ at either site. The bit 0 means “take the lower exit” and 1 means “take the higher exit.” Imagine A starts in 1, B in 2. Their only common destination is room 3. **Both need the higher exit**, so only readout **11** wins.

- $P(\text{same bits})=(1+\cos60^\circ)/2=(1+1/2)/2=3/4$. This counts **00 and 11**.
- $P(\text{meet}\mid 1,2)=P(11)=(1+\cos60^\circ)/4=3/8$. The other matching readout, 00, sends A to 2 and B to 1.

| A,B starts | Winning readout(s) | Probability of meeting |
| --- | --- | ---: |
| Same start | 00 or 11, identical axes | 1 |
| 1,2 or 2,1 | 11 | 3/8 |
| 2,3 or 3,2 | 00 | 3/8 |
| 1,3 or 3,1 | 01 or 10 respectively | $(1-\cos120^\circ)/4=3/8$ |

There are nine equally likely ordered starts. Three are on the diagonal, six off it. So $P(\text{meet})=(3/9)\times1+(6/9)\times(3/8)=7/12$. The best classical no-message plan achieves $5/9$. The gain is **$1/36$**, or about 2.78 percentage points. At equal starts both strategies above always meet. A fixed classical plan may beat the pair on a particular off-diagonal start and lose on others. The comparison averages over all starts under the same information restrictions. [Tucker et al., 2024, §3.1](#references)

| Expected wins per 36 rounds | Same starts | Different starts | Total |
| --- | ---: | ---: | ---: |
| Both take the lower exit | 12 | 8 | **20** |
| Ready ideal Bell pair | 12 | 9 | **21** |
| A reports its intended destination on time | 12 | 12 | **24** |

Across 36 rounds, expect 12 same-start rounds and 24 different-start rounds. Among different starts the lower-exit plan wins only for (2,3) and (3,2), two of six equally likely ordered pairs, giving $24\times2/6=8$. The pair wins $24\times3/8=9$ in expectation.

### Where do the Nobel laureates in physics enter?

John Bell (1964) derived a constraint on correlations obtainable from a local hidden-variable model. Here “local” means that a station can use its own setting and shared past information. Alain Aspect, John F. Clauser and Anton Zeilinger shared the **2022 Nobel Prize in Physics** for experiments with entangled photons, Bell-inequality violations and work establishing quantum information science. Their experiments explain why a pair can be a physical resource for correlations; the three-room task is a later protocol studied by Tucker and colleagues. [Bell, 1964; Royal Swedish Academy, 2022; Tucker et al., 2024](#references)

### Which Python simulator?

For these two ideal qubits, start with **PennyLane**. Its Python circuit expresses the preparation, local axis rotations and ordered probabilities directly. Select **Qiskit Aer** when the research question shifts to hardware-specific gate errors or noisy circuit execution. The class notebook plots PennyLane outputs as you change the angles. The separate HTML animation evaluates the same closed-form law without installation.

[Open PennyLane Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Offline interactive animation: download and open in a browser](bell-lab.html) · [Python circuit](../../scripts/bell_pennylane.py) · [PennyLane documentation](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Qiskit Aer](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html)

### Try it

```text
prepare Phi-plus, then distribute one qubit to each desk
at A: choose an axis from A’s clue, measure, return one bit
at B: choose an axis from B’s clue, measure, return one bit
after both decisions: combine the two bits to score this case
```

The Python lab calculates probabilities with NumPy state vectors and draws simulated rounds from the repository’s joint distribution on one CPU. A physical implementation would distribute entanglement in advance. [Install](README.md#lab) · [Runnable lab](../../scripts/coordination_101.py)

```bash
python scripts/coordination_101.py quantum --visibility 1 --trials 3600 --seed 17
python scripts/coordination_101.py quantum --visibility 0 --trials 3600 --seed 17
```

**Check yourself** What would B see if A switched rooms? What happens when pair visibility is zero?

<details><summary>Answers

B still sees a fair bit on every setting. **Visibility** $v$ is a noise parameter between 0 and 1 in the triangle model. It multiplies the ideal correlation by $v$. At $v=0$ the two output bits are independent and fair, giving overall meeting probability $1/3$. At $v=1$ it is $7/12$. Linear mixing gives $P(\text{meet})=1/3+v/4$ and the raw success rate exceeds $5/9$ only for $v>8/9$. The exact line and a finite random sample are printed separately. [Repository probability rule](../../src/qcotrust/rendezvous.py)

</details>

**Takeaway** The state fixes the probabilities of outcomes for each pair of settings. Private clues choose the settings. A joint scoring rule can reward the resulting correlation while every local bit stays fair. [Next: Does that gain survive worker errors, review and prices?](ai-101.md)

<a id="references"></a>

## References

- Watrous, J. *Basics of Quantum Information*. IBM Quantum Learning. [Single systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information) · [Multiple systems and partial measurement](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/quantum-information) · [CHSH game](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game)
- Bell, J. S. (1964). On the Einstein Podolsky Rosen paradox. *Physics Physique Fizika*, 1, 195–200. [DOI](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195)
- Royal Swedish Academy of Sciences (2022). *The Nobel Prize in Physics 2022*. [Official announcement](https://www.nobelprize.org/uploads/2022/10/press-physicsprize2022.pdf)
- Brunner, N., & Linden, N. (2013). Connection between Bell nonlocality and Bayesian game theory. *Nature Communications*, 4, 2057. [Publisher](https://www.nature.com/articles/ncomms3057)
- Tucker, J., Strange, P., Mironowicz, P., & Quintanilla, J. (2024). Quantum-assisted rendezvous on graphs: Explicit algorithms and quantum computer simulations. *New Journal of Physics*, 26, 093038. [Full text and equations](https://arxiv.org/html/2405.14951v3) · [DOI](https://doi.org/10.1088/1367-2630/ad78f8)
- Zhang, L. (2026). *Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark*. NeurIPS SaTQuML workshop. [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Pilot inputs](../../configs/robot_pilot_v1.json)

The circuit gives a local joint success probability. Hold that probability fixed and test how economic adoption changes with either price or expert success. [Three conditional regions](adoption-theory.md#slices)

[Reading path](../../README.md#route) · [2 · Research questions](../../README.md#questions) · [Next → 3 · Application scenarios](../../README.md#scenarios)
