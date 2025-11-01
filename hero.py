camera = "c"
forward = "w"
backward = "s"
left = "a"
right = "d"
rotate_l = "arrow_left"
rotate_r = "arrow_right"
up = "up"
down = "down"




class Hero():
    def __init__(self):
        self.FP = True
        self.hero = loader.loadModel('smiley')
        #self.hero.setTexture(loader.loadTexture('block.png'))
        self.hero.setColor((0, 0.5, 0, 1))
        self.hero.setPos((10, 20, 3))
        self.hero.setScale(0.4)
        self.hero.reparentTo(render)
        self.CAM_bind()
        self.accept_events()

    def CAM_bind(self):
        base.disableMouse()
        base.camera.setH(180)
        base.camera.reparentTo(self.hero)
        base.camera.setPos((0, 0, 1.5))
        self.FP = True

    def CAM_up(self):
        pos = self.hero.getPos()
        base.mouseInterfaceNode.setPos(pos[0], -pos[1], -pos[2] -2)
        base.camera.reparentTo(render)
        #self.enable_mouse
        self.FP = False

    def camera_change(self):
        if self.FP:
            self.CAM_up()
        else:
            self.CAM_bind()

    def look_at (self, angle):
        x = round(self.hero.getX())
        y = round(self.hero.getY())
        z = round(self.hero.getZ())

        dx, dy = self.check_dir(angle)

        return (x + dx, y + dy, z)

    def check_dir (self, angle):
        if angle <= 20:
            return (0, -1)
        elif angle <= 65:
            return (1, -1)
        elif angle <= 110:
            return (1, 0)
        elif angle <= 155:
            return (1, 1)
        elif angle <= 200:
            return (0, 1)
        elif angle <= 245:
            return (-1, 1)
        elif angle <= 290:
            return (-1, 0)
        elif angle <= 335:
            return (-1, -1)
        else:
            return (0, -1)


    def try_move (self, angle):
        pass

    def just_move (self, angle):
        pass

    def move_to (self, angle):
        if self.mode:
            self.mode = False
        else:
            self.just_move(angle)

    def changeMode(self):
        if self.mode:
            self.mode = False
        else:
            self.mode = True

    def forward (self):
        angle = self.hero.getH() % 360
        self.move_to(angle)

    def backward (self):
        angle = (self.hero.getH()+ 180) % 360
        self.move_to(angle)

    def left (self):
        angle = (self.hero.getH()+ 90) % 360
        self.move_to(angle)

    def right (self):
        angle = (self.hero.getH()+ 270) % 360
        self.move_to(angle)

    def rotate_l (self):
        self.hero.setH(self.hero.getH()+ 5)

    def rotate_r (self):
        self.hero.setH(self.hero.getH()- 5)

    def accept_events(self):
        base.accept(camera, self.camera_change)

        base.accept(rotate_l, self.rotate_l)
        base.accept(rotate_l+ "-repeat", self.rotate_l)
        base.accept(rotate_r, self.rotate_r)
        base.accept(rotate_r+ "-repeat", self.rotate_r)        
        base.accept(forward, self.forward)
        base.accept(forward+ "-repeat", self.forward)
        base.accept(backward, self.backward)
        base.accept(backward+ "-repeat", self.backward)
        base.accept(left, self.left)
        base.accept(left+ "-repeat", self.left)
        base.accept(right, self.right)
        base.accept(right+ "-repeat", self.right)
        
        
