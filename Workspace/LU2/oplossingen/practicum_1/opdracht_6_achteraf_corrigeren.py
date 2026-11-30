"""
Uitwerking practicum 1, opdracht 6: achteraf corrigeren (extra)
---------------------------------------------------------------
Werkt zonder camera op een opgeslagen opname. Toont naast elkaar:
origineel, gamma-correctie (slider) en histogram-egalisatie.

Gebruik: python opdracht_6_achteraf_corrigeren.py opname_000_exp1000.png
Toets q = stoppen.
"""
import sys
import cv2
import numpy as np

VENSTER = "Origineel | Gamma | Egalisatie"


def niets(waarde):
    pass


def gamma_correctie(grijs, gamma):
    """Pas gamma toe met een opzoektabel (LUT) van 256 waarden."""
    tabel = np.array([((i / 255.0) ** (1.0 / gamma)) * 255 for i in range(256)], dtype=np.uint8)
    return cv2.LUT(grijs, tabel)


def main():
    bestand = sys.argv[1] if len(sys.argv) > 1 else "opname_000.png"
    beeld = cv2.imread(bestand)
    if beeld is None:
        print(f"Kan {bestand} niet lezen.")
        return
    grijs = cv2.cvtColor(beeld, cv2.COLOR_BGR2GRAY)

    cv2.namedWindow(VENSTER)
    cv2.createTrackbar("Gamma x10", VENSTER, 20, 50, niets)   # 2.0 = lichter maken

    while True:
        gamma = max(cv2.getTrackbarPos("Gamma x10", VENSTER), 1) / 10.0
        gecorrigeerd = gamma_correctie(grijs, gamma)
        geegaliseerd = cv2.equalizeHist(grijs)
        cv2.imshow(VENSTER, np.hstack([grijs, gecorrigeerd, geegaliseerd]))
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
