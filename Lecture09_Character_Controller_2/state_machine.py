from event_to_string import event_to_string

class StateMachine:
    def __init__(self, start_state):
        self.cur_state = start_state

    def update(self):
        self.cur_state.do()

    def draw(self):
        self.cur_state.draw()

    def handle_state_event(self, state_event):
        # 상태 다이어그램은 상태 변환 테이블로 만들어서 사용한다
        

        pass

