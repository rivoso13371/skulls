import subprocess

def nmap():
    print('''
               ███╗   ██╗███╗   ███╗ █████╗ ██████╗
               ████╗  ██║████╗ ████║██╔══██╗██╔══██╗
               ██╔██╗ ██║██╔████╔██║███████║██████╔╝
               ██║╚██╗██║██║╚██╔╝██║██╔══██║██╔═══╝
               ██║ ╚████║██║ ╚═╝ ██║██║  ██║██║
               ╚═╝  ╚═══╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝
            
        |1|:escaneo normal  |2|:detectar versiones

        |3|:detectar sistema operativo |4|:escaneo agresivo

        |5|:todos los puertos   |6|:escaneo rapido y completo

        |7|:escaneo ninja  |8|:escaneo hasta con dispositivos


    ''')

    escojer = input("escoja el tipo de escaneo:")
    
    objetivo = input("ingrese el objetivo:")


    if escojer == "1":
        subprocess.run(f"sudo nmap {objetivo}", shell=True)

    if escojer == "2":
       subprocess.run(f"sudo nmap -sV {objetivo}", shell=True)
    
    if escojer == "3":
        subprocess.run(f"sudo nmap -O {objetivo}", shell=True)
    
    if escojer == "4":
        subprocess.run(f"sudo nmap -A {objetivo}", shell=True)
    
    if escojer == "5":
        subprocess.run(f"sudo nmap -p- {objetivo}", shell=True)
    
    if escojer == "6":
        subprocess.run(f"sudo nmap -p- -sS -sC -sV --min-rate 5000 -n -vvv -Pn {objetivo}", shell=True)
    
    if escojer == "7":
        subprocess.run(f"sudo nmap -sS -Pn -D RND:10 --spoof-mac apple -T2 {objetivo}", shell=True)
    
    if escojer == "8":
        subprocess.run(f"nmap -sn -oA reporte_red {objetivo}")
        
def sqlmap():
    print('''
               ███████╗ ██████╗ ██╗     ███╗   ███╗ █████╗ ██████╗
               ██╔════╝██╔═══██╗██║     ████╗ ████║██╔══██╗██╔══██╗
               ███████╗██║   ██║██║     ██╔████╔██║███████║██████╔╝
               ╚════██║██║▄▄ ██║██║     ██║╚██╔╝██║██╔══██║██╔═══╝
               ███████║╚██████╔╝███████╗██║ ╚═╝ ██║██║  ██║██║
               ╚══════╝ ╚══▀▀═╝ ╚══════╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝
          
        |1|:inyeccion de prueba  |2|:lista database

        |3|:tablas  |4|:columnas  |5|:todos los datos rapido

        |6|:despues de explotacion  |7|:WAF bypass   
          ''')
    
    escoja = input("escoje la accion:")
    
    URL = input("ingrese el objetivo")
    
    if escoja == "1":
        subprocess.run(f"sqlmap -u {URL} --banner", shell=True)
    
    if escoja == "2":
        subprocess.run(f"sqlmap -u {URL} --dbs", shell=True)

    if escoja == "3":
        bd = input("base de datos:")
        subprocess.run(f"sqlmap -u {URL} -D {bd} --tables ", shell=True)
        
    if escoja == "4":
        bd = input("base de datos:")
        columna = input("nombre de la columna:")
        subprocess.run(f"sqlmap -u {URL} -D {bd} -T {columna} --columns", shell=True) 
    
    if escoja == "5":
        bd = input("base de datos:")
        columna = input("nombre de la columna:")
        subprocess.run(f"sqlmap -u {URL} -D {bd} -T {columna} --dump --threads=10 --batch", shell=True)
        
    if escoja == "6":
        subprocess.run(f"sqlmap -u {URL} --os-shell")
        
    if escoja == "7":
        user = input("ingrese usuario:")
        contrasena = input("ingrese el pass:")
        subprocess.run(f"sqlmap -u {URL} --data={user}&{contrasena} -p {user} --dbs --random-agent --tamper=space2comment,charencode --force-ssl", shell=True)
        
