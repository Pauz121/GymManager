<p align="center">
  <img src="static/logo.png" alt="GymManager Logo" width="250">
</p>

# Gestione Database Personal Trainer

Benvenuto nel progetto **Gestione Database Personal Trainer**, una piattaforma SaaS moderna e professionale progettata per semplificare il lavoro dei personal trainer nella gestione dei propri clienti, schede di allenamento, piani nutrizionali e monitoraggio dei progressi.

## Funzionalita Principali

### Area Amministratore (Personal Trainer)
- **Dashboard Analitica**: Visualizzazione rapida del numero di clienti, schede attive e nuovi iscritti del mese.
- **Calendario Appuntamenti**: Integrazione con *FullCalendar* per monitorare le sessioni di allenamento pianificate.
- **Gestione Clienti**: Aggiunta di nuovi clienti con generazione di codici d'accesso univoci e sicuri.
- **Inventario Macchinari**: Gestione completa dei macchinari disponibili, categorizzati per gruppo muscolare.
- **Creazione Schede**: Sistema dinamico per creare schede di allenamento personalizzate (serie, ripetizioni, recupero, note e giorni specifici).
- **Piani Nutrizionali**: Monitoraggio dell'apporto calorico e degli obiettivi di peso per ogni cliente.

### Area Cliente
- **Accesso Riservato**: Registrazione e login tramite codice univoco fornito dal trainer.
- **Profilo Personale**: Visualizzazione dei propri dati antropometrici e storicita dei progressi.
- **Schede di Allenamento**: Consultazione delle schede attive e passate caricate dal trainer.
- **Monitoraggio Progressi**: Caricamento e visualizzazione di foto progresso per tracciare i cambiamenti fisici nel tempo.
- **Piani Alimentari**: Accesso ai dettagli della dieta e degli obiettivi nutrizionali fissati.

## Tecnologie Utilizzate

- **Backend**: Python 3.x con framework **Django**.
- **Database**: **SQLite** gestito tramite **Django ORM** e migration.
- **Frontend**: HTML5, CSS3 (Vanilla CSS) e JavaScript.
- **Librerie Esterne**:
  - *FullCalendar* per la gestione del calendario.
  - *Werkzeug* per la gestione delle password (hashing e verifica).

## Struttura del Progetto

```text
PROGETTO DATABSE/
|-- manage.py                       # Punto di ingresso Django (runserver, migrate, ecc.)
|-- Database_PersonalTrainer.db     # Database SQLite con i dati del progetto
|-- requirements.txt                # Dipendenze Python
|-- gymmanager/                     # Configurazione del progetto Django
|   |-- settings.py                 # Impostazioni (DB, app installate, template, ecc.)
|   |-- urls.py                     # URL root (include gym.urls)
|   `-- wsgi.py                     # Entry point WSGI per deploy
|-- gym/                            # App Django principale
|   |-- models.py                   # Modelli Django collegati alle tabelle del database
|   |-- views.py                    # Logica delle viste basata su Django ORM
|   |-- migrations/                 # Migration Django per gestire lo schema del database
|   |-- urls.py                     # URL patterns dell'app
|   |-- decorators.py               # login_required e admin_required
|   `-- templatetags/
|       `-- gym_filters.py          # Filtro custom tojson per embedding JSON sicuro nei template
|-- static/                         # Asset statici (CSS, Immagini, JS)
|   `-- css/
|-- templates/                      # Template HTML (Django Template Language)
|   |-- layout.html
|   |-- admin_home.html
|   |-- clienti.html
|   |-- dettaglio_cliente.html
|   `-- ... (altri template)
`-- README.md                       # Documentazione del progetto
```

## Installazione e Avvio

1. **Prerequisiti**: Assicurati di avere Python 3.x installato sul tuo sistema.
2. **Installazione dipendenze**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Applicazione migration del database**:
   ```bash
   python manage.py migrate
   ```
4. **Verifica configurazione Django**:
   ```bash
   python manage.py check
   ```
5. **Avvio dell'applicazione**:
   ```bash
   python manage.py runserver
   ```
6. **Accesso**: Apri il browser all'indirizzo `http://127.0.0.1:8000`.

## Manuale d'uso rapido

### 1. Accesso al Sistema
Effettua il login utilizzando le tue credenziali. Se sei un cliente, registrati prima utilizzando il codice univoco fornito dal tuo trainer.

![Login](static/Login.png)

### 2. Dashboard Amministratore
Una volta loggato come admin, avrai accesso alla dashboard principale con le statistiche e il calendario degli appuntamenti.

![Dashboard](static/Dashboard.png)

### 3. Gestione Clienti
Nella sezione "Clienti" puoi visualizzare l'elenco completo degli iscritti e aggiungerne di nuovi tramite il form di registrazione. Ricorda di salvare il codice generato per il cliente.

![Lista Clienti](static/Lista%20Clienti.png)
![Registra cliente](static/Registra%20cliente.png)

### 4. Dettaglio e Monitoraggio
Cliccando su un cliente, puoi accedere al suo profilo completo per vedere le misure, lo storico delle schede e le foto progresso.

![Dettaglio clienti](static/Dettaglio%20clienti.png)

### 5. Creazione Schede di Allenamento
Puoi assegnare nuove schede di allenamento selezionando i macchinari dall'inventario e impostando serie, ripetizioni e tempi di recupero.

![Schede assegnate](static/Schede%20assegante.png)

### 6. Inventario Macchinari
Gestisci i macchinari della palestra, suddivisi per gruppo muscolare, per facilitare la creazione delle schede.

![Macchinari](static/Macchinari.png)

## Credenziali Demo

Per testare le funzionalita della piattaforma senza dover creare nuovi utenti, puoi utilizzare le seguenti credenziali preconfigurate:

| Ruolo | Username | Password |
| :--- | :--- | :--- |
| **Amministratore (Trainer)** | `Trainer` | `DOC` |
| **Cliente** | `pauzxii` | `Ciao` |

## Licenza

Questo progetto e distribuito sotto la licenza descritta nel file [LICENSE.md](LICENSE.md).
