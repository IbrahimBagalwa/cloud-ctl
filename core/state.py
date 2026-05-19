import json
import os

STATE_FILE = "state.json"

class StateManager:
    def __init__(self):
        self.state = self._load_state()

    # TODO: load state from file
    def _load_state(self):
        """
        If file doesn't exist:
            return {"servers": []}
        """
        pass

    # TODO: save state to file
    def _save_state(self):
        pass

    # TODO: list resources
    def list_resources(self):
        pass

    # TODO: delete resource
    def delete(self, name):
        pass

    # TODO: update resource
    def update(self, name, cpu, memory):
        pass