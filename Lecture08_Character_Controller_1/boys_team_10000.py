from pico2d import *
import random
'''
헤더를 include하는건 정의만 가져오는 것
python은 import하는게 정의도 가져오고 구현도 가져온다
'''

'''
import 모듈 찾는법
일단 현재 디렉토리에서 찾고
없으면 파이썬 라이브러리 디렉토리에서 찾고
'''
'''
게임 만들때는 하나의 소스코드에서 진행하는것은 비효율적
'''
# Game object class here
'''
로딩은 상용 게임에서 최소한으로 해야하는 문제다
우리가 만든 게임은 캐릭터가 많아도 10개여서 로딩이 안걸렸는데
10000개는 좀 빡세다

'''
class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400, 30)

    def update(self):
        pass


class Boy:
    image = None

    def __init__(self):
        self.x, self.y = random.randint(0, 800), 90
        self.frame = random.randint(0, 7)
        if Boy.image is None:
            Boy.image = load_image('run_animation.png')

    '''
    10000개의 boy는 좌표나 프레임은 다르지만 이미지는 동일하다
    게다가 10000개의 이미지를 로딩하는건 메모리 낭비다


    클래스 안에서 그냥 변수명만 쓰는걸 클래스 변수라고 한다
    클래스 변수는 객체마다 따로따로 존재하는게 아니라
    클래스마다 하나만 만들어지고 모든 객체가 공유한다
    
    첫번째에는 image가 None이니까 로딩을 하고
    두번째부터는 로딩을 안한다
    '''

    def update(self):
        self.frame = (self.frame + 1) % 8
        self.x += 5

    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, self.y)
    '''
    self.image는 Boy.image로 간주된다
    self.image 있어도 Boy.image를 사용한다
    
    c++은 어덯게 해야할까?
    전역변수로 하던가 static 변수로 정의한다
    
    게임 만들때는 에셋 로드하는 시간 많이써먹으므로 동일한 에셋을 여러번 로딩하지 않도록 주의
    '''

def handle_events():
    global running
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False


def reset_world():
    global world

    world = []

    grass = Grass()
    world.append(grass)

    team = [Boy() for i in range(10000)]
    world += team


def update_world():
    for o in world:
        o.update()
    pass


def render_world():
    clear_canvas()
    for o in world:
        o.draw()
    update_canvas()


running = True

open_canvas()
reset_world()
# game loop
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)
# finalization code
close_canvas()
