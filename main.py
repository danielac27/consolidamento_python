import random
import funzioni

print("Benvenuto al consolidamento delle basi di Python!")

while True:
    print("\n1. Calcolatore di sconti")
    print("2. Gioco del numero segreto")
    print("3. Analizzatore di testo")
    print("4. Esci")

    scelta = input("\nInserisci il numero dell'esercitazione che vuoi controllare: ").strip()

    if scelta == "1":
        funzioni.calcolatore_sconti()

    elif scelta == "2":
        funzioni.gioco_numero_segreto()

    elif scelta == "3":
        funzioni.analizzatore_testo()

    elif scelta == "4":
        print("Grazie per il test! Alla prossima!")
        break

    else:
        print("\nComando non riconosciuto; riprovare.\n")