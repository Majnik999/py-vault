import argparse
import getpass
from .core import delete_key, get_key, list_keys, set_key, _copy_to_clipboard

def main():
    parser = argparse.ArgumentParser(description="Local encrypted API key vault")
    sub = parser.add_subparsers(dest="command", required=True)
    
    pset = sub.add_parser("set", help="Store or update an API key")
    pset.add_argument("name", help="Name of the API key")
    pset.add_argument("value", nargs="?", help="Value of the API key (if not provided, will prompt for input)")
    
    pget = sub.add_parser("get", help="Print an API key")
    pget.add_argument("name", help="Name of the API key")
    pget.add_argument("-nc", "--no-copy", action="store_true", help="Print the API key instead of copying it to the clipboard")
    
    pdel = sub.add_parser("delete", help="Delete an API key", aliases=["del"])
    pdel.add_argument("name", help="Name of the API key")
    
    sub.add_parser("list", help="List all stored API key names")
    
    args = parser.parse_args()
    
    if args.command == "set":
        if args.value is None:
            value = getpass.getpass(prompt="Enter the API key: ")
        else:
            value = args.value
        set_key(args.name, value)
        print(f"Saved \"{args.name}\"")
    elif args.command == "get":
        value = get_key(args.name)
        if args.no_copy:
            print(value)
        else:
            if _copy_to_clipboard(value):
                print("Copy failed. Use --no-copy to print the value instead.")
    elif args.command in ["delete", "del"]:
        if delete_key(args.name):
            print(f"Deleted \"{args.name}\"")
        else:
            print(f"Key \"{args.name}\" not found")
    elif args.command == "list":
        keys = list_keys()
        if keys:
            print("\n".join(keys))
        else:
            print("No keys found")