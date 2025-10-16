from event_to_string import event_to_string

class StateMachine:
    def __init__(self, start_state, rules):
        self.cur_state = start_state
        self.rules = rules
        self.cur_state.enter(('START', 0)) # dummy event

    def update(self):
        self.cur_state.do()

    def draw(self):
        self.cur_state.draw()

    def handle_state_event(self, state_event):
        # 상태 다이어그램은 상태 변환 테이블로 만들어서 사용한다
        for checkevent in self.rules[self.cur_state].keys():  #.keys() == space_down
            if checkevent(state_event): # 만약 True라면
                self.next_state = self.rules[self.cur_state][checkevent] # next_state = IDLE
                self.cur_state.exit(state_event) # 현재 상태에서 나갈 때 할 일
                self.next_state.enter(state_event)
                print(f"{self.cur_state.__class__.__name__} ------{event_to_string(state_event)}------> {self.next_state.__class__.__name__}")
                #현재 상태가 어떤 이벤트를 통해 다음 상태로 바뀌는지 출력

                self.cur_state = self.next_state
                return

        #처리되지 않은 이벤트 출력
        print(f'처리되지 않은 이벤트 {event_to_string(state_event)}가 있습니다')


        pass

