class Server:
    def __init__(self, name, cpu, memory):
        self.name = name
        self.cpu = cpu
        self.memory = memory

    def to_dict(self):
        """
        Convert object → dictionary for JSON storage
        """
        pass