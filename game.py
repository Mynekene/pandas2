from mapmanager import MapManager
from hero import Hero
from direct.showbase.ShowBase import ShowBase
class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.maps = MapManager()
        self.maps.load_lend()
        self.hero = Hero()

game = Game()
game.run()