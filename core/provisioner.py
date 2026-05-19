from cloudctl.utils.file_loader import load_file
from cloudctl.utils.time_utils import simulate_delay

class Provisioner:
    def __init__(self, state_manager):
        self.state = state_manager

    # TODO: create resources from file
    def create(self, file_path, dry_run=False):
        """
        Steps:
        1. Load config
        2. Validate structure
        3. Loop servers
        4. Simulate creation
        5. Save to state
        """
        pass