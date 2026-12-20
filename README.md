# ***drzewo :)***
Skrypt do wczytywania drzew w formacie Newick oraz ich wizualizacji i zmiany etykiety liścia.

## Parametry i opcje

***Wczytywanie*** - należy wybrać jedną z poniższych opcji:
- `-f`, `--file`: wczytywanie drzewa z pliku tekstowego
- `-t`, `--text`: wczytywanie drzewa bezpośrednio z wiersza poleceń

***Zmiana etykiety liścia*** - należy podać obie opcje:
- `-o`, `--obecna_etykieta`: wskazanie etykiety liścia, którą użytkownik chce zmienić
- `-n`, `--nowa_etykieta`: etykieta wstawiana do drzewa w miejsce poprzedniej

***Zapis i wizualizacja drzewa***
- `--output`: plik, do którego zostanie zapisana wizualizacja drzewa; jeśli flaga nie zostanie podana drzewo będzie wypisane do terminala jako rysunek ASCII

***Wybór implementacji***
- `--bio`: w przypadku podania tej flagi w działaniu programu wykorzystana zostanie implementacja z modułu Bio.Phylo

## Wymagania
Projekt wymaga Pythona 3 oraz bibliotek zawartych w pliku requirements.txt, które można zainstalować przy użyciu następującego polecenia:
```bash
pip install -r requirements.txt
```
## Input
Skrypt obsługuje drzewa w formacie Newick bez etykiet węzłów wewnętrznych lub krawędzi. W przypadku wykorzystania własnej implementacji do prasowania, podanie takiego drzewa zakończy się zwróceniem błędu.

## Output
Przy uruchomieniu programu z plikiem podanym w opcji --output, zostanie do niego zapisany wykres przedstawiający drzewo w postaci grafu, utworzony przy pomocy bibliotek networkx oraz matplotlib. Dozwolone formaty pliku wynikowego to avif, eps, gif, jpeg, jpg, pdf, pgf, png, ps, raw, rgba, svg, svgz, tif, tiff oraz webp.

## Przykładowe użycie
- Podanie drzewa z linii poleceń i wypisanie do terminala:
```bash
python3 main.py -t "(((A,B),(C,D)),(E,F,G));" 
```
- Podanie drzewa z pliku, zapisanie wykresu do pliku, użycie implementacji Biopython.Phylo:
```bash
python3 main.py -f drzewo.nwk --output wynik.jpg --bio
```
- Zamiana etykiet
```bash
python3 main.py -t "(((A,B),(C,D)),(E,F,G));" -o "A" -n "Z"
```
## Testy
Aby przeprowadzić testy jednostkowe, będąc w katalogu z projektem należy w linii poleceń podać komendę `pytest`. 