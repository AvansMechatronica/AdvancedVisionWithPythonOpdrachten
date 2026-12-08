"""
Practicum template LU2 Machine Vision
-------------------------------------
Kopieer dit bestand aan het begin van elk practicum, bijvoorbeeld naar
practicum_2.py. Schrijf je eigen code alleen op de plaatsen met TODO:

- maak_sliders(): je eigen sliders voor dit practicum
- verwerk(beeld): je beeldbewerking; geef het resultaat terug

Trigger, zoals in een machine vision-systeem in de fabriek:
het venster "Camera" toont altijd het live beeld. De analyse (verwerk)
start pas als er een trigger komt. Hier is de trigger de toets t.
Het getriggerde beeld blijft staan, zodat je met je sliders rustig
kunt zoeken naar de beste instelling. Druk opnieuw op t voor een nieuw beeld.

Bediening (klik eerst op een van de vensters):
- sliders ExposureTime en Gain in het venster "Camera"
- toets t: trigger, analyseer het huidige camerabeeld
- toets l: live, analyseer elk beeld (nog een keer l: terug naar trigger)
- toets s: sla het geanalyseerde beeld en het resultaat op als PNG
- toets q: stoppen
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
    """TODO: maak hier de sliders die je in dit practicum nodig hebt."""
    # Voorbeeld: cv2.createTrackbar("Drempel", RESULTAAT, 128, 255, niets)
    pass


def verwerk(beeld):
    """TODO: schrijf hier je beeldbewerking en geef het resultaat terug.

    beeld is een NumPy-array in BGR (hoogte x breedte x 3, uint8).
    """
    # Voorbeeld: drempel = slider("Drempel")
    resultaat = beeld.copy()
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
