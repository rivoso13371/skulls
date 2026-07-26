import subprocess

from tools_vulne import nmap
from tools_vulne import sqlmap
from tools_vulne import nikto
from colorama import Fore

with open('skull.txt', 'r') as f:
    contenido = f.read()


print(Fore.RED+contenido)

print(Fore.RED+'''                                                
              
              |1|:reconocimiento  |2|:vulnerabilidades |3|:explotacion
    
    ''')


categoria = input("que vas a hacer?:")

if categoria == "1":
    print(contenido)
    print('''  
          
               |1|:nmap  
                ''')
    
    herramienta = input("que herramienta?:")

    if herramienta == "1":
        nmap()
        
    if herramienta == "2":
        nikto()
        
if categoria == "2":
    print(Fore.RED+contenido)
    print('''
                
                |1|:nikto   
                ''')
    herramienta = input("que herramienta?:")


        
if categoria == "1":
    print(Fore.RED+contenido)   
    print('''

                |1|:slqmap  
                ''')
    herramienta = input("que herramienta?:")

    if herramienta == "1":
        sqlmap()
