class StateMachine:
    def __init__(self, START_STATE):
        self.current_state = START_STATE
        self.current_state.enter()
        pass

    def update(self):
        self.current_state.do()
        pass

    def draw(self):
        self.current_state.draw()
        pass


