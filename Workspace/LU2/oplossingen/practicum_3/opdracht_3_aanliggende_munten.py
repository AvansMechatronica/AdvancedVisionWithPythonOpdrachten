"""
Uitwerking practicum 3, opdracht 3: aanliggende munten
-----------------------------------------------------
Munten die elkaar raken scheiden met watershed (zoals in het notebook
Segmentation Watershed). Elke munt krijgt een eigen kleur; de
waterscheidingslijnen zijn rood. Slider Voorgrond: welk deel van de
maximale afstand telt als 'zeker munt'.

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


KLEUREN = np.random.default_rng(1).integers(50, 255, size=(256, 3)).tolist()


def maak_sliders():
    cv2.createTrackbar("Voorgrond %", RESULTAAT, 50, 95, niets)


def verwerk(beeld):
    # 1. Binair beeld met Otsu. De munten moeten wit zijn: is meer dan de
    #    helft van het beeld wit, dan is de achtergrond wit en keren we om.
    grijs = cv2.GaussianBlur(cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    _, binair = cv2.threshold(grijs, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    if np.count_nonzero(binair) > binair.size // 2:
        binair = cv2.bitwise_not(binair)

    # 2. Ruis weg en zeker-achtergrond
    kernel = np.ones((3, 3), np.uint8)
    schoon = cv2.morphologyEx(binair, cv2.MORPH_OPEN, kernel, iterations=2)
    zeker_achtergrond = cv2.dilate(schoon, kernel, iterations=3)

    # 3. Zeker-voorgrond via de distance transform
    afstand = cv2.distanceTransform(schoon, cv2.DIST_L2, 5)
    factor = max(slider("Voorgrond %"), 5) / 100.0
    _, zeker_voorgrond = cv2.threshold(afstand, factor * afstand.max(), 255, 0)
    zeker_voorgrond = np.uint8(zeker_voorgrond)

    # 4. Onbekend gebied en markers
    onbekend = cv2.subtract(zeker_achtergrond, zeker_voorgrond)
    aantal, markers = cv2.connectedComponents(zeker_voorgrond)
    markers = markers + 1
    markers[onbekend == 255] = 0

    # 5. Watershed
    markers = cv2.watershed(beeld, markers)

    resultaat = beeld.copy()
    for label in range(2, aantal + 1):
        resultaat[markers == label] = KLEUREN[label % 256]
    resultaat[markers == -1] = (0, 0, 255)
    cv2.putText(resultaat, f"Munten: {aantal - 1}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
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
