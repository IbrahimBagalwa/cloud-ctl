from cloudctl.core.state import StateManager
from cloudctl.core.provisioner import Provisioner

# TODO: wire everything together here

def handle_command(args):
    """
    This is the main router.
    It decides what to do based on CLI command.
    """

    state = StateManager()
    provisioner = Provisioner(state)

    if args.command == "create":
        provisioner.create(args.file, dry_run=args.dry_run)

    elif args.command == "list":
        state.list_resources()

    elif args.command == "delete":
        state.delete(args.name)

    elif args.command == "update":
        state.update(args.name, args.cpu, args.memory)

    else:
        print("Unknown command")