# Nine-minute speaker notes

[Open the slides](Q-CoTrust-Interdisciplinary.pdf) · [Decision timeline](README.md#decision) · [Comparison tables](Q-CoTrust-Comparison-Tables.pdf)

## 01 · Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

**0:00 - 0:14**  *Introduce a human decision under a deadline.*

Two robots need to meet. Their location updates will arrive too late. As their supervisor, would you pay for a shared pair of entangled qubits?

## 02 · Where would you wait for someone in New York?

**0:14 - 0:38**  *Read the two diagonal cells.*

Start with two people in New York. Would you wait by the clock or at the gate? Look at the diagonal. If we meet, we both win. Either meeting place is a Nash equilibrium. Schelling asked what makes us choose the same one. A conspicuous clock can become a focal point.

## 03 · What did four Nobel laureates teach us about coordination?

**0:38 - 1:05**  *Follow the four pictures from left to right.*

Nash explains why neither person wants to move alone. Schelling explains why the clock stands out. Harsanyi lets each person act on private information. Aumann asks when each would follow a mediator’s advice. Now let a human choose the plan and two AI agents act on what each can see.

## 04 · What if the robots must move before an update arrives?

**1:05 - 1:30**  *Point to room 1 twice, then trace both paths.*

Each robot must change rooms once. A sees room one in both pictures. If B starts in two, they must meet in three. If B starts in three, they need two. When an update is late or costly, can entanglement improve coordination enough to pay for itself?

## 05 · Where can robots starting in rooms 1 and 2 meet?

**1:30 - 1:56**  *Read the winning cell and one missed handoff.*

This is a published rendezvous game from Tucker and colleagues. Think of one trip to a handoff. Only the final room counts. Read the bottom right cell. Both arrive in three, so both earn one. If they swap rooms they each earn zero. The team has one shared objective, a successful handoff.

## 06 · How does a distributed human–AI system work?

**1:56 - 2:21**  *Name the decision maker at each step.*

What makes this a distributed human–AI system? People set goals and decide who can request help. At two sites, controllers assign work using local evidence and past performance. An audit comes later. What the team learns can improve the next assignment, but arrives too late to change this one.

## 07 · How does Mesa test a pair of local rules?

**2:21 - 2:45**  *Read the Mesa output row by row.*

In Mesa we give each robot a simple policy. Always take the lower-numbered exit. From one, go to two. From two or three, go to one. Green cells mark meetings. There are five. Each robot has eight possible rules, so we can actually test all sixty-four combinations.

## 08 · How does a qubit become a decision?

**2:45 - 3:06**  *Compare the two green arrows.*

A qubit gives one bit when measured. Each sphere shows a possible state. At the north pole we always read zero. At the equator either bit is equally likely. The squared amplitudes give these probabilities. Can two such readings help us meet?

## 09 · How does PennyLane turn a room into a move?

**3:06 - 3:30**  *Follow the PennyLane circuit.*

We now use PennyLane to simulate two qubits. The first gate creates equal possibilities. The second entangles them into a Bell pair. Each robot picks a measurement angle using its own room number. A zero sends it to the lower-numbered exit. A one sends it to the higher one.

## 10 · Which quantum outcomes bring both robots to room 3?

**3:30 - 3:54**  *Separate agreeing from meeting.*

Back in rooms one and two, the angles differ by sixty degrees. PennyLane gives us these four probabilities. The readings match three quarters of the time. But two zeros make the robots swap rooms. Only two ones send both to room three. That happens three eighths of the time.

## 11 · How do two humanoid robots complete the handoff?

**3:54 - 4:14**  *Watch the two humanoids walk toward room 3.*

Here is that successful branch. PennyLane gives the probabilities. Mesa turns both readings into destinations. MuJoCo replays the humanoids walking to room three. We chose this branch to show the motion. To estimate success we count every branch.

## 12 · How does a role-separated benchmark isolate each effect?

**4:14 - 4:41**  *Point to A, I and T in Figure 2.*

A role is a job the system does. The policy chooses measurement angles. Infrastructure supplies usable pairs. Trust control decides whether to proceed, fall back or request review. Our role-separated benchmark switches each job on or off. We score eight combinations on identical tasks and compare teams with equal access to review.

## 13 · When should the team use its available pair?

**4:41 - 5:22**  *Trace the timeline, then compare the two branches.*

Follow one eligible case. A sets the measurement rule. I supplies a pair. T checks its quality and compares three choices. Local action earns about one point. The pair earns 1.345 after its price. A 96 percent accurate expert earns 1.336 after a half-point fee. Use the pair. Cut only the review fee to 0.30 and review wins. We pay only for the chosen route. The common loss cancels when comparing scores.

## 14 · Three thresholds for one synthetic task

**5:22 - 5:52**  *Read one conditional comparison at a time.*

Here is the paper's separate office example. Change just one input at a time. The pair price must stay below about 0.064. Review must cost more than about 0.491. Expert accuracy on reviewed cases must be below about 96.21 percent. These are three ways of expressing the same comparison. The open circles mark ties.

## 15 · What does each field tell us about the same meeting?

**5:52 - 6:16**  *Read down the four disciplines, then across the results.*

Economics sets the best local score, five meetings in nine. Mesa checks the rules. PennyLane gives the odds, and MuJoCo shows one outcome. An ideal pair wins all three same-room starts and three eighths of the other six. That gives one extra meeting per thirty-six attempts.

## 16 · How much is one extra meeting worth?

**6:16 - 6:37**  *Compare gross improvement and fees.*

In this simulation, changing a miss into a meeting is worth 4.1 points. Divide by thirty-six. That gives about 0.114 points per attempt. Computation, the pair and quality checks cost 0.085 together. The margin is just under 0.029.

## 17 · When does the supervisor switch back to the local plan?

**6:37 - 7:00**  *Distinguish the two cutoffs.*

Visibility measures how much of the ideal correlation survives. A pair improves success above roughly eighty-nine percent visibility. Covering the fees takes more than ninety-seven percent. So a supervisor offered a ninety-six percent pair should decline it, even though it improves the chance of meeting.

## 18 · The full system led in 9 of 90 settings

**7:00 - 7:26**  *Read green, purple and pale cells.*

We simulated work authorization, payment claims and public response. Across ninety settings, the full system led in nine, all at the lowest two pair prices. The classical system led in twenty-four. Fifty-seven were inconclusive. An ideal team can always decline the pair. A trained team may overpay.

## 19 · Does the gain survive equal review rights?

**7:26 - 7:47**  *Compare baselines.*

Against a simpler team, the full system gained 0.076 points. Adding review and fallback controls alone gained about as much. Give both teams those controls and the interval crosses zero. In this setting we cannot establish a quantum gain.

## 20 · Better pairs saw more use, with little change in value

**7:47 - 8:07**  *Read the middle and right panels together.*

At low quality, the team never used a pair and still beat the simpler team. At high quality, it used pairs in nearly a quarter of cases. The gain barely changed. Usage alone tells us little about value.

## 21 · Where does Q-CoTrust add to the literature?

**8:07 - 8:24**  *Connect theory with the experiments.*

Brunner and Linden linked quantum correlations to games of private information. We add prices, scarce supply and expert review. Theory identifies when a pair could pay off. Simulations test whether trained teams realize that gain.

## 22 · Where do people and AI already share decisions?

**8:24 - 8:43**  *Connect the three industry workflows.*

Warehouses coordinate cart handoffs. Payment systems send flagged orders to people. Mars rovers navigate between updates from Earth. Each has a shared goal and local decisions. Each needs its own evidence before adopting quantum resources.

## 23 · What is responsible quantum adoption?

**8:43 - 9:00**  *Return to the clock and the decision to pay.*

Back at the clock, success meant meeting. Responsible quantum adoption means buying a pair only when it beats the best available plan after costs, with the same oversight. Otherwise, keep the fallback. Thank you.
