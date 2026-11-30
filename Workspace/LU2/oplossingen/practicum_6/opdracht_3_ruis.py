"""
Uitwerking practicum 6, opdracht 3: ruis (extra)
-----------------------------------------------
Links LoG (blur + Laplacian), rechts Canny. Zet Gain hoog en vergelijk.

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


def oneven(k):
    """Maak van een sliderwaarde een oneven kernelgrootte (1, 3, 5, ...)."""
    return 2 * k + 1


def canny(beeld):
    grijs = cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY)
    blur = slider("Blur")
    if blur > 0:
        grijs = cv2.GaussianBlur(grijs, (oneven(blur), oneven(blur)), 0)
    return cv2.Canny(grijs, slider("Laag"), slider("Hoog"))


def maak_sliders():
    cv2.createTrackbar("Laag", RESULTAAT, 50, 255, niets)
    cv2.createTrackbar("Hoog", RESULTAAT, 150, 255, niets)
    cv2.createTrackbar("Blur", RESULTAAT, 2, 7, niets)   # 0 = uit, anders kernel 2 * k + 1


def verwerk(beeld):
    klein = cv2.resize(beeld, None, fx=0.5, fy=0.5)
    grijs = cv2.cvtColor(klein, cv2.COLOR_BGR2GRAY)
    blur = slider("Blur")
    if blur > 0:
        grijs = cv2.GaussianBlur(grijs, (oneven(blur), oneven(blur)), 0)
    log = cv2.convertScaleAbs(cv2.Laplacian(grijs, cv2.CV_64F, ksize=3))
    return np.hstack([log, canny(klein)])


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
