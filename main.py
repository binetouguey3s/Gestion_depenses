#Lien GitHub du projet : https://github.com/binetouguey3s/Gestion_depenses


#Liste de stockage des depenses
depenses = []

#  1: Fonction  pour ajouter une depense
def ajout_depense():
	print(" ")
	print("----Ajouter une depense:")
	print(" ")
	try:
		montant = float(input("Montant:"))
		categorie = input("Categorie:")
		description = input("Description:")

		#dictionnaire  depenses
		nouvelle_depense = {
			"montant":montant,
			"categorie":categorie,
			"description":description
		}

		#Ajouter a la liste
		depenses.append(nouvelle_depense)
		print(" ")
		print("Dépense bien ajoutée!")
		print(" ")
	except ValueError:
		print("Le montant doit etre un nombre")
#fin ajout depense		

# 2: Afficher toutes les depenses
def toutes_depenses():
	print(" ")
	print(":::Liste des depenses:::")
	print(" ")

	if len(depenses) == 0:
		print("Pas de depenses")
		return()

	#depenses avec leur numero   
	for i in range(len(depenses)):
		dep = depenses[i]
		print(f"{i+1}. {dep['description']}")
		print(f"Categorie: {dep['categorie']}")
		print(f"Montant: {dep['montant']}FCFA")
		print(" ")


# 3: calcul total des depenses
def total_depense():
	print(" ")
	print(":::Total des depenses:::")
	print(" ")

	total = 0
	for dep in depenses:
		total = total + dep["montant"]
	print(f"Le total des depenses est de: {total} FCFA")
	print(" ")
#fin calcul total des depenses

# 4: affichons les depenses par categorie    
def affiche_dep_cat():
	print(" ")
	print(":::Categorie:::")

	categorie = input("Donner la catégorie: ")

	categorie_dep = []
	for dep in depenses:
		if dep["categorie"].lower() == categorie.lower():
			categorie_dep.append(dep)

	#resultat
	if len(categorie_dep) == 0:
		print(f"Pas de depense trouvée {categorie}")
	else:
		print(f"On a {categorie}")
		for dep in categorie_dep:
			print(f"avec comme description: {dep['description']} et comme montant: {dep['montant']} FCFA")
		 

#affichons le menu

def affiche_menu():

	print("::::::Gestion des depenses::::::")
	print("1:Ajouter une depense")
	print("2:la liste de toutes les dépenses")
	print("3:Calculer le total des dépenses")
	print("4:afficher les dépenses par categorie")
	print("5:Quitter")
	print()

#fonction principale

def main():

	while True:
		affiche_menu()

		choix = input("Choisir entre 1 à 5:")

		if choix == "1":
			ajout_depense()
		elif choix == "2":
			toutes_depenses()
		elif choix == "3":
			total_depense()
		elif choix == "4":
			affiche_dep_cat()
		elif choix == "5":
			print("Merci à bientot!")
			break
		else:
			print(" ")
			print("Choix invalide, donner un choix entre 1 et 5:")
			print(" ")
main()