#!/usr/bin/python3

import argparse
import sys
from Bio import Phylo

parser=parser=argparse.ArgumentParser()
group_zrodlo = parser.add_mutually_exclusive_group(required=True) #uzytkownik moze wybrac tylko jedna z opcji
group.add_argument("-t", "--text", type=str, help="Drzewo pobierane z stdin");
group.add_argument("-f", "--file", type=str, help="Drzewo wczytywane z pliku zawierającego jedno drzewo")
group_zmiana=parser.add_argument_group()
group_zmiana.add_argument("-o", "--obecna_etykieta", type=str)
group_zmiana.add_argument("-n", "--nowa_etykieta", type=str) 
#nie wiem jak w tym miejscu zapewnic, zeby -o i -n musialy byc podawane razem, byc moze trzeba to po prostu sprawdzac w main
parser.add_argument("--output", type=str, action="store_false")
args=parser.parse_args()

def parsowanie(drzewo: string(drzewo.nwk)): #drzewo w pliku
    #2b)- gotowa implementacja 
    drzewo=Phylo.read(drzewo)