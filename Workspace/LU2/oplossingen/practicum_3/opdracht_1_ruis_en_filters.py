"""
Uitwerking practicum 3, opdracht 1: ruis en filters
--------------------------------------------------
Kies een filter en kernelgrootte. Een tweede venster Zoom toont het midden
van het beeld drie keer vergroot, zodat je ruis en randscherpte ziet.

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


def oneven(k):
    """Maak van een sliderwaarde een oneven kernelgrootte (1, 3, 5, ...)."""
    return 2 * k + 1


FILTERS = ["geen", "mean", "gaussian", "mediaan"]


def filter_beeld(beeld):
    """Slider Filter: 0 = geen, 1 = mean, 2 = Gaussian, 3 = mediaan."""
    keuze = slider("Filter")
    k = oneven(slider("Kernel"))
    if keuze == 1:
        return cv2.blur(beeld, (k, k))
    if keuze == 2:
        return cv2.GaussianBlur(beeld, (k, k), 0)
    if keuze == 3:
        return cv2.medianBlur(beeld, k)
    return beeld


def maak_sliders():
    cv2.createTrackbar("Filter", RESULTAAT, 2, 3, niets)
    cv2.createTrackbar("Kernel", RESULTAAT, 1, 7, niets)   # kernel = 2 * k + 1


def verwerk(beeld):
    gefilterd = filter_beeld(beeld)

    h, w = gefilterd.shape[:2]
    midden = gefilterd[h // 2 - h // 8:h // 2 + h // 8, w // 2 - w // 8:w // 2 + w // 8]
    zoom = cv2.resize(midden, None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
    cv2.imshow("Zoom", zoom)

    resultaat = gefilterd.copy()
    tekst = f"{FILTERS[slider('Filter')]}, kernel {oneven(slider('Kernel'))}"
    cv2.putText(resultaat, tekst, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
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
