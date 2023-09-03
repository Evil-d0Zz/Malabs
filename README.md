 # Malabs - O Laboratorio de Malwares

Esta é uma ferramenta que pode gerar malware tanto para Linux quanto para Android. É uma ferramenta poderosa que pode ser usada para criar malware indetectável que pode contornar a maioria das medidas de segurança.

### Como usar

Para usar esta ferramenta, você precisará ter o Python 3 instalado em seu sistema. Depois de instalar o Python 3, você pode clonar este repositório e instalar as dependências necessárias executando os seguintes comandos:

```
git clone https://github.com/Evil-d0Zz/Malabs.git
cd Malabs
pip install -r requirements.txt
```

Depois de instalar as dependências necessárias, você pode executar a ferramenta executando o seguinte comando:

```
python main.py
```

A ferramenta apresentará um menu de opções. Você pode optar por gerar malware para Linux ou Android.


### Gerando malware para Linux

Para gerar malware para Linux, você precisará selecionar a opção 1 no menu. Em seguida, você será solicitado a inserir as seguintes informações:

* O endereço IP da máquina que você deseja infectar
* O número da porta que você deseja usar
* A arquitetura da máquina de destino (x86 ou x64)
* A carga útil que você deseja usar

Depois de inserir essas informações, a ferramenta irá gerar um arquivo ELF malicioso que você pode usar para infectar a máquina alvo.
### Gerando malware para Android

Para gerar malware para Android, você precisará selecionar a opção 2 no menu. Em seguida, você será solicitado a inserir as seguintes informações:

* O endereço IP da máquina que você deseja infectar
* O número da porta que você deseja usar
* O nome do arquivo APK que você deseja criar

Depois de inserir essas informações, a ferramenta irá gerar um arquivo APK malicioso que você pode usar para infectar o dispositivo alvo.

### Isenção de responsabilidade

Esta ferramenta é apenas para fins educacionais. Não use esta ferramenta para criar malware que possa prejudicar outras pessoas.

### Contribuindo

Se você gostaria de contribuir com este projeto, sinta-se à vontade para fazer um fork do repositório e enviar uma solicitação pull.

### Licença

Este projeto está licenciado sob a licença do MIT.
