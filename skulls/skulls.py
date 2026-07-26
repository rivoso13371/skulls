import subprocess

from tools_vulne import nmap
from tools_vulne import sqlmap
from tools_vulne import nikto

from colorama import Fore

print(Fore.RED+'''                                                
                         88                   88 88            
                         88                   88 88            
                         88                   88 88            
               ,adPPYba, 88   ,d8 88       88 88 88 ,adPPYba,  
               I8[    "" 88 ,a8"  88       88 88 88 I8[    ""  
                `"Y8ba,  8888[    88       88 88 88  `"Y8ba,   
               aa    ]8I 88`"Yba, "8a,   ,a88 88 88 aa    ]8I  
               `"YbbdP"' 88   `Y8a `"YbbdP'Y8 88 88 `"YbbdP"'  


            |1|:reconocimiento  |2|:vulnerabilidades |3|:explotacion
    
    ''')


categoria = input("que vas a hacer?:")

if categoria == "1":
    
    print('''
                                   88                   88 88            
                         88                   88 88            
                         88                   88 88            
               ,adPPYba, 88   ,d8 88       88 88 88 ,adPPYba,  
               I8[    "" 88 ,a8"  88       88 88 88 I8[    ""  
                `"Y8ba,  8888[    88       88 88 88  `"Y8ba,   
               aa    ]8I 88`"Yba, "8a,   ,a88 88 88 aa    ]8I  
               `"YbbdP"' 88   `Y8a `"YbbdP'Y8 88 88 `"YbbdP"'  
          
                
                |1|:nmap  
                ''')
    
    herramienta = input("que herramienta?:")

    if herramienta == "1":
        nmap()
        
    if herramienta == "2":
        nikto()
        
if categoria == "2":
    
    print('''
                                   88                   88 88            
                         88                   88 88            
                         88                   88 88            
               ,adPPYba, 88   ,d8 88       88 88 88 ,adPPYba,  
               I8[    "" 88 ,a8"  88       88 88 88 I8[    ""  
                `"Y8ba,  8888[    88       88 88 88  `"Y8ba,   
               aa    ]8I 88`"Yba, "8a,   ,a88 88 88 aa    ]8I  
               `"YbbdP"' 88   `Y8a `"YbbdP'Y8 88 88 `"YbbdP"'  
          
                
                |1|:nikto   
                ''')
    herramienta = input("que herramienta?:")


        
if categoria == "1":
    
    print('''
                                   88                   88 88            
                         88                   88 88            
                         88                   88 88            
               ,adPPYba, 88   ,d8 88       88 88 88 ,adPPYba,  
               I8[    "" 88 ,a8"  88       88 88 88 I8[    ""  
                `"Y8ba,  8888[    88       88 88 88  `"Y8ba,   
               aa    ]8I 88`"Yba, "8a,   ,a88 88 88 aa    ]8I  
               `"YbbdP"' 88   `Y8a `"YbbdP'Y8 88 88 `"YbbdP"'  
          
                
                |1|:slqmap  
                ''')
    herramienta = input("que herramienta?:")

    if herramienta == "1":
        sqlmap()