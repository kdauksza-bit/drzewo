#!/usr/bin/env python3

import argparse
import sys
from Bio import Phylo
import os
import re

parser=parser=argparse.ArgumentParser()
zrodlo = parser.add_mutually_exclusive_group(required=True) #uzytkownik moze wybrac tylko jedna z opcji
zrodlo.add_argument("-t", "--text", type=str, help="Drzewo pobierane z stdin");
zrodlo.add_argument("-f", "--file", type=str, help="Drzewo wczytywane z pliku zawierającego jedno drzewo")
group_zmiana=parser.add_argument_group()
group_zmiana.add_argument("-o", "--obecna_etykieta", type=str, help="Obecna etykieta do zamiany")
group_zmiana.add_argument("-n", "--nowa_etykieta", type=str, help="Nowa etykieta") 
#nie wiem jak w tym miejscu zapewnic, zeby -o i -n musialy byc podawane razem, byc moze trzeba to po prostu sprawdzac w main
parser.add_argument("--output", type=str, default=None, help="Plik, do którego zostanie zapisana wizualizacja drzewa")
args=parser.parse_args()

def parsowanie(drzewo: string): 
    #2b)- gotowa implementacja 
    drzewo=Phylo.read(drzewo, "newick") #read bo 1 drzewo #type(drzewo): <class 'Bio.Phylo.Newick.Tree'>
    liscie=drzewo.get_terminals() #list
    return drzewo, liscie

def zapis(drzewo, plik):
    if plik:
        with open(plik, "w") as f:
            Phylo.draw_ascii(drzewo, file=f)
    else:
        Phylo.draw_ascii(drzewo)
    return

def zamiana(drzewo:str, obecne, nowe):
    drzewo=re.sub(obecne, nowe, drzewo)
    print(drzewo)

def main():
    if args.file:
        if os.isfile(args.file):
            drzewo=args.file
            drzewo,liscie=parsowanie(drzewo)
        else:
            raise Exception("Podany plik nie istnieje") #nie wiem czy potrzebne, a nawet jeśli to pewnie mało eleganckie
    else: #if args.text
        drzewo="temp_drzewo.txt"
        with open(drzewo, "w") as f:
            f.write(args.text)
        drzewo,liscie=parsowanie(drzewo)

    zapis(drzewo, args.output)

    if args.obecna_etykieta:
        if not args.nowa_etykieta:
            raise Exception("Nie podano nowej nazwy etykiety")
        else: 
            if args.file:
                with open(args.file, "r") as f:
                    zamiana(f, args.obecna_etykieta, args.nowa_etykieta)
            else:
                zamiana(args.text, args.obecna_etykieta, args.nowa_etykieta)
    elif args.nowa_etykieta:
        if not args.obecna_etykieta:
            raise Exception("Nie podano nazwy obecnej etykiety")
    else:
        pass 

    if args.text:
        os.remove("temp_drzewo.txt")

if __name__=='__main__':
        main()