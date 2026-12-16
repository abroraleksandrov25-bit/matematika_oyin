import random
from fractions import Fraction

OPERATORLAR = ["+", "-", "*", "/"]
JAMI_SAVOL = 10


def son_tanla():
    honalar = random.choice([2, 3])
    boshi = 10 ** (honalar - 1)
    oxiri = 10 ** honalar - 1
    return random.randint(boshi, oxiri)


def boluvchilar(n):
    natija = []
    for d in range(10, 1000):
        if d != n and n % d == 0:
            natija.append(d)
    return natija


def hisobla(sonlar, amallar):
    matn = "Fraction(%d)" % sonlar[0]
    for i, amal in enumerate(amallar):
        matn += " %s Fraction(%d)" % (amal, sonlar[i + 1])
    return eval(matn, {"Fraction": Fraction})


def savol_yarat():
    while True:
        amallar = [random.choice(OPERATORLAR) for _ in range(2)]
        sonlar = [son_tanla() for _ in range(3)]
        yaroqli = True
        for i, amal in enumerate(amallar):
            if amal == "/":
                variantlar = boluvchilar(sonlar[i])
                if not variantlar:
                    yaroqli = False
                    break
                sonlar[i + 1] = random.choice(variantlar)
        if not yaroqli:
            continue
        natija = hisobla(sonlar, amallar)
        if natija.denominator != 1:
            continue
        if abs(natija) > 1000000:
            continue
        matn = "%d %s %d %s %d" % (
            sonlar[0], amallar[0], sonlar[1], amallar[1], sonlar[2]
        )
        return matn, int(natija)


def javob_ol():
    while True:
        kiritilgan = input("Javobingiz: ").strip()
        try:
            return int(kiritilgan)
        except ValueError:
            print("Iltimos, butun son kiriting.")


def oyin():
    print("=" * 40)
    print("      MATEMATIKA O'YINI")
    print("=" * 40)
    print("3 ta sondan iborat misolni yeching.")
    print("Sonlar 2 yoki 3 honali, amallar: + - * /")
    print("Amallar tartibi odatdagidek (* va / oldin).")
    print("Chiqish uchun Ctrl+C bosing.\n")

    ball = 0
    for raqam in range(1, JAMI_SAVOL + 1):
        matn, togri = savol_yarat()
        print("Savol %d/%d:  %s = ?" % (raqam, JAMI_SAVOL, matn))
        javob = javob_ol()
        if javob == togri:
            ball += 1
            print("To'g'ri!\n")
        else:
            print("Xato. To'g'ri javob: %d\n" % togri)

    print("=" * 40)
    print("Natija: %d / %d" % (ball, JAMI_SAVOL))
    foiz = ball * 100 // JAMI_SAVOL
    if foiz == 100:
        print("Ajoyib! Hammasi to'g'ri!")
    elif foiz >= 70:
        print("Yaxshi natija!")
    elif foiz >= 40:
        print("Fikr qiling, yana urinib ko'ring.")
    else:
        print("Mashq qilishda davom eting!")
    print("=" * 40)


def asosiy():
    try:
        while True:
            oyin()
            yana = input("Yana o'ynaysizmi? (ha/yo'q): ").strip().lower()
            if yana not in ("ha", "h", "yes", "y"):
                print("Xayr!")
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print("\nXayr!")


if __name__ == "__main__":
    asosiy()