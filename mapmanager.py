class MapManager():
    def __init__(self):
        self.model = "block.egg"
        self.texture = "block.png"
        self.file = "land.txt"

    def addblock(self, position):
        self.block = loader.loadModel(self.model)
        self.block.setTexture(loader.loadTexture(self.texture))
        self.block.setPos(position)
        self.block.reparentTo(render)

    def load_lend(self):
        x, y = 0, 0
        with open (self.file) as file:
            string_list = file.readlines()
            for string in string_list:
                x = 1
                int_string = list(map(int, string.split(" ")))
                for element in int_string:
                    for i in range(element +1):
                        self.addblock((x, y, i))
                    x += 1
                y += 1