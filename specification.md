# MXF Sound Extractor - Specifikáció (Specification)

## 1. Cél
Egy egyszerű, telepítést nem igénylő Windows asztali alkalmazás készítése, amely `.mxf` formátumú videófájlokból kinyeri a hangsávot, és `.mp3` formátumban elmenti azt. A kimeneti fájlnak optimalizáltnak kell lennie egy későbbi, automatizált Speech-to-Text (szöveggé alakító) folyamathoz.

## 2. Felhasználói Kör (Célközönség)
- **Környezet:** Kifejezetten Windows OS.
- **Elvárás:** Semmilyen külső kodek, parancssori eszköz (FFmpeg), vagy egyéb program manuális telepítése ne legyen szükséges. A programnak teljesen hordozhatónak és azonnal futtathatónak kell lennie. ("nagypapa-biztos", nagyon egyszerű legyen a használata)

## 3. Funkcionális Követelmények

### 3.1. Bemenet (Input)
A programnak kétféle beviteli módot kell támogatnia:
1. **Drag & Drop:** A felhasználó ráhúzza az `.mxf` fájlt az alkalmazás `.exe` ikonjára. Ez azonnal elindítja a konverziót az adott fájlon.
2. **Dupla kattintás:** Ha a felhasználó paraméter nélkül, dupla kattintással indítja el az `.exe` fájlt, felugrik egy hagyományos Windows fájlválasztó ablak (Open File Dialog), ami csak `.mxf` fájlokra szűr.

### 3.2. Függőségkezelés (FFmpeg)
Mivel az FFmpeg a háttérben dolgozik, és nem akarjuk telepíttetni:
- Az alkalmazásnak (pld. elindításkor) automatikusan ellenőriznie kell az `FFmpeg` meglétét.
- Ha az `FFmpeg` hiányzik, az alkalmazásnak a háttérben le kell töltenie a megfelelő pre-built, statikus Windows binárist.
- Ezt a letöltött binárist lokálisan gyorsítótárazni kell (pl. `%LOCALAPPDATA%` mappába) a későbbi futtatások felgyorsítása érdekében.
- A letöltési folyamat során vizuális visszajelzést (progress indicator) kell kapnia a felhasználónak.

### 3.3. Feldolgozás (Processing) és Kimenet (Output)
A fájl feldolgozása a háttérben történik.
- **A kimeneti MP3 formátum beállításai:**
  - Codec: `libmp3lame`
  - Channels: `Mono` (1 csatorna) - Kifejezetten Speech-to-Text rendszerekhez.
  - Sample Rate: `44100 Hz`
  - Bitrate: `128 kbps CBR` (Konstans bitráta)
- **Mentési hely és név:** 
  Ugyanabba a mappába kell menteni, ahol a forrás `.mxf` fájl található, azonos névvel, de `.mp3` kiterjesztéssel.

### 3.4. Vizuális Felület és Visszajelzés
- Nincsenek parancssori ablakok (cmd/terminal) a felhasználó számára.
- A konvertálás alatt egy folyamatjelző (progress bar) vagy állapotüzenet mutatja, hol tart a folyamat a grafikus felületen.
- **Hibakezelés:** Minden hibát felhasználóbarát grafikus hibaablakban kell megjeleníteni.
- Sikeres befejezéskor értesítés jelenik meg, majd a program bezáródik.

## 4. Nem-Funkcionális Követelmények
- **Technikai Stack:** Python és `tkinter` alapú grafikus felület, `PyInstaller`-rel egyetlen `.exe` fájlba csomagolva.
