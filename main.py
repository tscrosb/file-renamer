import cmd, sys, os

class FileRenamer(cmd.Cmd):
    intro = 'Welcome to the file renamer. Type help or ? to list commands. \n'
    prompt = '(file-renamer) '

    def do_find(self, filename):
        print("hi")

if __name__ == "__main__":
    FileRenamer().cmdloop()
