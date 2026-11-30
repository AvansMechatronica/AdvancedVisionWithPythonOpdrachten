"""
Uitwerking practicum 5, opdracht 1: witbalans
--------------------------------------------
Zet automatische witbalans aan en toont de gemiddelde B, G en R in het
midden van het beeld. Bij een wit vel horen die ongeveer gelijk te zijn.

Voeg eerst in DahengAvansLibrary/dahengFeatureList.py onder
'# AnalogControls Section' deze regel toe (controleer naam en type in
de Daheng Python-handleiding, paragraaf 3.4):

    ("BalanceWhiteAuto", featureType.Enum),

Zet WITBALANS hieronder op False om het verschil te zien.

Gebaseerd op practicum_template.py. Bediening: sliders in de vensters,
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


WITBALANS = True


def maak_sliders():
    pass


def verwerk(beeld):
    h, w = beeld.shape[:2]
    midden = beeld[h // 3:2 * h // 3, w // 3:2 * w // 3]
    b, g, r, _ = cv2.mean(midden)

    resultaat = beeld.copy()
    cv2.rectangle(resultaat, (w // 3, h // 3), (2 * w // 3, 2 * h // 3), (0, 255, 255), 2)
    cv2.putText(resultaat, f"B={b:.0f} G={g:.0f} R={r:.0f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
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

    # Automatische witbalans (feature eerst toevoegen in dahengFeatureList.py)
    camera.BalanceWhiteAuto.set("Continuous" if WITBALANS else "Off")
    print("BalanceWhiteAuto:", camera.BalanceWhiteAuto.get())

    exp = camera.ExposureTime.get_range()
    gain = camera.Gain.get_range()
    camera.startStream()

    cv2.namedWindow(CAMERA)
    cv2.namedWindow(RESULTAAT)
    cv2.createTrackbar("ExposureTime", CAMERA, int(camera.ExposureTime.get()), int(exp["max"]), niets)
    cv2.createTrackbar("Gain", CAMERA, int(camera.Gain.get()), int(gain["max"]), niets)
    maak_sliders()

    nummer = 0
    while True:
        belichting = max(cv2.getTrackbarPos("ExposureTime", CAMERA), int(exp["min"]))
        camera.ExposureTime.set(float(belichting))
        camera.Gain.set(float(cv2.getTrackbarPos("Gain", CAMERA)))

        beeld = camera.grab_frame()
        if beeld is None:
            print("Geen beeld ontvangen.")
            break

        resultaat = verwerk(beeld)
        cv2.imshow(CAMERA, beeld)
        cv2.imshow(RESULTAAT, resultaat)

        toets = cv2.waitKey(1) & 0xFF
        if toets == ord("s"):
            naam = f"opname_{nummer:03d}_exp{belichting}.png"
            cv2.imwrite(naam, beeld)
            cv2.imwrite("resultaat_" + naam, resultaat)
            print("Opgeslagen:", naam)
            nummer += 1
        elif toets == ord("q"):
            break

    camera.stopStream()
    camera.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
