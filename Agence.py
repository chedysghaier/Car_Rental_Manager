from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidgetItem
from pickle import load,dump
from numpy import array

nph = "voiture.dat"

f = open (nph ,"ab")
f.close()


voiture = dict ( ident = str , marque = str , nb = int)

#module qui permet de vérifier l'identifant 
def verif(ch) :
    return len(ch) == 4 and "A"<=ch[0]<="Z" and ch[1:].isdecimal()

def Ajouter():
    idd= w.idd.text()
    mar= w.comb.currentText()
    
    
    if not(verif(idd) ):
        QMessageBox.critical(w,"erreur","id incorrecte")
    elif (existe(idd,nph) ):
        QMessageBox.critical(w,"erreur","id existe")
    else:
        e=dict(voiture)
        e['ident']=idd
        e['marque']=mar
        e['nb']=0
        f = open (nph ,"ab")
        dump(e,f)
        f.close()
        QMessageBox.critical(w,"erreur","bien ajoute")
    
      
        


#module qui permet de vérifier si un identifiant ch est déjà existant dans le fichier
def existe (ch , nph ) :
    test = False
    fin = False
    f = open (nph ,"rb")
    while not(fin) and not(test):
        try :
            e=load(f)
            if e['ident']==ch:
                test=True
        except:
            fin=True
    f.close()   
    return test 
        
def Modifier():
    n = taille (nph)
    idd= w.idd.text()
    nb=w.nb.text()
    
    if not(existe(idd,nph)) :
        QMessageBox.critical(w,"erreur","id inexistant")
    elif not(verif(idd) ):
        QMessageBox.critical(w,"erreur","id incorrecte") 
    elif (not(nb.isdecimal()) or int(nb)<0 ) :
        QMessageBox.critica(w,"erreur","nb jour >=0 ")
    else:
        t= array([dict(voiture)]*n)
        f=open(nph,"rb")
        for i in range (n):
            t[i]=load(f)
            if t[i]['ident']==idd:
                t[i]['nb']=int(nb)
        
        f.close()
        
        
        f=open(nph,"wb")
        for i in range (n):
            dump(t[i],f)
        f.close()
        QMessageBox.critical(w,"BRAVO","modification effectue ")
            
        
        
#module qui permet de determiner le nombre d'éléments dans le fichier                
def taille (nph ) :
    n=0
    fin = False
    f = open (nph ,"rb")
    while not(fin) :
        try :
            e=load(f)
            n=n+1
        except:
            fin=True
    f.close() 
    return n 

def Afficher():
    w.list.clear()
    n = taille (nph)
    """Affichage du fichier dans la liste widget """
    """ à compléter"""
    f=open(nph,"rb")
    for i in range(n):
        e=load(f)
        w.list.addItem(e['ident']+" : "+e['marque']+" : "+str(e['nb']))
    f.close()
    


    """Remplissage d'un tableau par le nombre de voiture par marque """
    enr = dict (mar = str , nb=int)
    t = array ([dict (enr )] * 5)
    
    f = open (nph , "rb")
    nb = 0   
    fin = False
    while not fin:
        try:
            e = load(f)
            p = position (e["marque"] ,t,nb)
            if p == -1 :
                t[nb] = dict (enr)
                t[nb]["mar"]=e["marque"]
                t[nb]["nb"]=1
                nb = nb+1
            else :
                t[p]["nb"]=t[p]["nb"] +1
        except :
            fin = True
    f.close()
    
    """Affichage du tableau t dans la table widget """
    
    
    w.tab.setRowCount(0)
    for i in range (nb) :
        w.tab.insertRow(i)
        w.tab.setItem(i,0,QTableWidgetItem(t[i]['mar']))
        w.tab.setItem(i,1,QTableWidgetItem(str(t[i]['nb'])))
        
    f.close()
    
    
#fonction qui permet de retourner l'indice de la marque m dans t s'il existe sinon retourne -1
def position (m , t, nb) :
    ts=-1
    i=0
    while i<nb and ts==-1 :
        if t[i]['mar']==m: ts=i
        else:i=i+1
    return ts        
            
def disponible():
    w.list.clear()
    n = taille (nph)
    
    f=open(nph,"rb")
    for i in range(n):
        e=load(f)
        if e['nb']==0:
            w.list.addItem(e['ident']+" : "+e['marque']+" : "+str(e['nb']))
    f.close()
    
    
    
app = QApplication([])
w = loadUi ("Interface.ui")
w.show()
w.bt1.clicked.connect (Ajouter)
w.bt2.clicked.connect (Modifier)
w.bt3.clicked.connect (Afficher)
w.bt4.clicked.connect (disponible)
app.exec_()
