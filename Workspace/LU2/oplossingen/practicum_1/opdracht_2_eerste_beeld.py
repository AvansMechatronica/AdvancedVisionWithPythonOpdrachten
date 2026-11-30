"""
Uitwerking practicum 1, opdracht 2: eerste eigen script
-------------------------------------------------------
Opent de camera, print de bereiken van de features, stelt binning en
ExposureTime in, haalt één beeld op, toont en bewaart het, en sluit af.
"""
from DahengAvansLibrary.dahengCameraLibrary import dahengCamera
import cv2


def main():
    # 1. Camera openen en controleren
    camera = dahengCamera(1)
    if not camera.isOpen():
        print("Geen camera gevonden of kan camera niet openen.")
        return

    # 2. Bereik en huidige waarde van de features printen
    for naam in ["ExposureTime", "Gain", "BinningHorizontal", "BinningVertical"]:
        feature = getattr(camera, naam)
        print(f"{naam}: bereik {feature.get_range()}, huidige waarde {feature.get()}")

    # 3. Binning en ExposureTime instellen, binnen het bereik
    binning = min(2, camera.BinningHorizontal.get_range()["max"])
    camera.BinningHorizontal.set(binning)
    camera.BinningVertical.set(binning)

    exp = camera.ExposureTime.get_range()
    belichting = min(max(10000.0, exp["min"]), exp["max"])   # 10 ms, als dat kan
    camera.ExposureTime.set(float(belichting))
    print(f"Ingesteld: binning {binning}, ExposureTime {camera.ExposureTime.get()}")

    # 4. Stream starten en één beeld ophalen
    camera.startStream()
    beeld = camera.grab_frame()
    camera.stopStream()

    if beeld is None:
        print("Geen beeld ontvangen.")
        camera.close()
        return

    # Het beeld is een NumPy-array: hoogte x breedte x 3 (BGR), uint8
    print("shape:", beeld.shape, "dtype:", beeld.dtype)

    # 5. Tonen, opslaan en netjes afsluiten
    cv2.imwrite("eerste_beeld.png", beeld)
    print("Opgeslagen als eerste_beeld.png. Druk op een toets in het venster om te stoppen.")
    cv2.imshow("Eerste beeld", beeld)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    camera.close()


if __name__ == "__main__":
    main()
