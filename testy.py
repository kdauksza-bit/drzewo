import pytest
from visual import zapis
from parsowanie_wlasne import parsowanie_wlasne, parsowanie
from main import zamiana, main


def test_parsowanie_wlasne():
    drzewo=parsowanie_wlasne("(1,dwa,(3,4),(5,szesc));")
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci ==["1", "dwa", "3", "4", "5", "szesc"]

#sprawdza czy strip dobrze usuwa wszytskie białe znaki
#trzeba poprawidz jeszcze parsowanie_wlasne
def test_parsowanie_wlasne_strip():
    drzewo=parsowanie_wlasne(" (a, 1 ), c)\n ; ")
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci ==["a", "1", "c"]

#czy to co wychodzi z parsowania wlasnego i z biopythonem to to samo
def test_parsowanie_wlasne_z_biopythonem():
    drzewo_wlasne=parsowanie_wlasne("(a,b),cb);")
    drzewo_bio=parsowanie("(a,b),cb);")
    liscie_wlasne=[lisc.name for lisc in drzewo_wlasne.get_terminals()]
    liscie_bio=[lisc.name for lisc in drzewo_bio.get_terminals()]
    assert liscie_wlasne == liscie_bio


#dodac test z plikiem

def test_zamiana():
    drzewo=parsowanie_wlasne("(a,b),cb);")
    zamiana(drzewo, "b", "zm")
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci ==["a", "zm", "cb"]

#testy z raises exception


