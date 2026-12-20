import pytest
from visual import zapis
from parsowanie_wlasne import parsowanie_wlasne, parsowanie
from main import zamiana, main, parser
import sys


def test_parsowanie_wlasne():
    drzewo=parsowanie_wlasne("(1,dwa,(3,4),(5,szesc));")
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci ==["1", "dwa", "3", "4", "5", "szesc"]

#sprawdza czy strip dobrze usuwa wszytskie białe znaki
def test_parsowanie_wlasne_strip():
    drzewo=parsowanie_wlasne("( (a, 1 ), c) ; \n")
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci ==["a", "1", "c"]

#czy to co wychodzi z parsowania wlasnego i z biopythonem to to samo
def test_parsowanie_wlasne_z_biopythonem(tmp_path):
    plik=tmp_path / "pliktestowy.txt"
    with open(plik, "w") as f:
        f.write("((a,b),cb);")
    drzewo_wlasne=parsowanie_wlasne("((a,b),cb);")
    drzewo_bio, liscie_bio=parsowanie(str(plik))
    liscie_wlasne=[lisc.name for lisc in drzewo_wlasne.get_terminals()]
    liscie_bio=[lisc.name for lisc in drzewo_bio.get_terminals()]
    assert liscie_wlasne == liscie_bio

#test zamiany flag
def test_zamiana():
    drzewo=parsowanie_wlasne("((a,b),cb);")
    zamiana(drzewo, "b", "zm")
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci ==["a", "zm", "cb"]

#testy z raises exception
def test_plik_nie_istnieje(monkeypatch, tmp_path):
    nieistniejacy_plik=tmp_path / "brak.txt"
    monkeypatch.setattr(sys, "argv", ["main.py", "-f", str(nieistniejacy_plik)] )
    with pytest.raises(Exception, match="Podany plik nie istnieje"):
        main()

def test_brak_nowej_etykiety(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py", "-t", "((a,b),cb);", "-o", "a"] )
    with pytest.raises(Exception, match="Nie podano nowej nazwy etykiety"):
        main()

def test_brak_obecnej_etykiety(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py", "-t", "((a,b),cb);", "-n", "z"] )
    with pytest.raises(Exception, match="Nie podano nazwy obecnej etykiety"):
        main()

def test_zla_obecna_etykieta(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py", "-t", "((a,b),cb);", "-o", "z", "-n", "NOWA"] )
    with pytest.raises(Exception, match="Podanej etykiety brak w drzewie"):
        main()

def test_zly_format_drzewa():
    with pytest.raises(Exception, match="zly format drzewa"):
        parsowanie_wlasne("((a,b;")
