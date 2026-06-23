import datetime
import random
import string

from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import redirect, render

from werkzeug.security import check_password_hash, generate_password_hash

from .decorators import admin_required, login_required
from .models import (
    Cliente,
    FotoProgresso,
    Macchinario,
    PianoNutrizione,
    Scheda,
    SchedaMacchinario,
    Utente,
)

GIORNI_SETTIMANA = ['Lunedì', 'Martedì', 'Mercoledì', 'Giovedì', 'Venerdì', 'Sabato', 'Domenica']


def generate_client_code(length=8):
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


def cliente_to_dict(cliente):
    utente = getattr(cliente, 'utente', None)
    return {
        'id_cliente': cliente.id_cliente,
        'Nome': cliente.nome,
        'Cognome': cliente.cognome,
        'Data_di_Nascita': cliente.data_di_nascita,
        'Genere': cliente.genere,
        'Telefono': cliente.telefono,
        'Altezza': cliente.altezza,
        'Data_inizio': cliente.data_inizio,
        'id_utente': utente.id_utente if utente else None,
        'Codice_Cliente': cliente.codice_cliente,
        'Email': utente.email if utente else None,
    }


def macchinario_to_dict(macchinario):
    return {
        'Id_Macchinario': macchinario.id_macchinario,
        'Nome_Macchinario': macchinario.nome_macchinario,
        'Gruppo_Muscolare': macchinario.gruppo_muscolare,
    }


def scheda_to_dict(scheda):
    return {
        'Id_Scheda': scheda.id_scheda,
        'Descrizione': scheda.descrizione,
        'Data_Inizio': scheda.data_inizio,
        'Durata_Sett': scheda.durata_sett,
        'Note': scheda.note,
        'Id_Cliente': scheda.cliente_id,
        'Orario_di_allenamento': scheda.orario_di_allenamento,
        'Volte_Settimanali': scheda.volte_settimanali,
        'Giorni_Settimana': scheda.giorni_settimana,
    }


def scheda_macchinario_to_dict(item):
    return {
        'Id_Scheda_Macchinario': item.id_scheda_macchinario,
        'Id_Scheda': item.scheda_id,
        'Id_Macchinario': item.macchinario_id,
        'Serie': item.serie,
        'Ripetizioni': item.ripetizioni,
        'Recupero_Secondi': item.recupero_secondi,
        'Note': item.note,
        'Giorno': item.giorno,
        'Nome_Macchinario': item.macchinario.nome_macchinario,
        'Gruppo_Muscolare': item.macchinario.gruppo_muscolare,
    }


def piano_to_dict(piano):
    return {
        'Id_piano': piano.id_piano,
        'Descrizione': piano.descrizione,
        'Calorie_Giornaliere': piano.calorie_giornaliere,
        'Durata_Settimane': piano.durata_settimane,
        'Note': piano.note,
        'Id_Cliente': piano.cliente_id,
        'Peso_Iniziale': piano.peso_iniziale,
        'Obiettivo_Peso': piano.obiettivo_peso,
    }


def foto_to_dict(foto):
    return {
        'id_foto': foto.id_foto,
        'Data_foto': foto.data_foto,
    }


# --- AUTENTICAZIONE ---

