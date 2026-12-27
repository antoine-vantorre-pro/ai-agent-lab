Le graph decrit le deroulement du travail, le checkpointer sauvegarde l'etat de ce travail

exemple de graph:
Question de l’utilisateur
        ↓
[retrouver le contexte utile]
        ↓
[réponse du Prof]
        ↓
[vérifier la réponse et les sources]
        ↓
Réponse affichée


Les "Noeuds" sont les fonctions enregistrées dans le graph. Elles peuvent appeler un modele, lire des données, verifier une reponse ou transformer l'etat

Langchain sert a categoriser les differentes informations qu'on envoit au chatBot:
    Instruction systeme
    Question
    Passage
    thread_id

Dans le projet, on veut simuler une conversation entre un agent Prof et un agent eleve, on peut faire cela avec une seule instance du chatBot, mais en lui fournissant via lanchain l'information thread_id pour que langgraph puisse faire un arbre de l'historique des question et des contextes fournis aux agents. c est comme ca que fonctionnenet la persistance des modeles de maniere generale? je voudrais faire un projet qui colle au reel

