# ***drzewo :)***
Program do wczytywania drzew w formacie Newick oraz ich wizualizacji i zmiany etykiety liścia.

## Parametry i opcje

***Wczytywanie*** - należy wybrać jedną z poniższych opcji:
- -f, file: wczytywanie drzewa z pliku tesktowego
- -t, text: wczytywanie drzewa bezpośrednio z wiersza poleceń

***Zmiana etykiety liścia*** - należy podać obie opcje:
- -o, obecna_etykieta: wskazanie etykiety liścia, którą użytkownik chce zmienić
- -n, nowa_etykieta: etykieta wstawiana do drzewa w miejsce poprzedniej

***Zapis i wizualizacja drzewa***
- --output: plik, do którego zostanie zapisana wizualizacja drzewa, [tutaj napisac ze bez tej opcji wypisze sie do terminala czy w osobnej sekcji o wizualizacji? chyba oddzielnie]

***Wybór implementacji***
- --bio: w przypadku podania tej flagi w działaniu programu wykorzystana zostanie implementacja z modułu Bio.Phylo