def login_view(request):
    if 'blocked_until' in request.session:
        try:
            blocked_until = datetime.datetime.fromisoformat(request.session['blocked_until'])
            if datetime.datetime.now() < blocked_until:
                wait_time = int((blocked_until - datetime.datetime.now()).total_seconds() / 60)
                messages.error(request, f'Troppi tentativi falliti. Riprova tra {wait_time + 1} minuti.')
                return render(request, 'login.html')
            request.session.pop('blocked_until', None)
            request.session.pop('login_attempts', None)
        except Exception:
            request.session.pop('blocked_until', None)

    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = Utente.objects.filter(username=username).first()

        if user and check_password_hash(user.password_hash, password):
            request.session.pop('login_attempts', None)
            request.session.pop('blocked_until', None)
            request.session['utente_id'] = user.id_utente
            request.session['username'] = user.username
            request.session['ruolo'] = user.ruolo

            if user.ruolo == 'cliente':
                cliente = Cliente.objects.filter(utente=user).first()
                if cliente:
                    request.session['id_cliente_associato'] = cliente.id_cliente

            return redirect('index')

        attempts = request.session.get('login_attempts', 0) + 1
        request.session['login_attempts'] = attempts
        if attempts >= 3:
            block_time = datetime.datetime.now() + datetime.timedelta(minutes=15)
            request.session['blocked_until'] = block_time.isoformat()
            messages.error(request, 'Troppi tentativi falliti. Accesso bloccato per 15 minuti.')
        else:
            messages.error(request, f'Username o password non corretti. Tentativi rimasti: {3 - attempts}')

    return render(request, 'login.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')


def registrati_view(request):
    if request.method == 'POST':
        codice_cliente = request.POST.get('codice_cliente', '')
        email = request.POST.get('email', '')
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        if not all([codice_cliente, email, username, password]):
            messages.error(request, 'Tutti i campi sono obbligatori.')
            return redirect('registrati')

        clienti_non_registrati = Cliente.objects.filter(utente__isnull=True)
        cliente_corretto = None
        for cliente in clienti_non_registrati:
            if cliente.codice_cliente and check_password_hash(cliente.codice_cliente, codice_cliente):
                cliente_corretto = cliente
                break

        if not cliente_corretto:
            messages.error(request, 'Codice Cliente non valido o già utilizzato.')
            return redirect('registrati')

        if Utente.objects.filter(Q(username=username) | Q(email=email)).exists():
            messages.error(request, 'Username o Email già in uso.')
            return redirect('registrati')

        hashed_pw = generate_password_hash(password)
        try:
            with transaction.atomic():
                user = Utente.objects.create(
                    username=username,
                    password_hash=hashed_pw,
                    ruolo='cliente',
                    email=email,
                )
                cliente_corretto.utente = user
                cliente_corretto.codice_cliente = None
                cliente_corretto.save(update_fields=['utente', 'codice_cliente'])
        except Exception as e:
            messages.error(request, f'Errore durante la registrazione: {e}')
            return redirect('registrati')

        messages.success(request, 'Registrazione completata con successo! Ora puoi effettuare il login.')
        return redirect('login')

    return render(request, 'registrati.html')


# --- APPLICAZIONE ---

@login_required
def index(request):
    if request.session.get('ruolo') == 'admin':
        try:
            tot_clienti = Cliente.objects.count()
            tot_schede = Scheda.objects.count()
            current_month = datetime.datetime.now().strftime('%Y-%m')
            nuovi_clienti = Cliente.objects.filter(data_inizio__startswith=current_month).count()
            appuntamenti_db = (
                Scheda.objects
                .select_related('cliente')
                .exclude(orario_di_allenamento__isnull=True)
                .exclude(giorni_settimana__isnull=True)
            )

            map_giorni = {
                'lun': 1, 'mar': 2, 'mer': 3, 'gio': 4, 'ven': 5, 'sab': 6, 'dom': 0
            }
            appuntamenti_lista = []
            for app in appuntamenti_db:
                orario = app.orario_di_allenamento
                giorni_str = app.giorni_settimana or ''
                giorni_numeri = []
                for g in giorni_str.split(','):
                    g_lower = g.strip().lower()
                    for key, val in map_giorni.items():
                        if g_lower.startswith(key):
                            giorni_numeri.append(val)
                            break
                if giorni_numeri:
                    try:
                        h, m = map(int, str(orario).split(':'))
                        end_hour = f"{h + 1:02}:{m:02}"
                    except Exception:
                        end_hour = orario
                    start_recur = app.data_inizio
                    try:
                        data_dt = datetime.datetime.strptime(start_recur, '%Y-%m-%d')
                        durata_sett = int(app.durata_sett or 0)
                        end_dt = data_dt + datetime.timedelta(weeks=durata_sett)
                        end_recur = end_dt.strftime('%Y-%m-%d')
                    except Exception:
                        end_recur = None
                    appuntamenti_lista.append({
                        'title': f"{app.cliente.nome} {app.cliente.cognome}",
                        'startTime': str(orario),
                        'endTime': end_hour,
                        'daysOfWeek': giorni_numeri,
                        'startRecur': start_recur,
                        'endRecur': end_recur,
                        'color': '#3b82f6',
                    })
        except Exception:
            tot_clienti = tot_schede = nuovi_clienti = 0
            appuntamenti_lista = []

        stats = {
            'tot_clienti': tot_clienti,
            'tot_schede': tot_schede,
            'appuntamenti_oggi': len(appuntamenti_lista),
            'nuovi_clienti': nuovi_clienti,
        }
        return render(request, 'admin_home.html', {
            'stats': stats,
            'appuntamenti': appuntamenti_lista,
        })

    if 'id_cliente_associato' in request.session:
        return redirect('dettaglio_cliente', id_cliente=request.session['id_cliente_associato'])
    return HttpResponse("Nessun cliente associato a questo utente.", status=404)


