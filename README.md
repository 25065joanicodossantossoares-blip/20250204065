# 20250204065

# PROJETU PERSONAL PORTFOLIO WEBSITE

 1. Introdusaun

Projetu Personal Portfolio Website mak website ida ne'ebé dezenvolve atu aprezenta perfil pessoal, istória edukasaun, kapasidade, esperiénsia no projetu sira ne'ebé dezenvolve ona. Projetu ida-ne'e uza framework Django ho linguajen programasaun Python, HTML, CSS no Bootstrap.

Objetivu husi projetu ne'e mak atu hatudu koñesimentu no abilidade iha área Informátika, liuliu iha dezenvolvimentu website no programasaun.

 2. Preparasaun Ambiente Dezenvolvimentu

Molok hahú dezenvolve projetu, prepara uluk programa sira hanesan:

- Python
- Visual Studio Code
- Django
- Git no GitHub

Programa sira-ne'e importante atu ajuda prosesu dezenvolvimentu website.

3. Kria Pasta Projetu

Primeiru, kria pasta ida ho naran `portfolio_project` atu rai ficheiru hotu-hotu ne'ebé iha ligasaun ho projetu.

```bash
mkdir portfolio_project
cd portfolio_project
```

 4. Kria Ambiente Virtual

Kria ambiente virtual atu organiza biblioteca no dependénsia sira ne'ebé projetu presiza.

```bash
python -m venv venv
```

Ativa ambiente virtual iha Windows PowerShell:

```powershell
\venv\Scripts\Activate
```

 5. Instala Django

Depois ambiente virtual ativa ona, instala Django ho komandu:

```bash
pip install django
```

Verifika versaun Django:

```bash
python -m django --version
```

 6. Kria Projetu Django

Depois instala Django, kria projetu prinsipal ho komandu:

```bash
django-admin startproject my_portfolio .
```

Komandu ida-ne'e sei kria estrutura inisiál projetu Django.

 7. Kria Aplicasaun Portfolio

Kria aplikasaun ida ho naran `portfolio` iha laran projetu Django.

```bash
python manage.py startapp portfolio
```

Aplicasaun ida-ne'e mak fatin atu dezenvolve funsaun no kontiudu website Portfolio.

8. Konfigurasaun Projetu

Depois kria aplikasaun, hatama `portfolio` iha `INSTALLED_APPS` iha ficheiru `settings.py`.

Depois ne'e, halo konfigurasaun ba templates, ficheiru estátiku hanesan CSS, JavaScript no imajen sira.

 9. Kria no Konfigura Database

Kria modelu sira ne'ebé presiza atu rai informasaun kona-ba perfil pessoal, edukasaun, kapasidade no projetu.

Depois hala'o komandu migrasaun:

```bash
python manage.py makemigrations
python manage.py migrate
```

Komandu sira-ne'e ajuda kria no atualiza estrutura database.

 10. Dezenvolve Website Portfolio

Iha etapa ida-ne'e, dezenvolve interface website ho HTML, CSS no Bootstrap, no uza Django atu jere kontiudu.

Website iha pájina prinsipál sira hanesan:

- **Home:** Hatudu introdusaun kona-ba an rasik.
- **About Me:** Hatudu informasaun no deskrisaun pessoal.
- **Education:** Hatudu istória edukasaun.
- **Skills:** Hatudu kapasidade no abilidade.
- **Projects:** Hatudu projetu sira ne'ebé dezenvolve ona.
- **Contact:** Hatudu informasaun kontaktu.

 11. Hala'o Projetu Django

Depois prosesu dezenvolvimentu no konfigurasaun hotu remata, hala'o servidor Django ho komandu:

```bash
python manage.py runserver
```

Depois loke Browser no hakerek enderesu:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

12. Rezultadu Final

Depois prosesu dezenvolvimentu remata, Personal Portfolio Website bele mosu iha Browser. Website ne'e aprezenta perfil pessoal, edukasaun, kapasidade, projetu no informasaun kontaktu.

Projetu ne'e mos sai hanesan meiu ida atu hatudu koñesimentu no abilidade iha área Informátika, no ajuda hadi'a tan kapasidade iha dezenvolvimentu website.

 13. Autor Projetu

**Númeru Estudante:** 20250204065

**Naran Projetu:** Personal Portfolio Website

**Framework:** Django

**Linguajen Programasaun:** Python

**Database:** SQLite
