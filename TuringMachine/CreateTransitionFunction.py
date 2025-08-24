class CreateTransitionFunction:
    def __init__(self, path):
        self.path = path
        self.transitionFunction = dict()
        self.final_state = list()

        with open(self.path, 'r') as file:
            self.parsing(file)


    def parsing(self, file):
        lines = file.readlines()
        for line in lines[:-1]:
            string = line.split('->')
            cur_state = string[0][2:-3]
            next_state = string[1][3:-3]
            key = tuple(cur_state.split(', '))
            value = tuple(next_state.split(', '))
            self.transitionFunction[key] =value

        self.final_state = lines[-1].split(', ')