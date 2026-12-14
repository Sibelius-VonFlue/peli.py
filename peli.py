import random

# ==============================
# PELIN PERUSTIEDOT
# ==============================

pelaajan_hp = 350
voitot = 0

inventaario = []
inventaario_kaytossa = False

ase = ""
min_vahinko = 0
max_vahinko = 0
torjunta = 0

pelaajan_hyokkayksia = 1
vihollisen_hyokkayksia = 1

# Pelaajan maksimi HP
maksimi_hp = 350


# ==============================
# VIHOLLISTEN OMINAISUUDET
# ==============================

viholliset = {

    "Iso ilkeä örkki": {
        "hp": 80,
        "vahinko": 2
    },

    "Vahtimestari varjo": {
        "hp": 100,
        "vahinko": 3
    },

    "Kuolonkuristaja": {
        "hp": 120,
        "vahinko": 4
    },

    "Henkiin herännyt pingispöytä": {
        "hp": 150,
        "vahinko": 5
    },

    "Apulaisrehtori kalma": {
        "hp": 180,
        "vahinko": 5
    },

    "Rehtori Tuonela": {
        "hp": 220,
        "vahinko": 5
    }
}


# ==============================
# PELAAJAN NIMI
# ==============================

print("\n================================")
print("       VIIMEINEN KOULUPÄIVÄ")
print("================================")

pelaajan_nimi = input("\nAnna nimimerkkisi: ")

print("\nTervetuloa peliin,", pelaajan_nimi + "!")


# ==============================
# ASEEN VALITSEMINEN
# ==============================

def valitse_ase():

    global ase
    global min_vahinko
    global max_vahinko
    global torjunta
    global pelaajan_hyokkayksia
    global vihollisen_hyokkayksia

    print("\n================================")
    print("VALITSE ASEESI SEIKKAILUA VARTEN")
    print("================================")

    print("\n1. Kääntöveitsi ja kilpi")
    print("   Vahinko: 7-10")
    print("   Hyökkäät kaksi kertaa nopeammin kuin vihollinen.")
    print("   Torjut yhden vihollisen aiheuttaman vahinkopisteen.")

    print("\n2. Taikasauva")
    print("   Vahinko: 10-12")
    print("   Sama hyökkäysnopeus kuin vihollisella.")

    print("\n3. Jousipyssy")
    print("   Vahinko: 13-18")
    print("   Vihollinen hyökkää kaksi kertaa yhtä omaa hyökkäystäsi kohden.")

    while True:

        valinta = input("\nValitse aseesi (1-3): ")

        # SALAINEN KEHITTÄJÄN KOMENTO

        if valinta == "IAMGOD":

            ase = "Kehittäjän työkalu"
            min_vahinko = 9999
            max_vahinko = 9999
            torjunta = 0
            pelaajan_hyokkayksia = 1
            vihollisen_hyokkayksia = 1

            print("\nSalainen kehittäjän työkalu aktivoitu!")

            break

        elif valinta == "1":

            ase = "Kääntöveitsi ja kilpi"
            min_vahinko = 7
            max_vahinko = 10
            torjunta = 1
            pelaajan_hyokkayksia = 2
            vihollisen_hyokkayksia = 1

            break

        elif valinta == "2":

            ase = "Taikasauva"
            min_vahinko = 10
            max_vahinko = 12
            torjunta = 0
            pelaajan_hyokkayksia = 1
            vihollisen_hyokkayksia = 1

            break

        elif valinta == "3":

            ase = "Jousipyssy"
            min_vahinko = 13
            max_vahinko = 18
            torjunta = 0
            pelaajan_hyokkayksia = 1
            vihollisen_hyokkayksia = 2

            break

        else:

            print("Virheellinen valinta! Yritä uudelleen.")

    print("\nValitsit aseeksi:", ase)


# ==============================
# INVENTAARION NÄYTTÄMINEN
# ==============================

