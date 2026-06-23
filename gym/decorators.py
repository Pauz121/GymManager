from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def login_required(f):
    @wraps(f)
    def decorated(request, *args, **kwargs):
        if 'utente_id' not in request.session:
            messages.warning(request, 'Effettua il login per accedere a questa pagina.')
            return redirect('login')
        return f(request, *args, **kwargs)
    return decorated


def admin_required(f):
    @wraps(f)
    def decorated(request, *args, **kwargs):
        if 'utente_id' not in request.session or request.session.get('ruolo') != 'admin':
            messages.error(request, 'Accesso negato: richiesti privilegi di amministratore.')
            return redirect('index')
        return f(request, *args, **kwargs)
    return decorated
