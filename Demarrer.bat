@echo off
title AR Dessin
cd /d "%~dp0"

rem --- Certificat HTTPS local : cree automatiquement s'il manque (ex. apres un git clone)
if exist cert.pem if exist key.pem goto serveur
set "OSSL=openssl"
where openssl >nul 2>nul
if errorlevel 1 set "OSSL=%ProgramFiles%\Git\usr\bin\openssl.exe"
set MSYS_NO_PATHCONV=1
echo Creation du certificat HTTPS local...
"%OSSL%" req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem -days 3650 -subj "/CN=AR Dessin local" >nul 2>nul
if exist cert.pem goto serveur
echo.
echo  Impossible de creer le certificat : OpenSSL est introuvable.
echo  Installez Git pour Windows (https://git-scm.com), il contient OpenSSL,
echo  puis relancez ce fichier.
echo.
goto fin

:serveur
where py >nul 2>nul
if %errorlevel%==0 ( py -3 serveur.py & goto fin )
where python >nul 2>nul
if %errorlevel%==0 ( python serveur.py & goto fin )
where node >nul 2>nul
if %errorlevel%==0 ( node serveur.js & goto fin )

echo.
echo  Ni Python ni Node.js n'ont ete trouves sur ce PC.
echo  Installez Python (https://www.python.org) ou Node.js (https://nodejs.org)
echo  puis relancez ce fichier.
echo.

:fin
pause