def nayta_inventaario():

    if not inventaario_kaytossa:
        return

    print("\n--- INVENTAARIO ---")

    if len(inventaario) == 0:

        print("Inventaario on tyhjä.")

    else:

        for esine in inventaario:
            print("-", esine)


# ==============================
# ESINEEN LISÄÄMINEN
# ==============================

def lisaa_esine(esine):

    inventaario.append(esine)

    print("\nLöysit esineen:", esine)
    print("Esine on lisätty inventaarioosi!")


# ==============================
# TARINAN VALINNAT
# ==============================

def tarina_valinta(kysymys, vaihtoehto1, vaihtoehto2):

    print("\n" + kysymys)
    print("1.", vaihtoehto1)
    print("2.", vaihtoehto2)

    while True:

        valinta = input("Valitse 1 tai 2: ")

        if valinta == "1" or valinta == "2":
            return valinta

        else:
            print("Valitse joko 1 tai 2!")


# ==============================
# ESINEEN KÄYTTÄMINEN
# ==============================

def kayta_esinetta(kilpi_aktiivinen):

    global pelaajan_hp

    nayta_inventaario()

    print("\nMitä haluat käyttää?")
    print("1. Taikajuoma")
    print("2. Suojakilpi")
    print("3. Peruuta")

    valinta = input("Valitse: ")

    if valinta == "1":

        if "Taikajuoma" in inventaario:

            if pelaajan_hp >= maksimi_hp:

                print("Sinulla on jo täydet elämäpisteet!")

            else:

                pelaajan_hp = min(
                    pelaajan_hp + 20,
                    maksimi_hp
                )

                inventaario.remove("Taikajuoma")

                print("Käytit taikajuoman!")
                print("HP palautui. Nykyinen HP:", pelaajan_hp)

        else:

            print("Sinulla ei ole yhtäkään taikajuomaa!")

    elif valinta == "2":

        if "Suojakilpi" in inventaario:

            print("Aktivoidaan suojakilpi!")
            print("Se torjuu kokonaan vihollisen seuraavan iskun.")

            inventaario.remove("Suojakilpi")
            kilpi_aktiivinen = True

        else:

            print("Sinulla ei ole suojakilpeä!")

    elif valinta == "3":

        print("Jatketaan taistelua.")

    else:

        print("Virheellinen valinta.")

    return kilpi_aktiivinen


# ==============================
# TAISTELUFUNKTIO
# ==============================

