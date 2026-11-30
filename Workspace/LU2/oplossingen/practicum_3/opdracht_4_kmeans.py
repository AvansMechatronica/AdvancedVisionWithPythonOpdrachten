"""
Uitwerking practicum 3, opdracht 4: K-means (extra)
--------------------------------------------------
Segmentatie op kleur met K-means. Het beeld wordt eerst verkleind,
omdat K-means anders te traag is voor live beeld.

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


def maak_sliders():
    cv2.createTrackbar("K", RESULTAAT, 2, 6, niets)


def verwerk(beeld):
    k = max(slider("K"), 2)
    klein = cv2.resize(beeld, (160, int(160 * beeld.shape[0] / beeld.shape[1])))
    pixels = np.float32(klein.reshape((-1, 3)))

    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    _, labels, centers = cv2.kmeans(pixels, k, None, criteria, 3, cv2.KMEANS_PP_CENTERS)

    gesegmenteerd = np.uint8(centers)[labels.flatten()].reshape(klein.shape)
    return cv2.resize(gesegmenteerd, (beeld.shape[1], beeld.shape[0]), interpolation=cv2.INTER_NEAREST)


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
