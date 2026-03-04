from search import Problem


class Hanoi(Problem):
    def __init__(self):
        # s0 = ({1, 2, 3}, ∅, ∅)
        # G = (∅, ∅, {1, 2, 3})
        # We use frozenset because states must be hashable (immutable)
        initial_state = (frozenset({1, 2, 3}), frozenset(), frozenset())
        goal_states = [(frozenset(), frozenset(), frozenset({1, 2, 3}))]
        super().__init__(initial_state, goal_states)

    def actions(self, state):
        """
        An action 'o i j k' is valid if:
        k is the minimum of peg i, and k is smaller than the minimum of peg j.
        """
        acts = []
        # i = source peg, j = destination peg (1-indexed to match action)
        for i in range(1, 4):
            for j in range(1, 4):
                if i != j:
                    peg_i = state[i - 1]
                    peg_j = state[j - 1]

                    if peg_i:  # i is not empty
                        k = min(peg_i)  # k = min(ai)
                        # k < min(aj U {inf})
                        if not peg_j or k < min(peg_j):
                            acts.append(f"o {i} {j} {k}")
        return acts

    def result(self, state, action):
        """
        Moves disk k from peg i to peg j.
        action format: "o i j k"
        """
        # split(' ') gives ['', 'i', 'j', 'k'], so we slice from index 1
        parts = action.split(' ')
        i, j, k = int(parts[1]), int(parts[2]), int(parts[3])

        new_state = list(state)
        # b_j = a_j U {k}
        new_state[j - 1] = state[j - 1] | {k}
        # b_i = a_i \ {k}
        new_state[i - 1] = state[i - 1] - {k}

        return tuple(new_state)


def main():
    h = Hanoi()

    # Test if actions works correctly
    print(h.actions([{1, 2, 3}, set(), set()]))
    print(h.actions([{1}, {2, 3}, set()]))

    # Test if result works correctly
    print(h.result(
        state=[{1}, {2, 3}, set()],
        action="o 2 3 2"
    ))


main()
