**Cas 1 : Première installation d'un serveur Ubuntu**



sudo apt update



➡️ Télécharge la liste des dernières versions des paquets disponibles.



Ensuite :



sudo apt upgrade



➡️ Installe les nouvelles versions des paquets déjà présents.



Puis : 



sudo apt install git





sudo apt install python3





git clone https://github.com/Merytxell/TaskRank





python3 main.py





**Cas 2 : Le serveur existe déjà**



git pull

python3 main.py

Et si un logiciel manque ?



python3 --version

git --version



Si Git répond :



command not found





sudo apt install git



sudo apt update



sudo apt upgrade



sudo apt install git



sudo apt install python3



git clone https://github.com/Merytxell/TaskRank.git



cd TaskRank



python3 main.py



**Mise à jour du projet**

**Depuis Windows**

git add .

git commit -m "Description"

git push



**Puis sous Linux :**



git pull

python3 main.py

Depuis Linux

git add .

git commit -m "Description"

git push



**Puis sous Windows :**



git pull

