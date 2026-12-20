from Bio.Phylo.BaseTree import Tree, Clade
from Bio import Phylo

def parsowanie_wlasne(drzewo: str):
    if not drzewo.strip() or drzewo.strip()[-1]!=";":
        raise Exception("zly format drzewa")
    tekst=drzewo.strip()[:-1].strip()
    dlugosc = len(tekst)

#aby parsowanie działało nawet jak dodamy spacje w formacie Newick
    def pomin_spacje(indeks):
        while indeks < dlugosc and tekst[indeks].isspace():
            indeks += 1
        return indeks
    
    def parsowanie_poddrzewa(indeks):
        indeks = pomin_spacje(indeks)
        if tekst[indeks]=="(":
            indeks +=1
            potomkowie =[]
            while True:
                potomek, indeks = parsowanie_poddrzewa(indeks)
                indeks = pomin_spacje(indeks)
                potomkowie.append(potomek) #szuka litery
                if indeks < dlugosc and tekst[indeks] == ",":
                    indeks += 1
                elif indeks < dlugosc and tekst[indeks] == ")":
                    indeks += 1
                    break
                else:
                    raise Exception("zly format drzewa")
            return Clade(clades=potomkowie), indeks
        
        #lisc
        start=indeks
        while indeks < dlugosc and tekst[indeks] not in ",()":
            indeks += 1
        nazwaLisc = tekst[start:indeks].strip()
        return Clade(name=nazwaLisc), indeks

    korzen, indeks=parsowanie_poddrzewa(0)
    return Tree(root=korzen)

def parsowanie(drzewo: str): 
    #2b)- gotowa implementacja 
    drzewo=Phylo.read(drzewo, "newick") #read bo 1 drzewo #type(drzewo): <class 'Bio.Phylo.Newick.Tree'>
    liscie=drzewo.get_terminals() #list
    return drzewo, liscie
