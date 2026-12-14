import random

# SCELTA 1
def calcolatore_sconti():
    print("\n== CALCOLATORE DI SCONTI ==")
    prezzo_originale = float(input("Inserisci il prezzo originale del prodotto: "))
    percentuale_sconto = float(input("Inserisci la percentuale di sconto: "))
    if percentuale_sconto > 50:
        print("Attenzione: sconto molto alto!")
    prezzo_scontato = round (prezzo_originale * (1 - percentuale_sconto / 100), 1)
    print("\nIl costo del prodotto, se scontato del " + str(percentuale_sconto) + "%, corrisponde a €" + str(prezzo_scontato) + ".\n")
    return

# SCELTA 2
def gioco_numero_segreto():
    print("\n== IL NUMERO SEGRETO ==")
    numero_segreto = random.randint(1, 20)
    print("Ho appena pensato ad un numero tra 1 e 20. Prova a indovinarlo!")
    numero_tentativi = 0
    while True:
        tentativo_raw = input("Inserisci il tuo tentativo: ").strip()

        try:
            tentativo = int(tentativo_raw)
        except ValueError:
            print("Ho pensato ad un numero tra 1 e 20!!\n(Il tentativo non è valido)\n")
            continue

        if tentativo not in range (1, 21):
            print("Ho pensato ad un numero tra 1 e 20!!\n(Il tentativo non è valido)\n")
            continue

        numero_tentativi += 1

        if tentativo > numero_segreto:
            print("\nIl mio numero è più basso! Riprova.\n")
        elif tentativo < numero_segreto:
            print("\nIl mio numero è più alto! Riprova.\n")
        elif tentativo == numero_segreto:
            print("\nComplimenti, hai indovinato!\nCi hai impiegato " + str(numero_tentativi) + " tentativi.\n")

            restart = False
            while True:
                restart_check = str(input('Vuoi giocare ancora? (Rispondi con "si" o "no")\n')).strip().lower()
                if restart_check == "si":
                    numero_segreto = random.randint(1, 20)
                    numero_tentativi = 0
                    print("Ho pensato di nuovo a un numero tra 1 e 20!")
                    restart == True
                    break
                elif restart_check == "no":
                    return
                else:
                    print ("Risposta non valida.\n")

                if restart:
                    continue


def analizzatore_testo():
    print("\n== ANALIZZATORE DI TESTO ==")
    while True:
        frase = input("Inserisci una frase (oppure premi 'enter' per uscire): ").strip().lower()

        if frase == "":
            break

        vocali = ['a', 'e', 'i', 'o', 'u']
        conto_vocali = 0
        conto_a = 0

        for carattere in frase:
            if carattere in vocali:
                conto_vocali += 1

        for lettera_a in frase:
            if lettera_a in vocali[0]:
                conto_a += 1

        # CONTROLLO NUMERO VOCALI (SE VOCALI = 1, DIRà 'VOCALE', AL SINGOLARE)
        if conto_vocali == 1:
            vocale_sinplu = "sola vocale"
        else:
            vocale_sinplu = "vocali"

        if conto_a == 1:
            a_sinplu = "sola lettera"
        else:
            a_sinplu = "lettere"

        frase_al_contrario = frase[::-1]

        frase_divisa = frase.split()
        numero_parole = len(frase_divisa)

        # CONTROLLO NUMERO PAROLE (SE PAROLE NELLA FRASE = 1, DIRà 'PAROLA', AL SINGOLARE)
        if numero_parole == 1:
            parole_sinplu = "sola parola"
        else:
            parole_sinplu = "parole"


        print("\nLa tua frase è composta da " + str(conto_vocali) + " " + vocale_sinplu + ";\ncontiene " + str(conto_a) + " " + a_sinplu + " 'a';")
        print("è composta da " + str(numero_parole) + " " + parole_sinplu + ";")
        print('se scritta al contrario verrà fuori: "' + frase_al_contrario + '".')