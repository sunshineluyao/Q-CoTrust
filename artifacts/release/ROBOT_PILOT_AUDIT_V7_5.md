# Robot pilot audit — V7.5

## Purpose and scope

The pilot is an external-structure check for the paper's mechanism: two agents
must coordinate from private local states before a classical message can arrive.
It is not evidence from a physical robot, robot simulator, QPU, quantum network,
radio, sensor, or human participant.

## Literature anchor

- Game and explicit strategy: Tucker et al., *New Journal of Physics* 26,
  093038 (2024), DOI `10.1088/1367-2630/ad78f8`.
- Broader graph-rendezvous context: Mironowicz, *New Journal of Physics* 25,
  013023 (2023), and Viola & Mironowicz, *Physical Review A* 109, 042201
  (2024).
- Instantiated variant: labelled `K3`; two agents; independent uniform starts
  including the same vertex; one synchronous move; no waiting; no edge meeting;
  check-later scoring; no decision-time communication.

## Independent analytical checks

| Check | Result | Verification |
|---|---:|---|
| Best deterministic no-message policy | `5/9 = 0.555556` | all ordered `2^3 × 2^3` local policy pairs |
| Published ideal Bell strategy | `7/12 = 0.583333` | exact joint probabilities at angles `(0, π/3, 2π/3)` |
| One A-to-B classical bit | `2/3 = 0.666667` | exhaustive deterministic protocol enumeration |
| One bit in each direction | `7/9 = 0.777778` | exhaustive simultaneous-message enumeration |
| Full labelled-location sharing | `1` | constructive common-neighbour control |

For Werner-like scalar visibility, the implemented strategy satisfies
`p_Q(ν) = 1/3 + ν/4`; it exceeds the no-message classical optimum only for
`ν > 8/9`. This is a pre-shared correlation, not a location message or
faster-than-light communication.

## Resource pilot

- 30 deterministic seeds; 20,000 missions per seed and visibility center.
- Visibility centers: `.90, .94, .96, .98, 1.00`.
- Mission value `2`, risk flag `1`, failure multiplier `.70`.
- Existing analytical, pair, and certification charges total `.085`.
- Value-aware break-even realized visibility: `.972`.
- At center `.96`: 2.81% pair use and mean `+0.000190` net utility per mission.
- At center `1.00`: 58.06% pair use and mean `+0.013062` net utility per mission.

Only pair generation, visibility, decay, and inventory are sampled. Rendezvous
success is integrated exactly, so the seed intervals describe the finite stock,
not robot-action Monte Carlo noise.

## Reproducibility gates

- `17/17` unit and deterministic reproduction tests pass.
- `python -m qcotrust.cli verify --root .` passes main and pilot checksums,
  schema, probability bounds, and exact protocol values.
- `fig_robot_rendezvous_pilot_v75.pdf` passes standalone geometric PDF audit.
- The SVG audit requests manual review only for ordinary Matplotlib axis clip
  paths; the rendered PDF and manuscript page were visually inspected.

## Interpretation decision

Supported: the specified no-message game has a small analytical quantum
advantage and a narrow positive simulated resource region. Not supported: a
general robotics advantage, replacement of timely radio, field benefit, or a
case for purchasing quantum hardware.
