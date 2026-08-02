PROGRAM = "MODI"
VERSION = "2.0.0"
FNF = 404
MISQUOTE = 500
STARTING_TROUBLE = 'Go listen to Modi (Script must start with "mitrooon" or "atmanirbhar")'
CONGRESS_RULE = 'Acche din nahi aaye (Script must end with "acche din aa gaye" or "viksit bharat")'
ERROR = "Oops. Are you sure you're right?"

LEX = {
    '+': 0,
    '-': 1,
    '*': 2,
    '/': 3,
    '%': 4,
    '**': 5,
    '==': 10,
    '<': 11,
    '>': 12,
    '<=': 13,
    '>=': 14,
    '!=': 15,
    '!': 20,
    '&&': 21,
    '||': 22,
    '(': 30,
    ')': 31,
    '{': 32,
    '}': 33,
    '=': 34,
    'if': 40,
    'then': 41,
    'else': 42,
    'until': 43,
    'print': 44,
    'input': 45,
    'hai': 50,
    'assert': 60,
    'var': 100,
    'num': 101,
    'str': 102,
    'sym': 103,
    'true': 104,
    'false': 105
}

WORDS = {
    "nahin": "nahi",
    "tho": "toh",
    "bhayyo": "bhaiyo",
    "beheno": "behno",
    "thak": "tak",
    "jyada": "zyada"
}


def usage():
    print(f"ModiScript v{VERSION} - Modi-themed Esoteric Programming Language Engine")
    print("Usage:", PROGRAM, "[options]", "[filename.chai]")
    print("  -d, --debug    Output lex and parse details to files")
    print("  -v, --version  Show ModiScript version")
    print("  -h, --help     Show this help message")
    print("\nRunning without arguments launches the interactive ModiScript REPL.")
    quit()


class ErrorHandler(Exception):
    def __init__(self, code, *args):
        self.code = code
        self.args = args

    def __str__(self):
        return ('Error: %s\n' % self.code) + (str(self.args) if self.args else '')