def taistelu(vihollinen, vaikeus):

    global pelaajan_hp

    kilpi_aktiivinen = False
    pelaajan_hyokkays_laskuri = 0

    # Haetaan vihollisen ominaisuudet

    vihollisen_hp = viholliset[vihollinen]["hp"]
    vihollisen_vahinko = viholliset[vihollinen]["vahinko"]

    # Toisella kierroksella vihollisten HP kasvaa

    if vaikeus == 2:

        vihollisen_hp = int(vihollisen_hp * 1.25)

    # Vihollisten vahinko kaksinkertaistuu

    vihollisen_vahinko = vihollisen_vahinko * 2

    # Toisella kierroksella vahinko kasvaa vielä yhdellä

    if vaikeus == 2:

        vihollisen_vahinko += 1

    print("\n================================")
    print("TAISTELU ALKAA!")
    print("================================")

    print("\nVihollinen:", vihollinen)
    print("Vihollisen HP:", vihollisen_hp)
    print("Vihollisen vahinko:", vihollisen_vahinko)
    print("Käytössäsi oleva ase:", ase)

    while pelaajan_hp > 0 and vihollisen_hp > 0:

        print("\n----------------------")
        print("Pelaajan HP:", pelaajan_hp)
        print(vihollinen, "HP:", vihollisen_hp)
        print("Ase:", ase)
        print("----------------------")

        nayta_inventaario()

        print("\n1. Hyökkää")

        if inventaario_kaytossa:
            print("2. Käytä esinettä")

        valinta = input("\nValitse toiminto: ")

        if valinta == "2" and inventaario_kaytossa:

            if "Taikajuoma" in inventaario or \
               "Suojakilpi" in inventaario:

                kilpi_aktiivinen = kayta_esinetta(kilpi_aktiivinen)

            else:

                print("Sinulla ei ole käytettäviä esineitä.")

            continue

        elif valinta != "1":

            print("Virheellinen valinta!")
            continue

        # ==============================
        # PELAAJAN HYÖKKÄYS
        # ==============================

        if ase == "Kehittäjän työkalu":

            vahinko = vihollisen_hp

        else:

            vahinko = random.randint(min_vahinko, max_vahinko)

        print("\nHyökkäät aseella:", ase)
        print("Teit vahinkoa:", vahinko)

        vihollisen_hp -= vahinko

        if vihollisen_hp < 0:
            vihollisen_hp = 0

        print(vihollinen, "HP jäljellä:", vihollisen_hp)

        pelaajan_hyokkays_laskuri += 1

        # ==============================
        # VIHOLLISEN HYÖKKÄYS
        # ==============================

        if vihollisen_hp > 0 and \
           pelaajan_hyokkays_laskuri >= pelaajan_hyokkayksia:

            pelaajan_hyokkays_laskuri = 0

            for i in range(vihollisen_hyokkayksia):

                if pelaajan_hp <= 0 or vihollisen_hp <= 0:
                    break

                print("\n" + vihollinen + " hyökkää!")

                # Pingispöydän oma hyökkäysteksti

                if vihollinen == "Henkiin herännyt pingispöytä":

                    print("PING!")
                    print("Pingispöytä ampuu pingispalloja sinua kohti!")

                # Suojakilpi estää seuraavan hyökkäyksen

                if kilpi_aktiivinen:

                    print("Suojakilpi esti vihollisen hyökkäyksen!")
                    kilpi_aktiivinen = False

                else:

                    pelaajaan_osuva_vahinko = max(
                        0, vihollisen_vahinko - torjunta
                    )

                    print("Vihollinen teki vahinkoa:", vihollisen_vahinko)

                    if torjunta > 0:

                        print("Kääntöveitsi ja kilpi torjuivat 1 vahinkopisteen!")

                    pelaajan_hp -= pelaajaan_osuva_vahinko

                    print("Sinulle tuli vahinkoa:", pelaajaan_osuva_vahinko)

                    # ==============================
                    # REHTORIN ERIKOISHYÖKKÄYS
                    # ==============================

                    if vihollinen == "Rehtori Tuonela":

                        if random.randint(1, 3) == 1:

                            print("\nREHTORI KÄYTTÄÄ ERIKOISHYÖKKÄYSTÄÄN!")
                            print("Saat jälki-istuntoa!")
                            print("Joudut istumaan jälki-istunnossa!")

                            pelaajan_hp -= 5

                            print("Jälki-istunto vei 5 HP:tä!")

                if pelaajan_hp < 0:
                    pelaajan_hp = 0

                print("Pelaajan HP jäljellä:", pelaajan_hp)

    # ==============================
    # TAISTELUN LOPPUTULOS
    # ==============================

    if pelaajan_hp <= 0:

        print("\nHävisit taistelun!")
        return False

    else:

        print("\nVoitit vihollisen:", vihollinen)

        pelaajan_hp = maksimi_hp

        print("Elämäpisteet palautuivat täysiksi!")

        return True


# ==============================
# PELIKIERROS
# ==============================

