"""PettingZoo ParallelEnv for the one-move K3 pilot. No training or hidden channel."""
from pathlib import Path
import sys
from itertools import product

from gymnasium import spaces
from gymnasium.utils import seeding
from pettingzoo import ParallelEnv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcotrust.rendezvous import rendezvous_win


class Rendezvous(ParallelEnv):
    """One private start per site. Both select the low (0) or high (1) exit."""
    metadata = {"name": "qcotrust_rendezvous_v0", "render_modes": []}
    possible_agents = ["site_0", "site_1"]
    render_mode = None

    def __init__(self):
        self.agents = []
        self._obs = {a: spaces.Discrete(3) for a in self.possible_agents}
        self._act = {a: spaces.Discrete(2) for a in self.possible_agents}
        self._rng, _ = seeding.np_random(None)

    def observation_space(self, agent):
        return self._obs[agent]

    def action_space(self, agent):
        return self._act[agent]

    def reset(self, seed=None, options=None):
        if seed is not None:
            self._rng, _ = seeding.np_random(seed)
        self.agents = self.possible_agents.copy()
        start = (options or {}).get("starts")
        if start is None:
            start = self._rng.integers(0, 3, size=2)
        if len(start) != 2 or not all(self._obs[a].contains(x)
                                      for a, x in zip(self.agents, start)):
            raise ValueError("Supply two rooms labelled 0, 1 or 2.")
        self._start = dict(zip(self.agents, map(int, start)))
        return self._start.copy(), {a: {} for a in self.agents}

    def step(self, actions):
        if not self.agents:
            raise RuntimeError("Call reset before another joint move.")
        if set(actions) != set(self.agents) or not all(
                self._act[a].contains(actions[a]) for a in self.agents):
            raise ValueError("One binary action per live site is required.")
        a, b = self.agents
        win = rendezvous_win(self._start[a], self._start[b], actions[a], actions[b])
        agents, self.agents = self.agents, []
        return (self._start.copy(), dict.fromkeys(agents, int(win)),
                dict.fromkeys(agents, True), dict.fromkeys(agents, False),
                {a: {} for a in agents})


def check():
    from pettingzoo.test import parallel_api_test, parallel_seed_test
    import numpy as np
    parallel_api_test(Rendezvous(), num_cycles=20)
    parallel_seed_test(Rendezvous, num_cycles=20)
    env = Rendezvous()
    rules = list(product((0, 1), repeat=3))
    archived = np.loadtxt(ROOT / "docs/tutorials/robot-101/all-64-plans.csv",
                          delimiter=",", dtype=int, skiprows=1)
    scores = np.zeros((8, 8), dtype=int)
    for i, j, x, y in product(range(8), range(8), range(3), range(3)):
        obs, info = env.reset(options={"starts": (x, y)})
        assert obs == {"site_0": x, "site_1": y} and not any(info.values())
        # Each decision is a function of that site's observation only.
        actions = {a: rule[obs[a]] for a, rule in zip(env.agents, (rules[i], rules[j]))}
        _, reward, done, truncated, _ = env.step(actions)
        assert all(done.values()) and not any(truncated.values()) and not env.agents
        assert reward["site_0"] == reward["site_1"]
        scores[i, j] += reward["site_0"]
    np.testing.assert_array_equal(scores, archived)
    assert scores.max() == 5
    print("576 episodes, all 64 plan totals match Mesa. Best plan wins 5 of 9 starts.")


if __name__ == "__main__":
    check()
