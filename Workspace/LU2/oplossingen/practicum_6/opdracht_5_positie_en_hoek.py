"""
Uitwerking practicum 6, opdracht 5: positie en hoek
--------------------------------------------------
Vindt het grootste voorwerp via Canny en contouren, benadert het met 4
hoekpunten en toont de positie en de draaihoek.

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
    cv2.createTrackbar("Benadering %", RESULTAAT, 2, 10, niets)


def verwerk(beeld):
    randen = cv2.dilate(canny(beeld), np.ones((3, 3), np.uint8), iterations=2)
    contouren, _ = cv2.findContours(randen, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    resultaat = beeld.copy()
    if not contouren:
        return resultaat

    grootste = max(contouren, key=cv2.contourArea)
    epsilon = max(slider("Benadering %"), 1) / 100.0 * cv2.arcLength(grootste, True)
    hoekpunten = cv2.approxPolyDP(grootste, epsilon, True)

    rechthoek = cv2.minAreaRect(grootste)
    (cx, cy), (w, h), hoek = rechthoek
    if w < h:                      # zo is de hoek altijd die van de lange zijde
        hoek -= 90
    if hoek <= -90:                # houd de hoek tussen -90 en 90 graden
        hoek += 180
    elif hoek > 90:
        hoek -= 180
    rechthoek_punten = np.int32(cv2.boxPoints(rechthoek))

    kleur = (0, 255, 0) if len(hoekpunten) == 4 else (0, 0, 255)
    cv2.drawContours(resultaat, [rechthoek_punten], -1, (255, 0, 0), 2)
    cv2.drawContours(resultaat, [hoekpunten], -1, kleur, 2)
    cv2.circle(resultaat, (int(cx), int(cy)), 5, (0, 0, 255), -1)
    cv2.putText(resultaat, f"Hoek: {hoek:.1f} graden, hoekpunten: {len(hoekpunten)}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    cv2.putText(resultaat, f"Positie: ({cx:.0f}, {cy:.0f})", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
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