def pelaa_kierros(vaikeus):

    global voitot
    global pelaajan_hp

    onnistui = True

    if vaikeus == 1:

        print("\n================================")
        print("ENSIMMÄINEN PELIKIERROS")
        print("Vaikeustaso: Normaali")
        print("================================")

    else:

        print("\n================================")
        print("TOINEN PELIKIERROS")
        print("Vaikeustaso: Vaikea")
        print("================================")

    print("\nOlet koululainen ja olet menossa tavalliselle koulupäivälle.")
    print("Koulussa on kuitenkin tapahtunut jotain erittäin outoa.")
    print("Paha rehtori on ottanut koko koulun hallintaansa.")

    print("\nTehtäväsi on päästä luokkahuoneeseen ja pysäyttää rehtorin pahat aikeet.")

    input("\nPaina ENTER jatkaaksesi...")

    # ==============================
    # VAIHE 1: KOULUN PÄÄOVI
    # ==============================

    print("\n================================")
    print("KOULUN PÄÄOVI")
    print("================================")

    print("\nSaavut koulun pääovelle.")
    print("Oven edessä ärjyy suuri örkki.")
    print("Se ei päästä sinua sisälle kouluun. Sinun on päihitettävä örkki päästäksesi sisälle!")

    onnistui = taistelu(
        "Iso ilkeä örkki",
        vaikeus
    )

    if onnistui:

        voitot += 1

        print("\nVoitit Örkin ja se kaatuu maahan.")
        print("Pääset sisälle kouluun.")

        input("\nPaina ENTER jatkaaksesi...")

    # ==============================
    # VAIHE 2: KOULUN KÄYTÄVÄ
    # ==============================

    if onnistui:

        print("\n================================")
        print("KOULUN KÄYTÄVÄ")
        print("================================")

        print("\nKävelet koulun käytävää pitkin.")
        print("Vastaan tulee mustaan kaapuun pukeutunut vahtimestari.")
        print("Hänen silmänsä hohtavat oudosti punaista ja hänen suunsa vaahtoaa.")
        print("Rehtori on ottanut hänet mielenhallintaansa ja ohjaa hänet hyökkäämään kimppuusi!")

        onnistui = taistelu(
            "Vahtimestari varjo",
            vaikeus
        )

        if onnistui:

            voitot += 1

            print("\nVahtimestari puotaa polvillensa ja purskahtaa itkuun. Hän on viimein vapaa rehtorin hallinnasta!")
            print("Hän kertoo, että rehtori piileskelee koulun ylimmässä kerroksessa ja ainoa reitti sinne kulkee viemärin kautta.")

            input("\nPaina ENTER jatkaaksesi...")

    # ==============================
    # VAIHE 3: KOULUN VIEMÄRI
    # ==============================

    if onnistui:

        print("\n================================")
        print("KOULUN VIEMÄRI")
        print("================================")

        print("\nKäytävän päässä huomaat avoimen luukun, joka johtaa viemäreihin.")
        print("Päätät laskeutua viemäriin päästäksesi eteenpäin.")
        print("Viemärissä on todella pimeää ja yrität varoa mihin astut.")
        print("Yhtäkkiä kuulet liikettä edessäpäin...")
        print("Nostat katseesi ja viemärin päässä sinua odottaa valtava käärme!")

        onnistui = taistelu(
            "Kuolonkuristaja",
            vaikeus
        )

        if onnistui:

            voitot += 1

            print("\nKuolonkuristaja luikertelee pois.")
            print("Pääset takaisin koulun käytävälle.")

            input("\nPaina ENTER jatkaaksesi...")

    # ==============================
    # VAIHE 4: AULA
    # ==============================

    if onnistui:

        print("\n================================")
        print("AULA")
        print("================================")

        print("\nSaavut aulaan.")
        print("Huomaat, että pingispöytä liikkuu itsestään.")
        print("Yhtäkkiä se nousee pystyyn ja hyökkää kimppuusi!")

        onnistui = taistelu(
            "Henkiin herännyt pingispöytä",
            vaikeus
        )

        if onnistui:

            voitot += 1

            print("\nPingispöytä kaatuu takaisin maahan.")
            print("Aula on nyt turvallinen.")

            input("\nPaina ENTER jatkaaksesi...")

    # ==============================
    # VAIHE 5: APULAISREHTORIN HUONE
    # ==============================

    if onnistui:

        print("\n================================")
        print("APULAISREHTORIN HUONE")
        print("================================")

        print("\nSaavut apulaisrehtorin huoneeseen.")
        print("Apulaisrehtori seisoo keskellä huonetta ja katsoo sinua vihaisella ilmeellä.")
        print("Rehtori on ottanut hänetkin hallintaansa!")

        onnistui = taistelu(
            "Apulaisrehtori kalma",
            vaikeus
        )

        if onnistui:

            voitot += 1

            print("\nApulaisrehtori vapautuu rehtorin mielenhallinnasta.")
            print("Hän kertoo, että rehtori Tuonela odottaa sinua luokkahuoneessa.")

            input("\nPaina ENTER jatkaaksesi...")

    # ==============================
    # VAIHE 6: LOPPUVASTUS
    # ==============================

    if onnistui:

        print("\n================================")
        print("LUOKKAHUONE")
        print("================================")

        print("\nAstut luokkahuoneeseen.")
        print("Rehtori Tuonela seisoo opettajan pöydän takana.")

        print("\nREHTORI:")
        print("Et pysty pysäyttämään suunnitelmiani ja pääsemään takaisin normaalin koulupäivän viettoon!")
        print("Minä hallitsen tätä koulua!")

        print("\nOn aika ratkaista kaikki lopullisesti ja pysäyttää Tuonelan pahat suunnitelmat.")

        onnistui = taistelu(
            "Rehtori Tuonela",
            vaikeus
        )

        if onnistui:

            voitot += 1

            print("\nRehtori Tuonela on kukistettu.")
            print("Saatte palauttaa tehtävänne myöhässä.")
            print("PITÄKÄÄ HUOLI, ETTÄ EHDITTE PALAUTTAA LOPUT TEHTÄVÄT")

            input("\nPaina ENTER jatkaaksesi...")

    return onnistui


