
#!/usr/bin/env python
# -*- coding: utf-8 -*-

# #Bibliotecas
import os
from time import sleep
from libs.Android import android
from libs.Linux import injection

def main():
# Menu
     while True:
          os.system("clear")
          print(
        """
 __  __    _    _        _    ____ ____  
|  \/  |  / \  | |      / \  | __ ) ___| 
| |\/| | / _ \ | |     / _ \ |  _ \___ \ 
| |  | |/ ___ \| |___ / ___ \| |_) |__) |
|_|  |_/_/   \_\_____/_/   \_\____/____/ 

[01] - linux 
[02] - Android
[99] - Sair
""")
          try:
               cmd = input("➡️  ")
               if cmd == "1":
                    injection.debinjection()
               elif cmd == "2":
                    android.apkinjection()
               elif cmd == "99":
                    print("Saindo...")
                    break
               else:
                    print("[!] - Opção Inválida")
                    sleep(1)
                    continue
          except KeyboardInterrupt:
               os.system('clear')
               print("[!] - Programa Interrompido Pelo Usuario...")
               print("[!] - Saindo...")
               break

if __name__ == "__main__":
    main()