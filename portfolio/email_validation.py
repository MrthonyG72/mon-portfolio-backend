"""Validation légère du domaine email (enregistrement DNS MX / existence du domaine).

Utilise uniquement la bibliothèque standard Python (DNS-over-HTTPS + repli socket)
avec mise en cache mémoire, sans dépendance externe.
"""

from functools import lru_cache
import json
import logging
import socket
import urllib.error
import urllib.parse
import urllib.request

logger = logging.getLogger(__name__)

# Domaines jetables / factices les plus courants
BLOCKED_DOMAINS = frozenset(
    {
        "example.com",
        "example.org",
        "example.net",
        "test.com",
        "test.fr",
        "invalid",
        "localhost",
        "mailinator.com",
        "yopmail.com",
        "yopmail.fr",
        "guerrillamail.com",
        "10minutemail.com",
        "temp-mail.org",
        "tempmail.com",
        "trashmail.com",
        "sharklasers.com",
        "getnada.com",
        "dispostable.com",
    }
)


def _query_doh(domain: str, record_type: str, timeout: float = 2.5) -> dict | None:
    """Interroge DNS-over-HTTPS (Google DNS) et retourne la réponse JSON, ou None en cas d'erreur réseau."""
    qs = urllib.parse.urlencode({"name": domain, "type": record_type})
    url = f"https://dns.google/resolve?{qs}"
    req = urllib.request.Request(url, headers={"Accept": "application/dns-json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
        logger.debug("Requête DoH échouée pour %s (%s): %s", domain, record_type, exc)
        return None


@lru_cache(maxsize=256)
def domain_can_receive_email(domain: str) -> bool:
    """Retourne True si le domaine possède un enregistrement MX valide (ou repli DNS valide)."""
    clean = domain.strip().lower().rstrip(".")
    if not clean or "." not in clean or clean in BLOCKED_DOMAINS:
        return False

    # Rejeter les sous-domaines des domaines bloqués (ex: foo.yopmail.com)
    if any(clean.endswith(f".{blocked}") for blocked in BLOCKED_DOMAINS):
        return False

    # 1. Vérification MX réelle via DNS-over-HTTPS
    mx_data = _query_doh(clean, "MX")
    if mx_data is not None:
        status = mx_data.get("Status")
        # Status 3 = NXDOMAIN (domaine inexistant)
        if status == 3:
            return False
        answers = mx_data.get("Answer") or []
        # Type 15 = MX ; on ignore le null MX ("0 .") qui signifie explicitement "pas d'email"
        valid_mx = [
            ans
            for ans in answers
            if ans.get("type") == 15 and str(ans.get("data", "")).strip() not in ("0 .", ".")
        ]
        if valid_mx:
            return True

        # RFC 5321 : si aucun MX mais domaine existant, vérifier s'il a un enregistrement A
        if status == 0:
            a_data = _query_doh(clean, "A")
            if a_data is not None:
                a_answers = [ans for ans in (a_data.get("Answer") or []) if ans.get("type") == 1]
                return bool(a_answers)
        return False

    # 2. Repli DNS système si DoH est injoignable (ex. environnement sans accès HTTPS sortant)
    try:
        socket.getaddrinfo(clean, None)
        return True
    except socket.gaierror:
        return False
    except OSError:
        # Erreur réseau transitoire : ne pas bloquer à tort un vrai visiteur
        return True