@admin_required
def list_clienti(request):
    clienti = [
        cliente_to_dict(cliente)
        for cliente in Cliente.objects.select_related('utente').all()
    ]
    return render(request, 'clienti.html', {'clienti': clienti})


@admin_required
def aggiungi_cliente(request):
    if request.method == 'POST':
        nome = request.POST.get('nome', '')
        cognome = request.POST.get('cognome', '')
        data_nascita = request.POST.get('data_nascita', '')
        genere = request.POST.get('genere', '')
        telefono = request.POST.get('telefono', '')
        altezza = request.POST.get('altezza', '')
        data_inizio = request.POST.get('data_inizio', '')

        if not nome or not cognome:
            messages.error(request, 'Nome e Cognome sono obbligatori!')
        else:
            try:
                codice_chiaro = generate_client_code()
                codice_criptato = generate_password_hash(codice_chiaro)
                Cliente.objects.create(
                    nome=nome,
                    cognome=cognome,
                    data_di_nascita=data_nascita,
                    genere=genere,
                    telefono=telefono,
                    altezza=altezza,
                    data_inizio=data_inizio,
                    codice_cliente=codice_criptato,
                )
                messages.success(
                    request,
                    f"Cliente aggiunto con successo! ATTENZIONE: Questo è il Codice d'Accesso: "
                    f"{codice_chiaro}. Salvalo e donalo al cliente ORA, non ti sarà più mostrato in chiaro!"
                )
                return redirect('list_clienti')
            except Exception as e:
                messages.error(request, f'Errore durante il salvataggio: {e}')

    return render(request, 'aggiungi_cliente.html')


@admin_required
def macchinari(request):
    macchinari_list = [
        macchinario_to_dict(macchinario)
        for macchinario in Macchinario.objects.order_by('gruppo_muscolare')
    ]

    macchinari_per_gruppo = {}
    for m in macchinari_list:
        gruppo = m['Gruppo_Muscolare']
        if gruppo not in macchinari_per_gruppo:
            macchinari_per_gruppo[gruppo] = []
        macchinari_per_gruppo[gruppo].append(m)

    return render(request, 'macchinari.html', {'macchinari_per_gruppo': macchinari_per_gruppo})


@admin_required
def aggiungi_macchinario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome_macchinario', '')
        gruppo = request.POST.get('gruppo_muscolare', '')

        if not nome or not gruppo:
            messages.error(request, 'Compila tutti i campi!')
            return redirect('macchinari')

        if Macchinario.objects.filter(nome_macchinario__iexact=nome).exists():
            messages.error(request, f'Errore: Il macchinario "{nome}" esiste già nell\'inventario!')
            return redirect('macchinari')

        try:
            Macchinario.objects.create(nome_macchinario=nome, gruppo_muscolare=gruppo)
            messages.success(request, 'Macchinario aggiunto correttamente!')
        except Exception as e:
            messages.error(request, f'Errore database: {e}')

    return redirect('macchinari')


