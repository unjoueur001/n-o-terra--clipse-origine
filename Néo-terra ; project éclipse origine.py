def neo_terra_lab():
    # Initialisation des variables
    jours = 0
    stress = 0
    reputation = 0
    virus_contenu = False
    nom = input("Nom du scientifique : ")

    # Boucle principale du jeu
    while jours < 5 and not virus_contenu:
        jours += 1
        print(f"\n=== JOUR {jours} ===")
        print(f"Stress : {stress}/100")
        print(f"Réputation : {reputation}")

        # Actions possibles
        print("\n1. Verrouiller les portes")
        print("2. Continuer la recherche")
        print("3. Combattre les rebelles")
        print("4. Parler aux collègues")
        print("5. Explorer le laboratoire")

        choix = input("Que faire ? (1/2/3/4/5) ")

        # Actions basées sur le choix du joueur
        if choix == "1":
            print("🔒 Portes verrouillées ! Sécurité renforcée.")
            stress += 5
        elif choix == "2":
            # Utiliser un nombre fixe pour simuler le hasard
            if jours % 2 == 0:
                print("🧪 Progrès dans la recherche !")
                reputation += 10
            else:
                print("⚠️ Échec... Le virus mute.")
            stress += 10
        elif choix == "3":
            # Utiliser un nombre fixe pour simuler le hasard
            if jours % 3 == 0:
                print("💥 Rebelles repoussés !")
                reputation += 15
            else:
                print("🩸 Perte de personnel...")
            stress += 15
        elif choix == "4":
            print("💬 Discussion avec les collègues. Moral boosté !")
            stress -= 10
            if stress < 0:
                stress = 0
        elif choix == "5":
            print("🔍 Exploration du laboratoire. Vous trouvez des ressources utiles.")
            reputation += 5
        else:
            print("❌ Choix invalide.")
            continue

        # Mise à jour du stress
        if stress > 80:
            print("😨 Trop de stress ! Erreurs critiques...")
            break

        # Événement aléatoire
        if jours % 4 == 0:
            print("\n🚨 ALERTE : Le virus s’étend !")

        # Quête secondaire
        if jours == 2:
            print("\n📝 Quête secondaire : Trouver des médicaments pour un collègue malade.")
            print("1. Accepter la quête")
            print("2. Refuser")
            choix_quete = input("Que faire ? (1/2) ")
            if choix_quete == "1":
                print("💊 Vous trouvez des médicaments et gagnez de la réputation.")
                reputation += 20
            else:
                print("😞 Votre collègue est déçu.")

    # Conditions de fin
    if virus_contenu or reputation >= 100:
        print("\n🌟 Bravo ! Vous avez contenu le virus et sauvé le monde.")
    elif reputation <= -50:
        print("\n💀 FIN : Vous avez échoué et le virus s'est échappé.")
    else:
        print("\n🏆 FIN : Vous avez fait de votre mieux, mais le virus a gagné.")

# Appel de la fonction pour démarrer le jeu
neo_terra_lab()


