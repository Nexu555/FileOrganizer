# Porządek w Pobranych

Mała aplikacja dla Windows, która pomaga uporządkować folder z pobranymi plikami. Pokazuje podgląd kategorii, zanim cokolwiek przeniesie.

## Co robi

- grupuje pliki bezpośrednio w wybranym folderze według typu: obrazy, dokumenty, wideo, audio, archiwa, instalatory, kod i pozostałe;
- pokazuje podgląd oraz liczbę i rozmiar plików;
- przenosi pliki dopiero po kliknięciu przycisku i potwierdzeniu;
- nie usuwa plików ani nie skanuje podfolderów;
- zachowuje pliki o tej samej nazwie, dopisując numer przy kolizji;
- pozwala cofnąć ostatnie porządkowanie, o ile przeniesione pliki nadal są na miejscu.

## Pobieranie

Gotowy plik dla Windows będzie dostępny w zakładce **Releases** po opublikowaniu wydania. Na tym etapie repozytorium zawiera kod źródłowy i konfigurację budowania; nie ma jeszcze wydania ani gotowego pliku EXE.

Aby zbudować EXE ręcznie na Windows z Pythonem:

1. Otwórz terminal w katalogu projektu.
2. Uruchom: `python -m pip install pyinstaller==6.22.3`
3. Uruchom: `pyinstaller --noconfirm --clean --onefile --windowed --name PobranePorzadek main.py`
4. Plik znajdziesz w `dist/PobranePorzadek.exe`.

GitHub Actions może też zbudować plik. Wybierz **Actions → Build Windows EXE → Run workflow**, aby otrzymać artefakt z kompilacji. Aby utworzyć wydanie do pobrania z Releases, dodaj tag zaczynający się od `v`, na przykład `v0.1.0`.

## Ostrzeżenie Windows

Windows może pokazać ostrzeżenie SmartScreen dla nowego lub niepodpisanego pliku EXE, ponieważ nie ma on jeszcze rozpoznanej reputacji wydawcy. Nie wynika to z braku licencji do kodu. Samo ostrzeżenie nie potwierdza ani bezpieczeństwa, ani złośliwości programu. Przed uruchomieniem sprawdź źródło i kod. [Microsoft wyjaśnia działanie reputacji SmartScreen](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation).

Projekt nie ma obecnie wybranej licencji do ponownego użycia kodu. Publikacja plików w publicznym repozytorium nie oznacza automatycznie zgody na ich kopiowanie lub dalszą dystrybucję.

## Kod źródłowy

Aplikacja używa biblioteki standardowej Pythona i Tkinter. Nie łączy się z internetem i nie wysyła plików poza komputer.