@login_required
def dettaglio_cliente(request, id_cliente):
    if request.session.get('ruolo') == 'cliente':
        if request.session.get('id_cliente_associato') != id_cliente:
            messages.error(request, 'Accesso negato. Puoi vedere solo il tuo profilo.')
            return redirect('index')

    cliente_obj = Cliente.objects.select_related('utente').filter(id_cliente=id_cliente).first()

    if cliente_obj is None:
        return HttpResponse("Cliente non trovato", status=404)

    cliente = cliente_to_dict(cliente_obj)

    schede = []
    schede_raw = Scheda.objects.filter(cliente_id=id_cliente).order_by('-data_inizio')
    for scheda_obj in schede_raw:
        scheda = scheda_to_dict(scheda_obj)
        esercizi_scheda = (
            SchedaMacchinario.objects
            .select_related('macchinario')
            .filter(scheda=scheda_obj)
        )
        macchinari_scheda = [
            scheda_macchinario_to_dict(item)
            for item in esercizi_scheda
        ]

        giorni_unici = []
        seen = set()
        for m in macchinari_scheda:
            g = m['Giorno']
            if g not in seen:
                seen.add(g)
                giorni_unici.append(g)

        scheda['macchinari'] = macchinari_scheda
        scheda['giorni_unici'] = giorni_unici
        schede.append(scheda)

    foto_cliente = (
        FotoProgresso.objects
        .filter(cliente_id=id_cliente)
        .order_by('-data_foto')
    )
    foto = [
        foto_to_dict(foto_obj)
        for foto_obj in foto_cliente
    ]

    piani_nutrizione = [
        piano_to_dict(piano)
        for piano in PianoNutrizione.objects.filter(cliente_id=id_cliente)
    ]

    return render(request, 'dettaglio_cliente.html', {
        'cliente': cliente,
        'schede': schede,
        'foto': foto,
        'piani': piani_nutrizione,
    })


@admin_required
def aggiungi_scheda(request, id_cliente):
    if request.method == 'POST':
        descrizione = request.POST.get('descrizione', '')
        data_inizio = request.POST.get('data_inizio', '')
        note = request.POST.get('note', '')
        volte_settimanali = request.POST.get('volte_settimanali')
        orario_allenamento = request.POST.get('orario_allenamento') or None
        giorni_lista = request.POST.getlist('giorni')
        giorni_stringa = ', '.join(giorni_lista) if giorni_lista else None
        if not orario_allenamento:
            giorni_stringa = None
        try:
            durata = int(request.POST.get('durata', 0))
        except (ValueError, TypeError):
            durata = 0

        if not data_inizio:
            messages.error(request, 'La data di inizio è obbligatoria!')
        elif durata <= 0:
            messages.error(request, 'La durata deve essere maggiore di 0 settimane!')
        else:
            try:
                with transaction.atomic():
                    scheda = Scheda.objects.create(
                        descrizione=descrizione,
                        data_inizio=data_inizio,
                        durata_sett=durata,
                        note=note,
                        cliente_id=id_cliente,
                        volte_settimanali=volte_settimanali,
                        orario_di_allenamento=orario_allenamento,
                        giorni_settimana=giorni_stringa,
                    )

                    macchinari_ids = request.POST.getlist('macchinari_ids[]')
                    giorni_esercizi = request.POST.getlist('giorni_esercizi[]')
                    series_lista = request.POST.getlist('series[]')
                    reps_lista = request.POST.getlist('reps[]')
                    rests_lista = request.POST.getlist('rests[]')
                    notes_macch = request.POST.getlist('notes_macch[]')

                    for i in range(len(macchinari_ids)):
                        if macchinari_ids[i]:
                            SchedaMacchinario.objects.create(
                                scheda=scheda,
                                macchinario_id=macchinari_ids[i],
                                serie=series_lista[i],
                                ripetizioni=reps_lista[i],
                                recupero_secondi=rests_lista[i],
                                note=notes_macch[i],
                                giorno=giorni_esercizi[i],
                            )

                return redirect('dettaglio_cliente', id_cliente=id_cliente)
            except Exception as e:
                messages.error(request, f'Errore database: {e}')

    macchinari = [
        macchinario_to_dict(macchinario)
        for macchinario in Macchinario.objects.order_by('gruppo_muscolare', 'nome_macchinario')
    ]

    return render(request, 'aggiungi_scheda.html', {
        'id_cliente': id_cliente,
        'macchinari': macchinari,
        'giorni_settimana': GIORNI_SETTIMANA,
    })