def nikto():
    
    print(f''' 
               ███╗   ██╗██╗██╗  ██╗████████╗ ██████╗
               ████╗  ██║██║██║ ██╔╝╚══██╔══╝██╔═══██╗
               ██╔██╗ ██║██║█████╔╝    ██║   ██║   ██║
               ██║╚██╗██║██║██╔═██╗    ██║   ██║   ██║
               ██║ ╚████║██║██║  ██╗   ██║   ╚██████╔╝
               ╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝
        |1|:escaneo basico  |2|:escaneo con puertos especificos
    
        |3|:escaneo forzando HTTPS/SSH  |4|:escaneo multiple (archivo)
    
        |5|:guardar un escaneo  |6|:guardar escaneo en HTML
    
        |7|:evasion de plugins  |8|:mutaciones
    ''')
     
    escoja = input("escoja la accion:")
    objetivo = input("ingrese el objetivo:")
    
    if escoja == "1":
        subprocess.run(f"nikto -h {objetivo}", shell=True)
        
    if escoja == "2":
        puerto = input("que puerto/s")
        subprocess.run(f'''nikto -h {objetivo} -p {puerto}''', shell=True)
        
    if escoja == "3":
        subprocess.run(f"nikto -h {objetivo} -ssl", shell=True)
        
    if escoja == "4":
        archivo = input("ruta del archivo:")
        subprocess.run (f"nikto -h {archivo}", shell=True)
        
    if escoja == "5":
        subprocess.run(f"nikto -h {objetivo} -o reporte.txt", shell=True)
        
    if escoja == "6":
        subprocess.run(f"nikto -h {objetivo} -o reporte.html -Format htm", shell=True)
        
    if escoja == "7":
        print('''0 (File Upload): Busca scripts o formularios mal configurados que permitan la subida de archivos al servidor
              
        1 (Interesting File / Seen in logs): Busca archivos interesantes, logs expuestos, archivos de configuración o restos que suelen aparecer en registros del sistema
        
        2 (Misconfiguration / Default File): Rastrea archivos por defecto (como las páginas de bienvenida de Apache, IIS, Tomcat) y errores comunes de configuración
        
        3 (Information Disclosure): Busca fugas de información (versiones internas expuestas, rutas del sistema, correos, etc.)
        
        4 (Injection): Ataques de inyección del lado del cliente como Cross-Site Scripting (XSS), inyección de scripts o HTML
        
        5 (Remote File Retrieval - Inside Web Root): Intenta descargar o leer archivos que están dentro del directorio raíz del servidor web (código fuente expuesto)
        
        6 (Denial of Service): Busca vulnerabilidades que podrían causar una denegación de servicio en el servidor web (¡Úsalo con cuidado! puede tirar el servicio)
        
        7 (Remote File Retrieval - Server Wide): Intenta leer archivos confidenciales de todo el sistema fuera del directorio web (como un Local File Inclusion o LFI apuntando al archivo /etc/passwd)
        
        8 (Command Execution / Remote Shell): Busca vulnerabilidades que permitan la ejecución remota de comandos en el sistema operativo subyacente
        
        9 (SQL Injection): Busca fallos de inyección SQL en los parámetros de la URL o formularios
        
        
        a (Authentication Bypass): Intenta encontrar formas de saltarse el login o acceder a zonas restringidas sin credenciales
        b (Software Identification): Enfocado puramente en identificar con exactitud el software y las versiones que corren detrás de la web
        c (Remote Source Inclusion): Busca vulnerabilidades de inclusión remota de archivos (RFI)''')
        Tuning = input('''
                       
                       
                       escoje un tuning''')
        subprocess.run(f"nikto -h {objetivo} -Tuning {Tuning}", shell=True)

    if escoja == "8":
        print('''-mutate 1 (Ataque total a directorios):
        Prueba todos los nombres de archivos que vienen en la base de datos de Nikto dentro de todos los directorios raíz e internos que logre detectar en el sitio. (Ojo: genera muchísimo tráfico y ruido)

        -mutate 2 (Aivinar archivos de contraseñas y backups):
        Busca archivos con nombres y extensiones comunes que suelen contener información sensible o respaldos de bases de datos (por ejemplo: config.bak, database.sql, backup.tar.gz, password.txt).

        -mutate 3 (Enumeración de usuarios en Apache):
        Intenta descubrir nombres de usuario válidos en servidores Apache mediante el módulo mod_userdir (haciendo peticiones a rutas como [http://ejemplo.com/~root/](http://ejemplo.com/~root/), [http://ejemplo.com/~admin/](http://ejemplo.com/~admin/), etc.)

        -mutate 4 (Enumeración de usuarios en IIS):
        Similar al anterior, pero optimizado para servidores Microsoft IIS (mod_auth_ntlm o directorios de usuario típicos de Windows)

        -mutate 5 (Fuerza bruta a subdirectorios):
        Intenta adivinar nombres de subdirectorios comunes dentro del sitio web usando el diccionario interno de Nikto (como /admin/, /dev/, /test/, /secret/).

        -mutate 6 (Fuerza bruta con nombres de archivos extendidos):
        Utiliza un diccionario más agresivo de nombres de archivos comunes para intentar forzar la ruta raíz del servidor web.''')
    
        mutacion = input("que mutacion?")
        subprocess.run(f"nikto -h {objetivo} -mutate {mutacion}", shell=True)