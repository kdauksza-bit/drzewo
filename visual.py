from Bio import Phylo
import networkx as nx 
import matplotlib.pyplot as plt

def zapis(drzewo, plik, bio:bool): #drzewo juz type drzewo
    if bio: #jesli korzystamy z implemantacji biopython
        if not plik:
            Phylo.draw_ascii(drzewo) #wypisanie do stdout
        else:
            G=Phylo.to_networkx(drzewo)
            nx.draw(G)
            plt.savefig(plik)
    else:
        ...
    
    return
