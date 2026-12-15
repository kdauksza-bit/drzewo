from Bio import Phylo
import networkx as nx 
import matplotlib.pyplot as plt

def zapis(drzewo, plik=None): #drzewo juz type drzewo
        if not plik:
            Phylo.draw_ascii(drzewo) #wypisanie do stdout
        else:
            G=Phylo.to_networkx(drzewo) #drzewo do pliku
            nazwy={wezel: wezel.name for wezel in G.nodes() if wezel.name != None}
            nx.draw(G, labels=nazwy, with_labels=True, node_color="lightpink")
            plt.savefig(plik)

