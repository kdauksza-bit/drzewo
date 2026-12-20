import pytest
from visual import zapis
from parsowanie_wlasne import parsowanie_wlasne, parsowanie
from main import zamiana, main, parser
import sys

#testy parsowania
@pytest.mark.parametrize("drzewo, expected", [("(1,dwa,(3,4),(5,szesc));", ["1", "dwa", "3", "4", "5", "szesc"]),
("(((A,B),(C,D)),(E,F,G));", ["A", "B", "C", "D", "E", "F", "G"]), 
("( (a, 1 ), c) ; \n", ["a", "1", "c"])])
def test_parsowanie_wlasne(drzewo, expected):
    drzewo=parsowanie_wlasne(drzewo)
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci == expected 

#sprawdza czy strip dobrze usuwa wszytskie białe znaki
@pytest.mark.parametrize("drzewo, expected", [("( (a, 1 ), c) ; \n", ["a", "1", "c"]),
("\t(((A,B),(C,D)),(E   ,F,G));\t\n", ["A", "B", "C", "D", "E", "F", "G"])])
def test_parsowanie_wlasne_strip(drzewo, expected):
    drzewo=parsowanie_wlasne(drzewo)
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci == expected

#sprawdza czy to co wychodzi z parsowania własnego i z biopythonem to to samo
def test_parsowanie_wlasne_z_biopythonem(tmp_path):
    plik=tmp_path / "pliktestowy.txt"
    with open(plik, "w") as f:
        f.write("((a,b),cb);")
    drzewo_wlasne=parsowanie_wlasne("((a,b),cb);")
    drzewo_bio, liscie_bio=parsowanie(str(plik))
    text="((a,b),cb);"
    drzewo_wlasne=parsowanie_wlasne(text)
    drzewo_plik= tmp_path / "drzewo.nwk"
    drzewo_plik.write_text(text)
    drzewo_bio, liscie_bio=parsowanie(drzewo_plik)
    liscie_wlasne=[lisc.name for lisc in drzewo_wlasne.get_terminals()]
    liscie_bio=[lisc.name for lisc in drzewo_bio.get_terminals()]
    assert liscie_wlasne == liscie_bio

#test zamiany flag
def test_zamiana():
    drzewo=parsowanie_wlasne("((a,b),cb);")
    zamiana(drzewo, "b", "zm")

@pytest.mark.parametrize("drzewo, obecne, nowe, expected", [("((a,b),cb);", "b", "zm",["a", "zm", "cb"]),
("(((A,B),(C,D)),(E,F,G));", "E", "X", ["A", "B", "C", "D", "X", "F", "G"])])
def test_zamiana(drzewo, obecne, nowe, expected):
    drzewo=parsowanie_wlasne(drzewo)
    zamiana(drzewo, obecne, nowe)
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    assert nazwy_lisci == expected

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

@pytest.mark.parametrize("drzewo", ["((a,b;", "(((A,B),(C,D)),(E,F,G))", "  ", "(A,B,(C,D)E)F;     ", "((B:0.2,(C:0.3,D:0.4)E:0.5)F:0.1)A;"])
def test_zly_format_drzewa(drzewo):
    with pytest.raises(Exception, match="zly format drzewa"):
        parsowanie_wlasne(drzewo)

@pytest.mark.parametrize("drzewo", ["( (a, 1 ), c) ; \n", "((a,b),cb);", "(1,dwa,(3,4),(5,szesc));"])
def test_visual_stdout(capsys, drzewo):
    drzewo= parsowanie_wlasne(drzewo)
    nazwy_lisci=[lisc.name for lisc in drzewo.get_terminals()]
    zapis(drzewo)
    captured = capsys.readouterr().out
    for lisc in nazwy_lisci:
        assert lisc in captured

def test_visual_zapis(tmp_path):
    drzewo = parsowanie_wlasne("((a,b),cb);")
    wynik = tmp_path / "wynik.jpeg"
    zapis(drzewo, wynik)
    assert wynik.exists()
    assert wynik.stat().st_size>0 #powstał niepusty plik

