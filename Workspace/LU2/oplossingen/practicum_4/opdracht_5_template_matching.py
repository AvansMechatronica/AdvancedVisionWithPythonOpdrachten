"""
Uitwerking practicum 4, opdracht 5: template matching (extra)
------------------------------------------------------------
Leg het voorwerp in het blauwe kader en zet de slider Sjabloon opslaan op 1.
Het kader wordt dan bewaard als sjabloon.png. Zet de slider terug op 0:
daarna zoekt het script het voorwerp live terug.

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


import os

SJABLOON = "sjabloon.png"


def maak_sliders():
    cv2.createTrackbar("Sjabloon opslaan", RESULTAAT, 0, 1, niets)


def verwerk(beeld):
    grijs = cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY)
    h, w = grijs.shape
    x1, y1, x2, y2 = w // 2 - w // 8, h // 2 - h // 8, w // 2 + w // 8, h // 2 + h // 8
    resultaat = beeld.copy()

    if slider("Sjabloon opslaan") == 1:
        cv2.imwrite(SJABLOON, grijs[y1:y2, x1:x2])
        cv2.rectangle(resultaat, (x1, y1), (x2, y2), (255, 0, 0), 2)
        cv2.putText(resultaat, "Sjabloon opgeslagen", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
        return resultaat

    if not os.path.exists(SJABLOON):
        cv2.rectangle(resultaat, (x1, y1), (x2, y2), (255, 0, 0), 2)
        cv2.putText(resultaat, "Leg voorwerp in kader", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
        return resultaat

    sjabloon = cv2.imread(SJABLOON, cv2.IMREAD_GRAYSCALE)
    score_kaart = cv2.matchTemplate(grijs, sjabloon, cv2.TM_CCOEFF_NORMED)
    _, score, _, plek = cv2.minMaxLoc(score_kaart)
    sh, sw = sjabloon.shape
    kleur = (0, 255, 0) if score > 0.7 else (0, 0, 255)
    cv2.rectangle(resultaat, plek, (plek[0] + sw, plek[1] + sh), kleur, 2)
    cv2.putText(resultaat, f"Score: {score:.2f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, kleur, 2)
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
