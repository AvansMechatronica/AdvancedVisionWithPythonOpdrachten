"""
Uitwerking practicum 1, opdracht 4: belichtingsreeks
---------------------------------------------------
Histogram plus het percentage pixels dat geclipt is (0 of 255).
Sla met s vijf opnames op bij oplopende ExposureTime en vergelijk ze.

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


def histogram_beeld(grijs, hoogte=200):
    """Teken het histogram van een grijsbeeld als plaatje van 256 pixels breed."""
    hist = cv2.calcHist([grijs], [0], None, [256], [0, 256])
    cv2.normalize(hist, hist, 0, hoogte, cv2.NORM_MINMAX)
    plaatje = np.zeros((hoogte, 256, 3), np.uint8)
    for x, h in enumerate(hist.flatten()):
        cv2.line(plaatje, (x, hoogte), (x, hoogte - int(h)), (255, 255, 255), 1)
    return plaatje


def maak_sliders():
    pass


def verwerk(beeld):
    grijs = cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY)
    totaal = grijs.size
    zwart = 100 * np.count_nonzero(grijs == 0) / totaal
    wit = 100 * np.count_nonzero(grijs == 255) / totaal

    plaatje = histogram_beeld(grijs)
    kleur_zwart = (0, 0, 255) if zwart > 1 else (0, 255, 0)
    kleur_wit = (0, 0, 255) if wit > 1 else (0, 255, 0)
    cv2.putText(plaatje, f"0: {zwart:.1f}%", (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, kleur_zwart, 1)
    cv2.putText(plaatje, f"255: {wit:.1f}%", (150, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, kleur_wit, 1)
    return plaatje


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