@admin_required
def modifica_scheda(request, id_scheda):
    scheda_obj = Scheda.objects.filter(id_scheda=id_scheda).first()

    if not scheda_obj:
        return HttpResponse("Scheda non trovata", status=404)

    id_cliente = scheda_obj.cliente_id

    if request.method == 'POST':
        descrizione = request.POST.get('descrizione', '')
        data_inizio = request.POST.get('data_inizio', '')
        note = request.POST.get('note', '')
        volte_settimanali = request.POST.get('volte_settimanali')
        orario_allenamento = request.POST.get('orario_allenamento') or None
        giorni_lista = request.POST.getlist('giorni')
        giorni_stringa = ', '.join(giorni_lista) if giorni_lista else None
        if not orario_allenamento:
            giorni_stringa = None
        try:
            durata = int(request.POST.get('durata', 0))
        except (ValueError, TypeError):
            durata = 0

        if not data_inizio:
            messages.error(request, 'La data di inizio è obbligatoria!')
        else:
            try:
                with transaction.atomic():
                    scheda_obj.descrizione = descrizione
                    scheda_obj.data_inizio = data_inizio
                    scheda_obj.durata_sett = durata
                    scheda_obj.note = note
                    scheda_obj.volte_settimanali = volte_settimanali
                    scheda_obj.orario_di_allenamento = orario_allenamento
                    scheda_obj.giorni_settimana = giorni_stringa
                    scheda_obj.save()

                    SchedaMacchinario.objects.filter(scheda=scheda_obj).delete()

                    macchinari_ids = request.POST.getlist('macchinari_ids[]')
                    giorni_esercizi = request.POST.getlist('giorni_esercizi[]')
                    series_lista = request.POST.getlist('series[]')
                    reps_lista = request.POST.getlist('reps[]')
                    rests_lista = request.POST.getlist('rests[]')
                    notes_macch = request.POST.getlist('notes_macch[]')

                    for i in range(len(macchinari_ids)):
                        if macchinari_ids[i]:
                            SchedaMacchinario.objects.create(
                                scheda=scheda_obj,
                                macchinario_id=macchinari_ids[i],
                                serie=series_lista[i],
                                ripetizioni=reps_lista[i],
                                recupero_secondi=rests_lista[i],
                                note=notes_macch[i],
                                giorno=giorni_esercizi[i],
                            )

                messages.success(request, 'Scheda aggiornata correttamente!')
                return redirect('dettaglio_cliente', id_cliente=id_cliente)
            except Exception as e:
                messages.error(request, f'Errore database: {e}')

    scheda = scheda_to_dict(scheda_obj)
    macchinari = [
        macchinario_to_dict(macchinario)
        for macchinario in Macchinario.objects.order_by('gruppo_muscolare', 'nome_macchinario')
    ]
    esercizi_scheda = (
        SchedaMacchinario.objects
        .select_related('macchinario')
        .filter(scheda=scheda_obj)
    )
    macchinari_scheda = [
        scheda_macchinario_to_dict(item)
        for item in esercizi_scheda
    ]

    giorni_attuali = scheda['Giorni_Settimana'].split(', ') if scheda['Giorni_Settimana'] else []

    return render(request, 'modifica_scheda.html', {
        'scheda': scheda,
        'macchinari': macchinari,
        'macchinari_scheda': macchinari_scheda,
        'giorni_settimana': GIORNI_SETTIMANA,
        'giorni_attuali': giorni_attuali,
    })


