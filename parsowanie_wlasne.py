#((A,B),(C,D));
from Bio.Phylo.BaseTree import Tree, Clade

def parsowanie_wlasne(drzewo: str):
    #czy dodawac raise error jakby byl zly format
    tekst=drzewo[:-1]
    indeks=0 #ZMIEN
    dlugosc = len(tekst)
    def parsowanie_poddrzewa():
        if tekst[indeks]=="(":
            indeks +=1
            potomkowie =[]
            while True:
                potomkowie.append(parsowanie_poddrzewa()) #szuka litery
                if indeks < dlugosc and tekst[indeks] == ",":
                    indeks += 1
                elif indeks < dlugosc and tekst[indeks] == ")":
                    indeks += 1
                    break
            return Clade(clades=potomkowie)
        
        #lisc
        start=indeks
        while indeks < dlugosc and tekst[indeks] not in ",()":
            indeks += 1
        nazwaLisc = tekst[start:indeks] #.strip jkaby mozna bylo wpisywac A, B
        return Clade(name=nazwaLisc)

    korzen=parsowanie_poddrzewa()
    return Tree(root=korzen)
