"""
Uitwerking practicum 4, opdracht 4: millimeters
----------------------------------------------
Kalibreert met een munt van 2 euro (25,75 mm): de meest ronde contour.
Daarna staat bij elk ander voorwerp de lengte in millimeters.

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


def binair_beeld(beeld):
    """Backlight: voorwerpen zijn donker, dus inverteren zodat ze wit worden."""
    grijs = cv2.GaussianBlur(cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    _, binair = cv2.threshold(grijs, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return binair


def tekst(img, t, plek, kleur=(0, 0, 255), schaal=0.5):
    cv2.putText(img, t, plek, cv2.FONT_HERSHEY_SIMPLEX, schaal, kleur, 1)

def kenmerken(contouren, hierarchy, i):
    """Verhouding lengte/breedte, rondheid en of er een gat in zit."""
    c = contouren[i]
    (_, _), (w, h), _ = cv2.minAreaRect(c)
    verhouding = max(w, h) / max(min(w, h), 1)
    oppervlakte = cv2.contourArea(c)
    omtrek = cv2.arcLength(c, True)
    rondheid = 4 * np.pi * oppervlakte / max(omtrek ** 2, 1)
    heeft_gat = hierarchy[0][i][2] != -1      # er is een kind-contour (een gat)
    return verhouding, rondheid, heeft_gat


def herken(verhouding, rondheid, heeft_gat):
    """Eenvoudige regels; pas de grenzen aan op jouw voorwerpen."""
    if heeft_gat:
        return "sleutel"
    if rondheid > 0.80 and verhouding < 1.2:
        return "munt"
    if verhouding > 6:
        return "pen"
    if verhouding > 2:
        return "batterij"
    return "?"

MUNT_MM = 25.75


def maak_sliders():
    cv2.createTrackbar("Min oppervlakte", RESULTAAT, 200, 5000, niets)


def verwerk(beeld):
    contouren, hierarchy = cv2.findContours(binair_beeld(beeld), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    resultaat = beeld.copy()
    if hierarchy is None:
        return resultaat

    voorwerpen = [i for i, c in enumerate(contouren)
                  if hierarchy[0][i][3] == -1 and cv2.contourArea(c) >= slider("Min oppervlakte")]
    if not voorwerpen:
        return resultaat

    # De munt is het meest ronde voorwerp
    munt = max(voorwerpen, key=lambda i: kenmerken(contouren, hierarchy, i)[1])
    (mx, my), straal = cv2.minEnclosingCircle(contouren[munt])
    mm_per_pixel = MUNT_MM / (2 * straal)
    cv2.circle(resultaat, (int(mx), int(my)), int(straal), (255, 0, 0), 2)
    tekst(resultaat, f"{mm_per_pixel:.3f} mm/pixel", (10, 30), schaal=0.8)

    for i in voorwerpen:
        if i == munt:
            continue
        rechthoek = cv2.minAreaRect(contouren[i])
        lengte_mm = max(rechthoek[1]) * mm_per_pixel
        hoeken = np.int32(cv2.boxPoints(rechthoek))
        cv2.drawContours(resultaat, [hoeken], -1, (0, 255, 0), 2)
        naam = herken(*kenmerken(contouren, hierarchy, i))
        x, y = hoeken.min(axis=0)
        tekst(resultaat, f"{naam}: {lengte_mm:.1f} mm", (int(x), int(y) - 5), schaal=0.6)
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
