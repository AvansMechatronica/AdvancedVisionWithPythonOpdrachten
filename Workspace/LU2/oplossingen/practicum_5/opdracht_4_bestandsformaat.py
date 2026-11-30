"""
Uitwerking practicum 5, opdracht 4: bestandsformaat
--------------------------------------------------
Codeert het live beeld als PNG en als JPEG (kwaliteit instelbaar), leest
beide terug en past hetzelfde HSV-masker toe. Het resultaat toont in rood de
pixels waar de twee maskers verschillen. Met toets s bewaar je de opname;
dat gebeurt altijd als PNG.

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


def hsv_masker(beeld):
    """HSV-masker uit de sliders. Is H min groter dan H max (rood), dan
    worden twee maskers gecombineerd: van H min tot 179 en van 0 tot H max."""
    hsv = cv2.cvtColor(beeld, cv2.COLOR_BGR2HSV)
    h1, h2 = slider("H min"), slider("H max")
    s1, s2 = slider("S min"), slider("S max")
    v1, v2 = slider("V min"), slider("V max")
    if h1 <= h2:
        return cv2.inRange(hsv, (h1, s1, v1), (h2, s2, v2))
    onder = cv2.inRange(hsv, (0, s1, v1), (h2, s2, v2))
    boven = cv2.inRange(hsv, (h1, s1, v1), (179, s2, v2))
    return cv2.bitwise_or(onder, boven)


def maak_hsv_sliders(venster):
    cv2.createTrackbar("H min", venster, 0, 179, niets)
    cv2.createTrackbar("H max", venster, 179, 179, niets)
    cv2.createTrackbar("S min", venster, 80, 255, niets)
    cv2.createTrackbar("S max", venster, 255, 255, niets)
    cv2.createTrackbar("V min", venster, 50, 255, niets)
    cv2.createTrackbar("V max", venster, 255, 255, niets)


def maak_sliders():
    maak_hsv_sliders(RESULTAAT)
    cv2.createTrackbar("JPEG kwaliteit", RESULTAAT, 30, 100, niets)


def verwerk(beeld):
    _, png = cv2.imencode(".png", beeld)
    _, jpg = cv2.imencode(".jpg", beeld, [cv2.IMWRITE_JPEG_QUALITY, max(slider("JPEG kwaliteit"), 1)])
    uit_png = cv2.imdecode(png, cv2.IMREAD_COLOR)
    uit_jpg = cv2.imdecode(jpg, cv2.IMREAD_COLOR)

    verschil = cv2.bitwise_xor(hsv_masker(uit_png), hsv_masker(uit_jpg))
    resultaat = cv2.cvtColor(hsv_masker(uit_png), cv2.COLOR_GRAY2BGR)
    resultaat[verschil > 0] = (0, 0, 255)

    tekst = f"PNG {len(png) // 1024} kB, JPEG {len(jpg) // 1024} kB, verschil {np.count_nonzero(verschil)} px"
    cv2.putText(resultaat, tekst, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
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
