from CreateTransitionFunction import CreateTransitionFunction

class TuringMachine:
    def __init__(self, path):
        self.cur_state = 'q0'
        self.head = 0
        self.Transitions = CreateTransitionFunction(path)
        self.transitionFunction = self.Transitions.transitionFunction
        self.final_state = self.Transitions.final_state

    def create_out_put(self, string: str):
        state = self.cur_state
        head = self.head
        lst = list(string)

        while True:
            if (state, lst[head]) in self.transitionFunction:
                nxt = self.transitionFunction[(state, lst[head])]
                state = nxt[0]
                lst[head] = nxt[1]
                head = head + 1 if nxt[2] == 'R' else head - 1
                if head >= len(lst): lst.append('#')
                elif head < 0:
                    head += 1
                    lst.insert(0, '#')

            elif state in self.final_state:
                lst = [x for x in lst if x != '#']
                return ''.join(lst)

            else:
                return False