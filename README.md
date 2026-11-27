# Symulator zbiornika

Interaktywny symulator napełniania zbiornika z odpływem swobodnym (Podstawy automatyki, laboratorium 1), zrobiony w [marimo](https://marimo.io).

Strona: https://sh499y.github.io/zbiornik_AUT/

## Założenia projektu

- symulator (`prototyp.py` – wersja skryptowa, `zbiornik.py` – notebook marimo)
- wizualizacja na żywo ze sliderami do parametrów

## Uruchomienie lokalne

```sh
# edycja notebooka
uvx marimo edit --sandbox zbiornik.py

# podgląd jako aplikacja
uvx marimo run --sandbox zbiornik.py
```

## Publikacja

Każdy push na `main` uruchamia workflow `.github/workflows/pages.yml`, który eksportuje `zbiornik.py` do statycznego HTML (WebAssembly) i publikuje go na GitHub Pages.

Lokalny podgląd eksportu:

```sh
uvx marimo export html-wasm zbiornik.py -o _site --mode run
python -m http.server --directory _site
```
