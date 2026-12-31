from engine import Predicat, Regula


def get_reguli_paralelism():
    # Teorema 1: Paralelismul dreptelor în plan/spațiu (relație de echivalență).
    return [
        Regula(
            "P1_Simetrie",
            [Predicat("Paralel", ("?x", "?y"))],
            Predicat("Paralel", ("?y", "?x")),
            "Simetria paralelismului: dacă x ∥ y, atunci y ∥ x."
        ),
        Regula(
            "P2_Tranzitivitate",
            [
                Predicat("Paralel", ("?x", "?y")),
                Predicat("Paralel", ("?y", "?z"))
            ],
            Predicat("Paralel", ("?x", "?z")),
            "Tranzitivitatea paralelismului: dacă x ∥ y și y ∥ z, atunci x ∥ z."
        ),
    ]


def get_reguli_divizibilitate():
    # Teorema 2: Antisimetria ciclului de divizibilitate => dacă a | b, b | c și c | a, atunci toate numerele sunt egale.
    return [
        Regula(
            "D1_Tranzitivitate",
            [
                Predicat("Divide", ("?x", "?y")),
                Predicat("Divide", ("?y", "?z"))
            ],
            Predicat("Divide", ("?x", "?z")),
            "Tranzitivitatea divizibilității: dacă x | y și y | z, atunci x | z."
        ),
        Regula(
            "D2_Antisimetrie",
            [
                Predicat("Divide", ("?x", "?y")),
                Predicat("Divide", ("?y", "?x"))
            ],
            Predicat("Egal", ("?x", "?y")),
            "Antisimetria în N*: dacă x | y și y | x, atunci x = y."
        ),
        Regula(
            "D3_Egal_Simetrie",
            [Predicat("Egal", ("?x", "?y"))],
            Predicat("Egal", ("?y", "?x")),
            "Simetria egalității: dacă x = y, atunci y = x."
        ),
        Regula(
            "D4_Egal_Tranzitiv",
            [
                Predicat("Egal", ("?x", "?y")),
                Predicat("Egal", ("?y", "?z"))
            ],
            Predicat("Egal", ("?x", "?z")),
            "Tranzitivitatea egalității: dacă x = y și y = z, atunci x = z."
        ),
    ]


def get_reguli_retea():
    """Reguli pentru asistentul interactiv de depanare a rețelei."""
    return [
        Regula(
            "R1",
            [Predicat("StatusPlacaRetea", ("?pc", "Inactiva"))],
            Predicat("Diagnostic", ("?pc", "PlacaReteaDezactivata")),
            "Placa de rețea este dezactivată sau driverul nu funcționează."
        ),
        Regula(
            "R2",
            [
                Predicat("StatusPlacaRetea", ("?pc", "Activa")),
                Predicat("IP_Local", ("?pc", "APIPA_169.254"))
            ],
            Predicat("Diagnostic", ("?pc", "EroareDHCP_Sau_APIPA")),
            "Dispozitivul nu a primit un IP valid de la router (DHCP) și și-a auto-alocat o adresă 169.254.x.x."
        ),
        Regula(
            "R3",
            [
                Predicat("StatusPlacaRetea", ("?pc", "Activa")),
                Predicat("IP_Local", ("?pc", "Valid")),
                Predicat("PingEsuat", ("?pc", "Router"))
             ],
            Predicat("Diagnostic", ("?pc", "ProblemaLocalaWiFiCablu")),
            "Nu există conectivitate până la router (cablu deconectat, semnal Wi-Fi slab sau router blocat)."
        ),
        Regula(
            "R4",
            [
                Predicat("PingReusit", ("?pc", "Router")),
                Predicat("PingEsuat", ("?pc", "8.8.8.8"))
            ],
            Predicat("Diagnostic", ("?pc", "ProblemaISP_Sau_WAN")),
            "Routerul răspunde, dar traficul extern IP nu trece (problemă la furnizorul ISP sau cablu WAN)."
        ),
        Regula(
            "R5",
            [
                Predicat("PingReusit", ("?pc", "Router")),
                Predicat("PingReusit", ("?pc", "8.8.8.8"))
            ],
            Predicat("ConexiuneIP", ("?pc", "Functionala")),
            "Nivelul IP extern este funcțional."
        ),
    ]


SOLUTII_RETEA = {
    "PlacaReteaDezactivata": (
        "1. Deschideți Setări Rețea / Device Manager.\n"
        "2. Activați placa de rețea (Enable).\n"
        "3. Actualizați driverul dacă apare cu semnul exclamării."
    ),
    "EroareDHCP_Sau_APIPA": (
        "1. Rulați în Command Prompt: ipconfig /release urmat de ipconfig /renew.\n"
        "2. Verificați dacă serverul DHCP este activ în setările routerului.\n"
        "3. Restartați routerul."
    ),
    "ProblemaLocalaWiFiCablu": (
        "1. Verificați cablul Ethernet sau reconectați-vă la rețeaua Wi-Fi.\n"
        "2. Restartați routerul (scoateți din priză 30 sec).\n"
        "3. Apropiați-vă de router dacă sunteți pe Wi-Fi."
    ),
    "ProblemaISP_Sau_WAN": (
        "1. Verificați LED-ul WAN/Internet de pe router.\n"
        "2. Verificați cablul care intră în router de la furnizor.\n"
        "3. Contactați furnizorul de internet (ISP)."
    ),
}

