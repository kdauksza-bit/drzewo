#!/usr/bin/env python3

import argparse
import sys
from Bio import Phylo

parser=parser=argparse.ArgumentParser()
zrodlo = parser.add_mutually_exclusive_group(required=True) #uzytkownik moze wybrac tylko jedna z opcji
zrodlo.add_argument("-t", "--text", type=str, help="Drzewo pobierane z stdin");
zrodlo.add_argument("-f", "--file", type=str, help="Drzewo wczytywane z pliku zawierającego jedno drzewo")
group_zmiana=parser.add_argument_group()
group_zmiana.add_argument("-o", "--obecna_etykieta", type=str, help="Obecna etykieta do zamiany")
group_zmiana.add_argument("-n", "--nowa_etykieta", type=str, help="Nowa etykieta") 
#nie wiem jak w tym miejscu zapewnic, zeby -o i -n musialy byc podawane razem, byc moze trzeba to po prostu sprawdzac w main
parser.add_argument("--output", type=str, help="Plik, do którego zostanie zapisana wizualizacja drzewa")
args=parser.parse_args()

def parsowanie(drzewo: string(drzewo.nwk)): #drzewo w pliku
    #2b)- gotowa implementacja 
    drzewo=Phylo.read(drzewo) #read bo 1 drzewo #type(drzewo): <class 'Bio.Phylo.Newick.Tree'>
    liscie=drzewo.get_terminals() #list
    return drzewo, liscie

def zapisz(drzewo, plik):
    og=sys.stdout
    with open(pkik, "w") as f:
        sys.stdout=f
        Phylo.draw_ascii(drzewo)
        sys.stdout=og
    return
