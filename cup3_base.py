from search import Problem, Trial_Error


class Cup3(Problem):
    def __init__(self):
        """The constructor specifies the initial state, and possibly a goal
        state, if there is a unique goal. Your subclass's constructor can add
        other arguments."""

        super().__init__((5, 0, 0), [(4, 1, 0), (4, 0, 1)])

        self.H = [
            set(range(0, 6)),
            set(range(0, 4)),
            set(range(0, 3)),
        ]

    def actions(self, state):
        """Return all the actions that can be executed in the given
        state"""
        acts = []

        for i in range(1, 4):
            for j in range(1, 4):
                if i != j:
                    if state[i-1] != 0 and state[j-1] < max(self.H[j-1]):
                        acts.append(f'o, {i} {j}')

        return acts

    def result(self, state, action):
        """Return the state that results from executing the given
        action in the given state. Assume that the action is one of
        self.actions(state)."""

        i, j = action.split(' ')[1:]
        i, j = int(i), int(j)

        new_state = list(state)
        v = min(state[i-1], max(self.H[j-1]) - state[j-1])

        for k in range(1, 4):
            # new_state[k-1]+=v
            if k == j:
                new_state[k-1] = state[k-1] + v
            #new_state[k-1]-=v
            elif k == i:
                new_state[k-1] = state[k-1] - v

        return tuple(new_state)

def main():
    c = Cup3()
    print(c.result((5, 0, 0), 'o 1 2'))
    # print(Trial_Error(c))


main()