@admin_required
def elimina_scheda(request, id_scheda):
    scheda = Scheda.objects.filter(id_scheda=id_scheda).first()

    if not scheda:
        return HttpResponse("Scheda non trovata", status=404)

    id_cliente = scheda.cliente_id
    try:
        with transaction.atomic():
            SchedaMacchinario.objects.filter(scheda=scheda).delete()
            scheda.delete()
        messages.success(request, 'Scheda eliminata correttamente!')
    except Exception as e:
        messages.error(request, f"Errore durante l'eliminazione: {e}")

    return redirect('dettaglio_cliente', id_cliente=id_cliente)


@admin_required
def aggiungi_piano(request, id_cliente):
    if request.method == 'POST':
        try:
            calorie = int(request.POST.get('calorie', 0))
        except (ValueError, TypeError):
            calorie = 0
        try:
            durata = int(request.POST.get('durata', 0))
        except (ValueError, TypeError):
            durata = 0
        try:
            peso_iniziale = float(request.POST.get('peso_iniziale', 0))
        except (ValueError, TypeError):
            peso_iniziale = 0.0
        try:
            obiettivo_peso = float(request.POST.get('obiettivo_peso', 0))
        except (ValueError, TypeError):
            obiettivo_peso = 0.0

        descrizione = request.POST.get('descrizione', '')
        note = request.POST.get('note', '')

        if calorie <= 0:
            messages.error(request, 'Le calorie sono obbligatorie e devono essere maggiori di 0!')
        elif durata <= 0:
            messages.error(request, 'La durata deve essere maggiore di 0!')
        elif peso_iniziale <= 0 or obiettivo_peso <= 0:
            messages.error(request, "Il peso iniziale e l'obiettivo devono essere maggiori di 0!")
        else:
            try:
                PianoNutrizione.objects.create(
                    cliente_id=id_cliente,
                    calorie_giornaliere=calorie,
                    durata_settimane=durata,
                    descrizione=descrizione,
                    note=note,
                    peso_iniziale=peso_iniziale,
                    obiettivo_peso=obiettivo_peso,
                )
                return redirect('dettaglio_cliente', id_cliente=id_cliente)
            except Exception as e:
                messages.error(request, f'Errore database: {e}')

    return render(request, 'aggiungi_piano.html', {'id_cliente': id_cliente})


@login_required
def aggiungi_foto(request, id_cliente):
    if request.session.get('ruolo') == 'cliente':
        if request.session.get('id_cliente_associato') != id_cliente:
            messages.error(request, 'Non puoi aggiungere foto ad altri profili.')
            return redirect('index')

    if request.method == 'POST':
        data_foto = request.POST.get('data_foto', '')
        if 'foto_file' not in request.FILES:
            messages.error(request, 'Nessun file selezionato.')
            return redirect('aggiungi_foto', id_cliente=id_cliente)

        file = request.FILES['foto_file']
        if not file.name:
            messages.error(request, 'Seleziona un file valido.')
            return redirect('aggiungi_foto', id_cliente=id_cliente)

        FotoProgresso.objects.create(
            data_foto=data_foto,
            foto=file.read(),
            cliente_id=id_cliente,
        )
        return redirect('dettaglio_cliente', id_cliente=id_cliente)

    return render(request, 'aggiungi_foto.html', {'id_cliente': id_cliente})


@login_required
def get_foto(request, id_foto):
    foto_row = FotoProgresso.objects.filter(id_foto=id_foto).first()

    if not foto_row:
        return HttpResponse("Foto non trovata", status=404)

    if request.session.get('ruolo') == 'cliente':
        if request.session.get('id_cliente_associato') != foto_row.cliente_id:
            return HttpResponse("Accesso negato", status=403)

    return HttpResponse(bytes(foto_row.foto), content_type='image/jpeg')
