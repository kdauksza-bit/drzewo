import argparse
import os 
from visual import zapis
from parsowanie_wlasne import parsowanie_wlasne
from parsowanie_wlasne import parsowanie


def zamiana(drzewo, obecne, nowe):
    for lisc in drzewo.get_terminals():
        if lisc.name == obecne:
            lisc.name=nowe

def parser():
    parser=parser=argparse.ArgumentParser()
    zrodlo = parser.add_mutually_exclusive_group(required=True) #uzytkownik moze wybrac tylko jedna z opcji
    zrodlo.add_argument("-t", "--text", type=str, help="Drzewo pobierane z stdin");
    zrodlo.add_argument("-f", "--file", type=str, help="Drzewo wczytywane z pliku zawierającego jedno drzewo")
    group_zmiana=parser.add_argument_group()
    group_zmiana.add_argument("-o", "--obecna_etykieta", type=str, help="Obecna etykieta do zamiany")
    group_zmiana.add_argument("-n", "--nowa_etykieta", type=str, help="Nowa etykieta") 
    parser.add_argument("--output", type=str, default=None, help="Plik, do którego zostanie zapisana wizualizacja drzewa")
    parser.add_argument("--bio", action="store_const", const=True, help="Działanie pogramu z wykorzystaniem modułu Biopython") #jesli None- własna implementacja
    args=parser.parse_args()
    return args


def main():
  
    args=parser()

    if args.file:
        if os.path.isfile(args.file):
            drzewo=args.file
            if args.bio:
                drzewo,liscie=parsowanie(drzewo) #parswoanie bio
            else:
                with open(drzewo,"r") as f:
                    drzewo=parsowanie_wlasne(f.read()) #parswoanie wlasne
        else:
            raise Exception("Podany plik nie istnieje") #nie wiem czy potrzebne, a nawet jeśli to pewnie mało eleganckie
    else: #if args.text
        drzewo="temp_drzewo.txt"
        with open(drzewo, "w") as f:
            f.write(args.text)
        if args.bio:
            drzewo,liscie=parsowanie(drzewo) #parswoanie bio
        else:
            drzewo=parsowanie_wlasne(args.text) #parswoanie wlasne

    if args.obecna_etykieta:
        if not args.nowa_etykieta:
            raise Exception("Nie podano nowej nazwy etykiety")
        elif args.obecna_etykieta not in [lisc.name for lisc in drzewo.get_terminals()]:
            raise Exception("Podanej etykiety brak w drzewie")
        else:
            zamiana(drzewo, args.obecna_etykieta, args.nowa_etykieta)
            
    elif args.nowa_etykieta:
        if not args.obecna_etykieta:
            raise Exception("Nie podano nazwy obecnej etykiety")

    zapis(drzewo, args.output)

    if args.text:
        os.remove("temp_drzewo.txt")

if __name__=='__main__':
        main()