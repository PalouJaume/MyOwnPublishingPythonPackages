import sys
from imppkg.harmonic_mean import harmonic_mean
from termcolor import cprint

def main():
    measures = [float(m) for m in sys.argv[1:]]
    cprint(harmonic_mean(measures),"red","on_cyan")