from Bio.Phylo.BaseTree import Tree, Clade
from Bio import Phylo

def parsowanie_wlasne(drzewo: str):
    #czy dodawac raise error jakby byl zly format
    tekst=drzewo[:-1]
    dlugosc = len(tekst)
    def parsowanie_poddrzewa(indeks):
        if tekst[indeks]=="(":
            indeks +=1
            potomkowie =[]
            while True:
                potomek, indeks = parsowanie_poddrzewa(indeks)
                potomkowie.append(potomek) #szuka litery
                if indeks < dlugosc and tekst[indeks] == ",":
                    indeks += 1
                elif indeks < dlugosc and tekst[indeks] == ")":
                    indeks += 1
                    break
            return Clade(clades=potomkowie), indeks
        
        #lisc
        start=indeks
        while indeks < dlugosc and tekst[indeks] not in ",()":
            indeks += 1
        nazwaLisc = tekst[start:indeks] #.strip jakaby mozna bylo wpisywac A, B
        return Clade(name=nazwaLisc), indeks

    korzen, indeks=parsowanie_poddrzewa(0)
    return Tree(root=korzen)

def parsowanie(drzewo: string): 
    #2b)- gotowa implementacja 
    drzewo=Phylo.read(drzewo, "newick") #read bo 1 drzewo #type(drzewo): <class 'Bio.Phylo.Newick.Tree'>
    liscie=drzewo.get_terminals() #list
    return drzewo, liscie

#TEST:
#wynik= parsowanie_wlasne("((a,c),b);")
#print(wynik.get_terminals())
#[Clade(name='a'), Clade(name='c'), Clade(name='b')]