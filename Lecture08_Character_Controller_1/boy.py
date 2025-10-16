from pico2d import load_image

from state_machine import StateMachine


class Idle:
    def __init__(self, boy):
        self.boy = boy

    def enter(self):
        pass

    def exit(self):
        pass

    def do(self):
        self.boy.frame = (self.boy.frame + 1) % 8


    def draw(self):
        if self.boy.face_dir == 1:
            self.boy.image.clip_draw(self.boy.frame * 100, 300, 100, 100, self.boy.x, self.boy.y)
        else:
            self.boy.image.clip_draw(self.boy.frame * 100, 200, 100, 100, self.boy.x, self.boy.y)


class Boy:
    def __init__(self):
        self.x, self.y = 400, 90
        self.frame = 0
        self.face_dir = 1
        self.image = load_image('animation_sheet.png')
        self.IDLE = Idle(self) # IDLE 상태 생성
        self.state_machine = StateMachine(self.IDLE) # 상태 머신 생성에서 중요한건 시작 상태

    def update(self):
        self.state_machine.update()

    def draw(self):
        self.state_machine.draw()



'''
우클릭 + refactor하면 좋은점 
- 메인에서 자동으로 import해줌
- 종속성 있는 파일 자동으로 찾아서 import해줌
'''