# ==============================
# PELIN ALOITUS
# ==============================

valitse_ase()

# Ensimmäinen pelikierros

onnistui = pelaa_kierros(1)


# ==============================
# ENSIMMÄISEN KIERROKSEN PALKINTO
# ==============================

if onnistui:

    print("\n================================")
    print("ENSIMMÄINEN PELIKIERROS VOITETTU!")
    print("================================")

    print("\nOlet pelastanut koko koulun.")
    print("Mutta rehtori Tuonela ei ole vielä luovuttanut...")

    print("\nSaat palkinnon rohkeudestasi.")

    inventaario_kaytossa = True

    lisaa_esine("Taikajuoma")
    lisaa_esine("Suojakilpi")

    print("\nInventaario on nyt avattu!")

    nayta_inventaario()

    input("\nPaina ENTER aloittaaksesi seuraavan kierroksen...")

    # ==============================
    # TOINEN PELIKIERROS
    # ==============================

    print("\n================================")
    print("REHTORI ISKEE TAKAISIN")
    print("================================")

    print("\nKoulu ei olekaan vielä turvassa niin kuin luulit.")
    print("Rehtori Tuonela on palannut entistä vahvempana.")
    print("Myös viholliset ovat nyt vahvempia.")
    print("Nyt tarvitset kaikki oppimasi taidot ja esineet.")

    input("\nPaina ENTER jatkaaksesi...")

    pelaajan_hp = maksimi_hp

    onnistui = pelaa_kierros(2)


# ==============================
# PELIN LOPPUTULOS
# ==============================

print("\n================================")
print("PELI PÄÄTTYI")
print("================================")

if onnistui:

    print("\nONNEKSI OLKOON,", pelaajan_nimi + "!")
    print("Pelastit koulun pahalta rehtori Tuonelalta!")

else:

    print("\nSEIKKAILUSI ON PÄÄTTYNYT.")
    print("Paha rehtori jäi hallitsemaan koulua.")

print("\nVoitit yhteensä", voitot, "vihollista.")

if inventaario_kaytossa:
    nayta_inventaario()

print("\nKiitos pelaamisesta!")