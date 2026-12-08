"""
Uitwerking practicum 4, opdracht 2: eigenschappen
------------------------------------------------
Per voorwerp: oppervlakte, omtrek, zwaartepunt en omschrijvende rechthoek.

Gebaseerd op practicum_template.py. Bediening: sliders in de vensters,
toets t = trigger (analyseer huidig beeld), toets l = live aan/uit,
toets s = opslaan, toets q = stoppen.
"""
from DahengAvansLibrary.dahengCameraLibrary import dahengCamera
import cv2
import numpy as np

CAMERA = "Camera"
RESULTAAT = "Resultaat"


def niets(waarde):
    pass


def slider(naam):
    """Lees de waarde van een slider in het venster Resultaat."""
    return cv2.getTrackbarPos(naam, RESULTAAT)


def binair_beeld(beeld):
    """Backlight: voorwerpen zijn donker, dus inverteren zodat ze wit worden."""
    grijs = cv2.GaussianBlur(cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    _, binair = cv2.threshold(grijs, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return binair


def tekst(img, t, plek, kleur=(0, 0, 255), schaal=0.5):
    cv2.putText(img, t, plek, cv2.FONT_HERSHEY_SIMPLEX, schaal, kleur, 1)


def maak_sliders():
    cv2.createTrackbar("Min oppervlakte", RESULTAAT, 200, 5000, niets)


def verwerk(beeld):
    contouren, _ = cv2.findContours(binair_beeld(beeld), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    resultaat = beeld.copy()
    for c in contouren:
        oppervlakte = cv2.contourArea(c)
        if oppervlakte < slider("Min oppervlakte"):
            continue
        omtrek = cv2.arcLength(c, True)
        M = cv2.moments(c)
        cx, cy = int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"])
        x, y, w, h = cv2.boundingRect(c)

        cv2.rectangle(resultaat, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.circle(resultaat, (cx, cy), 4, (0, 0, 255), -1)
        tekst(resultaat, f"A={oppervlakte:.0f}", (x, y - 20))
        tekst(resultaat, f"O={omtrek:.0f}", (x, y - 5))
    return resultaat


def main():
    camera = dahengCamera(1)
    if not camera.isOpen():
        print("Geen camera gevonden of kan camera niet openen.")
        return

    # Vraag eerst op wat jouw camera kan (MER-132 en MER-133 verschillen)
    print("Binning:", camera.BinningHorizontal.get_range())
    camera.BinningHorizontal.set(2)
    camera.BinningVertical.set(2)

    exp = camera.ExposureTime.get_range()
    gain = camera.Gain.get_range()
    camera.startStream()

    cv2.namedWindow(CAMERA)
    cv2.namedWindow(RESULTAAT)
    cv2.createTrackbar("ExposureTime", CAMERA, int(camera.ExposureTime.get()), int(exp["max"]), niets)
    cv2.createTrackbar("Gain", CAMERA, int(camera.Gain.get()), int(gain["max"]), niets)
    maak_sliders()

    live = False                 # False = trigger-modus, True = elk beeld analyseren
    getriggerd_beeld = None      # het beeld van de laatste trigger
    triggers = 0                 # aantal triggers tot nu toe
    print("Druk op t (trigger) om het huidige beeld te analyseren, l = live, q = stoppen.")

    nummer = 0
    while True:
        belichting = max(cv2.getTrackbarPos("ExposureTime", CAMERA), int(exp["min"]))
        camera.ExposureTime.set(float(belichting))
        camera.Gain.set(float(cv2.getTrackbarPos("Gain", CAMERA)))

        beeld = camera.grab_frame()
        if beeld is None:
            print("Geen beeld ontvangen.")
            break
        cv2.imshow(CAMERA, beeld)

        toets = cv2.waitKey(1) & 0xFF
        if toets == ord("t"):
            # Trigger: bewaar een kopie van dit beeld voor de analyse
            getriggerd_beeld = beeld.copy()
            live = False
            triggers += 1
            print("Trigger", triggers, ": huidig beeld wordt geanalyseerd.")
        elif toets == ord("l"):
            live = not live
            print("Live analyse aan." if live else "Trigger-modus: druk op t.")
        elif toets == ord("q"):
            break

        # Kies welk beeld we analyseren: live het nieuwste, anders het getriggerde
        if live:
            analyse_beeld = beeld
        else:
            analyse_beeld = getriggerd_beeld

        if analyse_beeld is None:
            continue             # nog geen trigger geweest: niets te analyseren

        resultaat = verwerk(analyse_beeld)
        cv2.imshow(RESULTAAT, resultaat)

        if toets == ord("s"):
            naam = f"opname_{nummer:03d}_exp{belichting}.png"
            cv2.imwrite(naam, analyse_beeld)
            cv2.imwrite("resultaat_" + naam, resultaat)
            print("Opgeslagen:", naam)
            nummer += 1

    camera.stopStream()
    camera.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
