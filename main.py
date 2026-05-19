from cloudctl.cli.parser import parse_args
from cloudctl.cli.commands import handle_command

def main():
    args = parse_args()
    handle_command(args)

if __name__ == "__main__":
    main()