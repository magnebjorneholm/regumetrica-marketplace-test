#!/usr/bin/env python3
"""Search the public diary of the Swedish Energy Markets Inspectorate (Ei), and fetch its published documents to a folder.

Runs where the user's AI runs code, with Python 3.9 or later and nothing but the standard library. The only host is
e-diarium.ei.se; nothing passes Regumetrica's server. The diary has no API: it is a web page (iipax, on Apache Wicket)
whose every step belongs to a session, so this script does what a reader does in a browser, one request at a time.

    python3 diarium.py check   [--folder DIR]
    python3 diarium.py classes [--match WORD]
    python3 diarium.py search  [--text WORDS] [--class CLASS] [--status STATUS] [--from DAY] [--to DAY] [--folder DIR]
    python3 diarium.py case    NUMBER
    python3 diarium.py fetch   NUMBER ... --folder DIR [--file WORDS]
    python3 diarium.py fetch   --cases DIR/arenden.csv [--file WORDS] [--list]

What the diary does not say, and this script takes care of (tried 2026-12-17):

- The list of hits is cut without a word, at 1 000 rows or fewer. The counts of the class filter are whole, so a list is
  complete only when it has as many rows as they say; otherwise the period is split until every part is.
- A click on a node of the document tree opens it or closes it, so a request that failed is never sent again by itself:
  the session is dropped and the case is opened anew.
- A search with OR gives neither the one, the other nor both, so it is refused.
- The addresses are read out of each answer and never composed, and only what the diary shows is followed. An object's
  number could be guessed, and would then lead to something Ei has not published.

Exit codes: 0 done, 1 it failed, 2 wrong arguments, 3 the environment stops it (network, folder), 4 not finished yet: run
the same command again.
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import http.client
import io
import json
import os
import re
import shutil
import socket
import ssl
import subprocess
import sys
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, NamedTuple, NoReturn, Optional, Tuple
from urllib.parse import quote, unquote, urlencode, urljoin, urlsplit

FAILED, USAGE, ENVIRONMENT, UNFINISHED = 1, 2, 3, 4
HOST = "e-diarium.ei.se"
START = "/search/mypages"
TIMEOUT = 60  # seconds per request
WAITS = (2, 5, 10)
PAUSE = 0.25  # seconds between two requests
SHOWN = 20  # cases shown on the screen
OLDEST = date(1990, 1, 1)  # Ei: the oldest cases are from September 1991
COLUMNS = ["Status", "Ärendetyp", "Ärendemening", "Avsändare/Mottagare", "Ärendenummer", "Datum"]
CASE_COLUMNS = ["arendenummer", "datum", "status", "arendetyp", "arendemening", "avsandare_mottagare"]
FILE_COLUMNS = ["arendenummer", "handling", "handlingsrubrik", "datum", "fil", "filnamn_i_diariet", "byte", "sha256",
                "anmarkning"]  # fmt: skip
OVERVIEW_COLUMNS = ["arendenummer", "avsandare_mottagare", "arendemening", "klassificering", "status", "startdatum",
                    "beslutsdatum", "avslutsdatum", "publicerade_handlingar", "publicerade_filer", "handlingar",
                    "senaste_handling"]  # fmt: skip
FACTS = ["Avsändare / Mottagare", "Ärendemening", "Klassificering", "Status", "Startdatum", "Beslutsdatum", "Avslutsdatum"]
CASE_NUMBER = re.compile(r"(\d{4}-\d{4,6})(?:-\d{4})?")
STATE = "hamtning.json"
STATE_FORMAT = 1
REGISTRY = "registrator@ei.se"


class Stop(Exception):
    """The command ends here, with a sentence for the user and an exit code."""

    def __init__(self, message: str, code: int = FAILED) -> None:
        super().__init__(message)
        self.code = code


class Transient(Exception):
    """The source did not answer properly; the same request may work in a moment."""


# --- the network: the same code as in the skill energidata, and a test holds the two copies alike -----------------------

_secrets: List[str] = []


def hide(value: str) -> None:
    for form in (value, quote(value, safe=""), repr(value)[1:-1], json.dumps(value)[1:-1]):
        if form and form not in _secrets:
            _secrets.append(form)
    _secrets.sort(key=len, reverse=True)


def clean(text: object, every: bool = False) -> str:
    """The text without any key: every message and every file this script composes passes here. A password of a few
    characters may be an ordinary word or a year, so it is masked only (``every``) in what a source or an error says;
    the script itself never writes one."""
    out = str(text)
    for value in _secrets:
        if every or len(value) >= 8:
            out = out.replace(value, "***")
    return out


def say(text: str = "") -> None:
    print(clean(text), flush=True)


def tls_context() -> ssl.SSLContext:
    """Certificates are always verified. The Python and curl that come with macOS read a list of roots that lacks the
    one ENTSO-E and Energinet use (Sectigo R46, read 2026-12-15), while the system's own list has it, so on a Mac the
    system's roots are added; certifi's are too where it is installed."""
    context = ssl.create_default_context()
    if sys.platform == "darwin":
        command = ["/usr/bin/security", "find-certificate", "-a", "-p"]
        command.append("/System/Library/Keychains/SystemRootCertificates.keychain")
        try:
            roots = subprocess.run(command, capture_output=True, text=True, timeout=20, check=False).stdout
            if "BEGIN CERTIFICATE" in roots:
                context.load_verify_locations(cadata=roots)
        except (OSError, subprocess.SubprocessError, ssl.SSLError):
            pass
    try:
        import certifi  # type: ignore[import-not-found]

        context.load_verify_locations(cafile=certifi.where())
    except (ImportError, OSError, ssl.SSLError):
        pass
    return context


class Net:
    """One kept-alive connection per host. An answer is whole or an error: a connection closed early would otherwise
    give a shortened file (seen through a proxy when the client asks for the connection to be closed)."""

    def __init__(self) -> None:
        self._context: Optional[ssl.SSLContext] = None
        self._open: Dict[str, http.client.HTTPSConnection] = {}
        self._last: Dict[str, float] = {}

    def _connect(self, host: str, timeout: float) -> http.client.HTTPSConnection:
        if self._context is None:
            self._context = tls_context()
        proxy = None if urllib.request.proxy_bypass(host) else urllib.request.getproxies().get("https")
        if not proxy:
            return http.client.HTTPSConnection(host, timeout=timeout, context=self._context)
        parts = urlsplit(proxy if "//" in proxy else "//" + proxy)
        headers = {}
        if parts.username:
            hide(unquote(parts.password or ""))
            login = f"{unquote(parts.username)}:{unquote(parts.password or '')}"
            headers["Proxy-Authorization"] = "Basic " + base64.b64encode(login.encode()).decode()
        port = parts.port or (443 if parts.scheme == "https" else 80)
        connection = http.client.HTTPSConnection(parts.hostname or "", port, timeout=timeout, context=self._context)
        connection.set_tunnel(host, 443, headers)
        return connection

    def drop(self, host: str) -> None:
        connection = self._open.pop(host, None)
        if connection is not None:
            connection.close()

    def request(
        self,
        host: str,
        path: str,
        params: Optional[Dict[str, str]] = None,
        headers: Optional[Dict[str, str]] = None,
        body: Optional[str] = None,
        pause: float = 0.0,
        timeout: float = TIMEOUT,
    ) -> Tuple[int, bytes, Dict[str, str]]:
        wait = self._last.get(host, 0.0) + pause - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        target = path + ("?" + urlencode(params) if params else "")
        sent = {"Accept-Encoding": "identity", "User-Agent": "energidata-fetch/1", **(headers or {})}
        try:
            connection = self._open.get(host)
            if connection is None:
                connection = self._open[host] = self._connect(host, timeout)
            connection.request("POST" if body is not None else "GET", target, body=body, headers=sent)
            response = connection.getresponse()
            data = response.read()
            got = {name.lower(): value for name, value in response.getheaders()}
        except ssl.SSLCertVerificationError as error:
            self.drop(host)
            raise Stop(
                f"Certifikatet för {host} går inte att verifiera ({error.verify_message}). Kontrollen stängs aldrig "
                "av. Installera en nyare Python, eller paketet certifi, och försök igen. Går trafiken genom en "
                "organisations egen brandvägg behöver SSL_CERT_FILE peka på organisationens certifikat.",
                ENVIRONMENT,
            ) from None
        except ValueError:  # http.client quotes a header it refuses, and the header is the key
            self.drop(host)
            raise Stop(f"Anropet till {host} gick inte att skicka: ett tecken i nyckeln eller i en parameter är "
                       "inte tillåtet.", ENVIRONMENT) from None  # fmt: skip
        except (OSError, http.client.HTTPException) as error:
            self.drop(host)
            refused = re.search(r"Tunnel connection failed: (\d+)", str(error))
            if refused and refused.group(1) in ("403", "407"):
                raise blocked(host) from None
            if isinstance(error, socket.gaierror):
                raise Transient(f"{host} går inte att slå upp: nätet är nere eller adressen är spärrad") from None
            raise Transient(f"{host} svarade inte som väntat ({type(error).__name__}: {clean(error)})") from None
        finally:
            self._last[host] = time.monotonic()
        if response.status == 403 and "host_not_allowed" in got.get("x-deny-reason", ""):
            raise blocked(host)
        return response.status, data, got


def blocked(host: str) -> Stop:
    return Stop(
        f"Nätet är spärrat för {host} i programmet som kör hämtningen. Det är inte källan som säger nej. Användaren, "
        f"eller organisationens administratör, behöver tillåta adressen {host} i programmets nätinställningar och "
        "sedan börja ett nytt samtal.",
        ENVIRONMENT,
    )


def write(path: Path, content: Any) -> None:
    """Whole or not at all, also when the command is stopped in the middle."""
    data = content if isinstance(content, bytes) else clean(content).encode("utf-8")
    beside = path.with_name(path.name + ".ny")
    beside.write_bytes(data)
    put(beside, path)


def put(beside: Path, path: Path) -> None:
    try:
        os.replace(beside, path)
    except OSError:  # a connected folder may refuse to replace a file
        shutil.copyfile(beside, path)
        try:
            beside.unlink()
        except OSError:
            pass


# --- reading the diary's answers -------------------------------------------------------------------------------------

VOID = frozenset("area base br col embed hr img input link meta source track wbr".split())


class Element:
    """One element of a page. Only what is needed to find things by class and read their text."""

    def __init__(self, tag: str, attributes: Dict[str, str]) -> None:
        self.tag, self.attributes = tag, attributes
        self.classes = frozenset(attributes.get("class", "").split())
        self.children: List[Any] = []

    def walk(self) -> Iterator["Element"]:
        for child in self.children:
            if isinstance(child, Element):
                yield child
                yield from child.walk()

    def all(self, name: str = "", tag: str = "") -> List["Element"]:
        return [e for e in self.walk() if (not name or name in e.classes) and (not tag or e.tag == tag)]

    def first(self, name: str = "", tag: str = "") -> Optional["Element"]:
        return next((e for e in self.walk() if (not name or name in e.classes) and (not tag or e.tag == tag)), None)

    def text(self) -> str:
        parts: List[str] = []

        def collect(element: "Element") -> None:
            for child in element.children:
                if isinstance(child, Element):
                    if child.tag not in ("script", "style"):
                        collect(child)
                else:
                    parts.append(child)

        collect(self)
        return " ".join("".join(parts).split())


class _Builder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Element("", {})
        self.open = [self.root]

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        element = Element(tag, {name: value or "" for name, value in attrs})
        self.open[-1].children.append(element)
        if tag not in VOID:
            self.open.append(element)

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self.open[-1].children.append(Element(tag, {name: value or "" for name, value in attrs}))

    def handle_endtag(self, tag: str) -> None:
        for index in range(len(self.open) - 1, 0, -1):
            if self.open[index].tag == tag:
                del self.open[index:]
                return

    def handle_data(self, data: str) -> None:
        self.open[-1].children.append(data)


def page(text: str) -> Element:
    builder = _Builder()
    builder.feed(text)
    builder.close()
    return builder.root


class Answer(NamedTuple):
    """An answer to a click: the parts of the page it replaces, and what a click on each element now asks for."""

    parts: Element
    clicks: Dict[str, str]
    script: str


def clicks_in(script: str) -> Dict[str, str]:
    """Element id to address, out of the page's own ``Wicket.Ajax.ajax({"u": address, …, "c": id, …})``."""
    found = {}
    for call in re.finditer(r'Wicket\.Ajax\.ajax\(\{"u":"([^"]+)"(.*?)\}\)', script, re.S):
        element = re.search(r'"c":"([^"]+)"', call.group(2))
        if element:
            found[element.group(1)] = call.group(1)
    return found


def answer(data: bytes) -> Answer:
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        raise Transient("svaret gick inte att läsa") from None
    if root.tag != "ajax-response":
        raise Transient("sessionen gäller inte längre")
    script = "".join(e.text or "" for e in root if e.tag in ("evaluate", "priority-evaluate", "header-contribution"))
    return Answer(page("".join(e.text or "" for e in root if e.tag == "component")), clicks_in(script), script)


class Case(NamedTuple):
    number: str
    day: str
    status: str
    kind: str
    title: str
    party: str


class Hits(NamedTuple):
    cases: List[Case]
    click: Dict[str, str]  # case number to the address that opens it
    classes: Dict[str, int]  # the filter's classes and how many cases each has: whole also when the list is cut

    @property
    def total(self) -> int:
        return sum(self.classes.values())


class Query(NamedTuple):
    text: str = ""
    classes: Tuple[str, ...] = ()
    status: Tuple[str, ...] = ()
    first: Optional[date] = None
    last: Optional[date] = None
    numbers: str = ""  # the beginning of the case numbers, when a question is split so far


class Document(NamedTuple):
    number: str  # 0012, the last part of the document's own number
    title: str
    day: str
    files: List[Tuple[str, str, str]]  # the name shown, the kind the icon says, the address


class Diary:
    """One session, as a reader has in a browser. A fault drops it, and the next step begins in a new one."""

    def __init__(self, net: Net) -> None:
        self.net = net
        self.cookies: Dict[str, str] = {}
        self.base = ""
        self.clicks: Dict[str, str] = {}
        self.form: Optional[Element] = None

    def drop(self) -> None:
        self.net.drop(HOST)
        self.cookies, self.base, self.clicks, self.form = {}, "", {}, None

    def ask(self, address: str, fields: Optional[List[Tuple[str, str]]] = None,
            ajax: bool = True) -> Tuple[int, bytes, Dict[str, str]]:  # fmt: skip
        for _ in range(6):
            parts = urlsplit(urljoin(self.base or f"https://{HOST}{START}", address))
            if parts.scheme != "https" or parts.hostname != HOST or not parts.path.startswith("/search/"):
                raise Stop("E-diariet hänvisar till en annan adress än sin egen. Hämtningen avbröts.")
            headers = {"User-Agent": "e-diarium-fetch/1"}
            if self.cookies:
                headers["Cookie"] = "; ".join(f"{name}={value}" for name, value in self.cookies.items())
            if ajax:
                headers["Wicket-Ajax"] = "true"
                headers["Wicket-Ajax-BaseURL"] = self.base.split(f"https://{HOST}/", 1)[-1]
                headers["X-Requested-With"] = "XMLHttpRequest"
            body = None
            if fields is not None:
                headers["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"
                body = urlencode(fields)
            target = parts.path + (f"?{parts.query}" if parts.query else "")
            status, data, got = self.net.request(HOST, target, None, headers, body, PAUSE, TIMEOUT)
            cookie = re.match(r"\s*([^=;\s]+)=([^;]*)", got.get("set-cookie", ""))
            if cookie:
                self.cookies[cookie.group(1)] = cookie.group(2)
            if status not in (301, 302, 303, 307):
                if not ajax and fields is None and "text/html" in got.get("content-type", ""):
                    self.base = f"https://{HOST}{target}"
                return status, data, got
            address, fields = got.get("location", ""), None
            if ajax:
                raise Transient("sessionen gäller inte längre")
        raise Transient("e-diariet hänvisar runt i en cirkel")

    def begin(self) -> None:
        if self.form is not None:
            return
        status, data, _ = self.ask(START, ajax=False)
        if status in (403, 429):
            raise Stop(f"E-diariet tar inte emot anropet just nu (svar {status}). Vänta en stund; ändra inte anropet "
                       "för att komma förbi.")  # fmt: skip
        if status >= 400:
            raise Transient(f"e-diariet svarade med fel {status}")
        text = data.decode("utf-8", "replace")
        self._read_form(page(text), clicks_in(text))

    def _read_form(self, root: Element, clicks: Dict[str, str]) -> None:
        field = next((e for e in root.all(tag="input") if e.attributes.get("name", "").endswith(":textInput")), None)
        form = next((f for f in root.all(tag="form") if field in f.walk()), None) if field else None
        if form is None:
            raise rebuilt("sökrutan")
        self.form = form
        self.clicks.update(clicks)

    def click(self, address: str, fields: Optional[List[Tuple[str, str]]] = None) -> Answer:
        if fields is None:  # what the page itself sends along, so that an open case does not ask whether to leave it
            address += "&ii-disable-navigation-blocker=true"
        status, data, _ = self.ask(address, fields)
        if status != 200:
            raise Transient(f"e-diariet svarade med fel {status}")
        got = answer(data)
        self.clicks.update(got.clicks)
        return got

    def _names(self) -> Dict[str, str]:
        """The names of the search form's fields, by what they are. They are read in the page, since the part before the
        last colon is where a component stands on the page and may change."""
        assert self.form is not None
        inputs = [e.attributes for e in self.form.all(tag="input")]
        dates = [a["name"] for a in inputs if a.get("type") == "date" and a.get("name")]
        lists = [e.attributes["name"] for e in self.form.all(tag="select") if "multiple" in e.attributes]
        orders = [e for e in self.form.all(tag="select") if "multiple" not in e.attributes]
        values = [o.attributes.get("value", "") for e in orders for o in e.all(tag="option")]
        table = next((a for a in inputs if a.get("type") == "radio" and "checked" in a), None)
        button = next((a for a in inputs if a.get("type") == "submit"), None)
        text = next((a["name"] for a in inputs if a.get("name", "").endswith(":textInput")), "")
        falling = next((v for v in values if v.endswith("descending true}")), "")
        if not (len(dates) == 2 and len(lists) == 2 and text and button and table and falling):
            raise rebuilt("sökformuläret")
        return {"text": text, "first": dates[0], "last": dates[1], "class": lists[0], "status": lists[1],
                "view": table["name"], "table": table.get("value", ""), "order": orders[0].attributes["name"],
                "falling": falling, "button": button["name"], "button_id": button["id"]}  # fmt: skip

    def classes(self) -> Dict[str, int]:
        """The classes of the cases last found (of all cases, before any search) and how many each has."""
        self.begin()
        element = next((e for e in self.form.all(tag="select") if "multiple" in e.attributes), None)  # type: ignore
        chosen = self.clicks.get(element.attributes.get("id", "")) if element is not None else None
        if not chosen:
            raise rebuilt("listan över klassificeringar")
        # the list's own address differs from the address of a choice in it only in the number of the behaviour
        address = re.sub(r"(\?\d+-\d+)\.\d+-", r"\1.1-", chosen, count=1)
        query = urlencode({"newSelection": "true", "term": "", "currentValues": "[]", "contextValues": "{}"})
        status, data, _ = self.ask(f"{address}&{query}", ajax=False)
        if status != 200:
            raise Transient(f"listan över klassificeringar svarade med fel {status}")
        try:
            out = {}
            for item in json.loads(data):
                count = re.search(r"\((\d+)\)\s*$", item["text"])
                out[item["id"]] = int(count.group(1)) if count else 0
            return out
        except (ValueError, KeyError, TypeError):
            raise Transient("listan över klassificeringar gick inte att läsa") from None

    def search(self, query: Query) -> Hits:
        self.begin()
        names = self._names()
        fields = [(names["text"], f"{query.text} {query.numbers + '*' if query.numbers else ''}".strip())]
        fields.append((names["first"], query.first.isoformat() if query.first else ""))
        fields.append((names["last"], query.last.isoformat() if query.last else ""))
        fields += [(names["class"], value) for value in query.classes]
        fields += [(names["status"], value) for value in query.status]
        fields.append((names["view"], names["table"]))
        fields.append((names["order"], names["falling"]))
        fields.append((names["button"], "1"))
        address = self.clicks.get(names["button_id"])
        if not address:
            raise rebuilt("sökknappen")
        got = self.click(address, fields)
        self._read_form(got.parts, got.clicks)
        table = got.parts.first("search-result-table")
        heading = [e.text() for e in table.all(tag="th") if e.text()] if table else []
        if table is None or heading[: len(COLUMNS)] != COLUMNS:
            raise rebuilt("träfflistan")
        cases, click = [], {}
        body = table.first(tag="tbody")
        for row in body.all(tag="tr") if body else []:
            cells = row.all(tag="td")
            if len(cells) != len(COLUMNS):
                raise rebuilt("en rad i träfflistan")
            status, kind, title, party, number, day = (cell.text() for cell in cells)
            cases.append(Case(number, day, status, kind, title, party))
            if cells[0].attributes.get("id") in got.clicks:
                click[number] = got.clicks[cells[0].attributes["id"]]
        # without a hit the diary's own list of classes fails with 500, so it is asked only when there is one
        return Hits(cases, click, self.classes() if cases else {})

    def case(self, number: str) -> Tuple[Case, Dict[str, str], List[Document], Hits]:
        """Open a case and its whole tree of documents."""
        hits = self.search(Query(text=number))
        found = next((case for case in hits.cases if case.number == number), None)
        if found is None:
            return Case(number, "", "", "", "", ""), {}, [], hits
        if number not in hits.click:
            raise rebuilt("länken till ärendet")
        got = self.click(hits.click[number])
        facts = facts_of(got.parts)
        if not facts:
            raise rebuilt("ärendets uppgifter")
        documents: List[Document] = []
        for branch in branches_of(got.parts):
            self._open_branch(branch, documents, 0)
        return found, facts, documents, hits

    def _open_branch(self, branch: Element, documents: List[Document], depth: int) -> None:
        link = next((e for e in branch.all(tag="a") if e.attributes.get("id") in self.clicks), None)
        title = title_of(branch)
        if link is None or depth > 6:
            raise rebuilt(f"länken till handlingen {title}")
        got = self.click(self.clicks[link.attributes["id"]])
        opened = next((e for e in got.parts.all("tree-branch")), None)
        if opened is None or opened.first("open") is None:
            raise Transient("handlingen öppnades inte")
        below = branches_of(opened)
        own = opened.first("ii-section-body")
        cards = own.all("ii-document-list-cards-card") if own else []
        facts = facts_of(own) if own else {}
        if cards or facts:
            documents.append(self._document(title, facts, cards))
        for child in below:
            self._open_branch(child, documents, depth + 1)

    def _document(self, title: str, facts: Dict[str, str], cards: List[Element]) -> Document:
        files = []
        for card in cards:
            name = card.first("ii-document-list-cards-card-name")
            address = self.clicks.get(name.attributes.get("id", "")) if name else None
            if name is None or not address:
                raise rebuilt("länken till en fil")
            icon = next((c for e in card.walk() for c in e.classes if c.startswith("iicon-filetype_")), "")
            files.append((name.attributes.get("title") or name.text(), icon.replace("iicon-filetype_", ""), address))
        number = re.match(r"(\d{4})\s+(.*)", title)
        heading = facts.get("Handlingsrubrik") or (number.group(2) if number else title)
        return Document(number.group(1) if number else "", heading, facts.get("Datum", ""), files)

    def file(self, address: str) -> Tuple[bytes, str]:
        """A published file and the name the diary gives it: a click, and then the address the click answers with."""
        got = self.click(address)
        where = re.search(r"location\.href='([^']+)'", got.script)
        if not where:
            raise Transient("länken till filen gav inget svar")
        status, data, headers = self.ask(where.group(1), ajax=False)
        sent = headers.get("content-disposition", "")
        if status != 200 or not data or "attachment" not in sent:
            raise Transient(f"filen kom inte (svar {status})")
        name = re.search(r"filename\*=UTF-8''([^;]+)", sent) or re.search(r'filename="?([^";]+)', sent)
        return data, unquote(name.group(1)) if name else ""


def rebuilt(what: str) -> Stop:
    return Stop(f"E-diariets sida ser inte ut som när skriptet skrevs: {what} hittas inte. Ei kan ha byggt om den. Säg det "
                "till användaren, och hämta inte på något annat sätt.")  # fmt: skip


def facts_of(root: Element) -> Dict[str, str]:
    out = {}
    for group in root.all("form-group"):
        label, value = group.first("ii-object-viewer-attr-span"), group.first("ii-object-viewer-attr-display-value")
        if label is not None:
            out[label.text()] = value.text() if value is not None else ""
    return out


def branches_of(root: Element) -> List[Element]:
    """The nearest branches of the tree below an element, not the branches inside them."""
    out: List[Element] = []

    def look(element: Element) -> None:
        for child in element.children:
            if isinstance(child, Element):
                if "tree-branch" in child.classes:
                    out.append(child)
                else:
                    look(child)

    look(root)
    return out


def title_of(branch: Element) -> str:
    title = branch.first("ii-section-heading-title")
    return title.text() if title is not None else ""


def retried(diary: Diary, work: Callable[[], Any]) -> Any:
    """Do a whole step, in a new session when something fails in the middle of it."""
    for attempt in range(len(WAITS) + 1):
        try:
            return work()
        except Transient as error:
            diary.drop()
            if attempt == len(WAITS):
                raise Stop(f"E-diariet svarar inte som det ska just nu ({clean(error)}). Det som hämtats ligger kvar; kör "
                           "samma kommando igen om en stund.", UNFINISHED) from None  # fmt: skip
            time.sleep(WAITS[attempt])


# --- the whole list ----------------------------------------------------------------------------------------------------


class Clock:
    """When to stop, and whether this run has got anywhere: a run always does one thing, however slow the diary is."""

    def __init__(self, seconds: float) -> None:
        self.end = time.monotonic() + seconds
        self.moved = False

    def out(self) -> bool:
        return time.monotonic() > self.end


def split(query: Query, hits: Hits) -> List[Query]:
    """The same question in smaller parts. A single day can have more cases than the list shows: 2008-01-01 has 3 357, 1 800
    of them in one class. It is split by class, and then by how the case numbers begin."""
    first, last = query.first or OLDEST, query.last or today()
    if first < last:
        middle = first + (last - first) // 2
        return [query._replace(first=first, last=middle), query._replace(first=middle + timedelta(days=1), last=last)]
    if len(query.classes) != 1:
        return [query._replace(classes=(name,)) for name in hits.classes]
    if len(query.numbers) >= len("2008-10000"):
        return []
    begins = [query.numbers] if query.numbers else sorted({case.number[:5] for case in hits.cases})
    return [query._replace(numbers=f"{begin}{digit}") for begin in begins for digit in range(10)]


def collect(diary: Diary, state: Dict[str, Any], clock: Clock, save: Callable[[], None]) -> None:
    """Every case the question has, into ``state``. Ends with ``UNFINISHED`` when the time is up."""
    cases: Dict[str, List[str]] = state["cases"]
    while state["queue"]:
        if clock.out() and clock.moved:
            save()
            raise Stop(f"Inte klart än: {len(cases)} av {state['total']} ärenden hämtade. Kör samma kommando igen, så "
                       "fortsätter det.", UNFINISHED)  # fmt: skip
        query = query_from(state["queue"][0])
        hits: Hits = retried(diary, lambda: diary.search(query))
        parts = split(query, hits) if len(hits.cases) < hits.total else []
        if not parts:
            for case in hits.cases:
                cases[case.number] = list(case)
        state["queue"] = [query_to(part) for part in parts] + state["queue"][1:]
        clock.moved = True


def query_to(query: Query) -> Dict[str, Any]:
    return {"text": query.text, "classes": list(query.classes), "status": list(query.status),
            "first": query.first.isoformat() if query.first else "",
            "last": query.last.isoformat() if query.last else "", "numbers": query.numbers}  # fmt: skip


def query_from(saved: Dict[str, Any]) -> Query:
    return Query(saved["text"], tuple(saved["classes"]), tuple(saved["status"]),
                 date.fromisoformat(saved["first"]) if saved["first"] else None,
                 date.fromisoformat(saved["last"]) if saved["last"] else None, saved["numbers"])  # fmt: skip


def today() -> date:
    return date.today()


def same_class(text: str) -> str:
    return " ".join(text.casefold().split())


def chosen_classes(wanted: List[str], known: Dict[str, int]) -> List[str]:
    """The diary's own names for what the user asks for: a code (3.7.1) or words out of the name. A class can stand
    in the diary under two spellings (3.7.2 with one space and with two), and both are taken."""
    out: List[str] = []
    for text in wanted:
        sought = same_class(text)
        exact = [name for name in known if same_class(name) == sought or same_class(name).split(" ")[0] == sought
                 or same_class(name).partition(" ")[2] == sought]  # fmt: skip
        found = exact or [name for name in known if sought in same_class(name)]
        if not found:
            raise Stop(f"Ingen klassificering i e-diariet stämmer med \"{text}\". Kommandot classes visar alla.", USAGE)
        out += [name for name in found if name not in out]
    return out


# --- what is written ---------------------------------------------------------------------------------------------------


def class_names(names: Any) -> List[str]:
    """Classes as a reader sees them: one that stands under two spellings is one."""
    return list(dict.fromkeys(" ".join(name.split()) for name in names))


def merged(classes: Dict[str, int]) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for name, count in classes.items():
        out[" ".join(name.split())] = out.get(" ".join(name.split()), 0) + count
    return out


def unseen(published: List[str]) -> str:
    """The documents of a case that are not published, as far as the numbers say: they run from 0001 in every case."""
    seen = sorted({int(number) for number in published if number.isdigit()})
    gaps, before = [], 0
    for number in seen:
        if number - before == 2:
            gaps.append(f"{before + 1:04}")
        elif number - before > 2:
            gaps.append(f"{before + 1:04}–{number - 1:04}")
        before = number
    return ", ".join(gaps)


def number_text(number: int) -> str:
    return f"{number:,}".replace(",", " ")


def cases_text(number: int) -> str:
    return f"{number_text(number)} ärende" + ("" if number == 1 else "n")


def csv_text(columns: List[str], rows: List[List[Any]]) -> str:
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)
    return out.getvalue()


def query_text(query: Query) -> str:
    parts = [f"orden {query.text}" if query.text else "", "klassificering " + " eller ".join(class_names(query.classes)) if query.classes else "",
        "status " + " eller ".join(query.status) if query.status else "",
        f"från {query.first}" if query.first else "", f"till {query.last}" if query.last else ""]  # fmt: skip
    return ", ".join(part for part in parts if part) or "alla ärenden"


def slug(query: Query) -> str:
    """A short folder name that says the question, with a mark that keeps two questions apart."""
    words = [query.text, *(name.split(" ")[0] for name in query.classes[:3]), *query.status]
    words += [day.isoformat() for day in (query.first, query.last) if day]
    plain = unicodedata.normalize("NFKD", " ".join(words).casefold().replace("ø", "o")).encode("ascii", "ignore").decode()
    mark = hashlib.sha256(json.dumps(query_to(query), sort_keys=True).encode()).hexdigest()[:4]
    return f"e-diarium_{re.sub(r'[^a-z0-9.]+', '-', plain).strip('-.')[:50].strip('-.') or 'alla'}_{mark}"


RESERVED = re.compile(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\.|$)")


def safe_name(text: str, length: int = 110) -> str:
    """A name any file system takes. The name comes from the source, so nothing in it may choose another folder."""
    name = unicodedata.normalize("NFC", text)
    name = "".join("-" if c in '/\\:*?"<>|' or unicodedata.category(c).startswith("C") else c for c in name)
    name = " ".join(name.split()).strip(". ")
    if RESERVED.match(name):
        name = "_" + name
    stem, dot, ending = name.rpartition(".")
    if dot and len(ending) <= 5:
        return stem[: length - len(ending) - 1].rstrip(". ") + "." + ending
    return name[:length].rstrip(". ") or "fil"


def file_name(document: str, shown: str, sent: str) -> str:
    """The document's number and the name the diary shows, with the ending the file has."""
    ending = re.search(r"\.([A-Za-z0-9]{1,5})$", sent)
    name = shown
    if ending and not name.casefold().endswith("." + ending.group(1).casefold()):
        name += "." + ending.group(1).lower()
    return safe_name(f"{document} {name}" if document else name)


def remark(name: str, data: bytes) -> str:
    """What a reader should know of a file whose content is not what its name says."""
    ending = name.rpartition(".")[2].casefold()
    if ending == "pdf" and b"%PDF" not in data[:1024]:
        return "innehållet är inte en PDF"
    if ending in ("docx", "xlsx", "pptx", "zip") and data[:2] != b"PK":
        return f"innehållet är inte en {ending}"
    return ""


def words_of(name: str) -> List[str]:
    return re.sub(r"[\W_]+", " ", unicodedata.normalize("NFC", name).casefold()).split()


def wanted_file(name: str, filters: List[str]) -> bool:
    """Whether the name has all words of any of the filters. Whole words, as in the diary's own search, since
    "beslut" otherwise also takes the appendix "Hur man överklagar beslutet"; a word may begin or end with an asterisk."""
    if not filters:
        return True
    have = words_of(name)
    for text in filters:
        sought = unicodedata.normalize("NFC", text).casefold().split()
        tests = [(w, word.startswith("*"), word.endswith("*")) for word in sought for w in words_of(word)]
        if all(any(h == w or (head and h.endswith(w)) or (tail and h.startswith(w)) or (head and tail and w in h)
                   for h in have) for w, head, tail in tests):  # fmt: skip
            return True
    return False


# --- a folder and what it holds ----------------------------------------------------------------------------------------


class Collection:
    """The folder of one question or of chosen cases. ``hamtning.json`` is what is known; the tables and the
    description are written from it every time, so that they never say different things."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.state: Dict[str, Any] = {"format": STATE_FORMAT, "search": None, "round": None, "cases": {}}
        path = folder / STATE
        if path.exists():
            try:
                saved = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                raise Stop(f"Filen {path} går inte att läsa. Välj en annan mapp.", ENVIRONMENT) from None
            if not isinstance(saved, dict) or saved.get("format") != STATE_FORMAT:
                raise Stop(f"Mappen {folder} är skriven av en annan version av skriptet. Välj en annan mapp.", ENVIRONMENT)
            self.state = saved

    def make(self) -> None:
        try:
            self.folder.mkdir(parents=True, exist_ok=True)
        except OSError:
            raise Stop(f"Mappen {self.folder} går inte att skapa eller skriva i.", ENVIRONMENT) from None

    def save(self) -> None:
        self.make()
        try:
            write(self.folder / STATE, json.dumps(self.state, ensure_ascii=False, indent=1) + "\n")
        except OSError as error:
            raise Stop(f"Det går inte att skriva i {self.folder} ({error.strerror}).", ENVIRONMENT) from None

    def tables(self) -> None:
        self.save()
        search = self.state["search"]
        if search:
            rows = sorted(search["cases"].values(), reverse=True)
            write(self.folder / "arenden.csv", csv_text(CASE_COLUMNS, rows))
        fetched = self.state["cases"]
        if fetched:
            rows = [[number, f["document"], f["title"], f["day"], f["path"], f["shown"], f["bytes"], f["sha256"],
                     f["remark"]] for number in sorted(fetched) for f in fetched[number]["files"]]  # fmt: skip
            if rows:
                write(self.folder / "filer.csv", csv_text(FILE_COLUMNS, rows))
            rows = [[number, *(case["facts"].get(name, "") for name in FACTS), len(case["documents"]),
                     sum(d["files"] for d in case["documents"]),
                     "; ".join(f"{d['number']} {d['title']}".strip() for d in case["documents"]),
                     max((d["day"] for d in case["documents"]), default="")]
                    for number, case in sorted(fetched.items()) if case["found"]]  # fmt: skip
            write(self.folder / "oversikt.csv", csv_text(OVERVIEW_COLUMNS, rows))
        write(self.folder / "beskrivning.md", describe(self.state))


def describe(state: Dict[str, Any]) -> str:
    out = ["# Ur Ei:s e-diarium", "",
           f"Källa: Energimarknadsinspektionens e-diarium, https://{HOST}/search/mypages. Filerna är de Ei har publicerat, "
           "orörda. Uppgifterna om ärendena är diariets egna. Ingen har prövat innehållet.", ""]  # fmt: skip
    search = state["search"]
    if search:
        found, total = len(search["cases"]), search["total"]
        out += ["## Sökningen", "", f"- Sökt på: {query_text(query_from(search['query']))}",
                f"- Sökt: {search['at']}", f"- Ärenden i arenden.csv: {number_text(found)}"]  # fmt: skip
        if search["queue"]:
            out.append("- **Listan är inte klar.** Kör samma sökning igen.")
        elif found == total:
            out.append("- Listan är hel: antalet är detsamma som e-diariets egen räkning.")
        else:
            out.append(f"- **Listan är inte hel.** E-diariet räknar till {number_text(total)}. Dela sökningen i mindre delar.")
        out += ["- En rad är ett ärende. datum är dagen då ärendet registrerades.", "- En sökning når bara ärendets nummer, "
                "ärendemening och avsändare eller mottagare, inte texten i handlingarna.", ""]  # fmt: skip
    cases = state["cases"]
    if cases:
        files = [f for case in cases.values() for f in case["files"]]
        size = f"{sum(f['bytes'] for f in files) / 1e6:.1f}".replace(".", ",")
        shown = sum(1 for case in cases.values() if case["documents"])
        out += ["## Ärendena", "", f"oversikt.csv har en rad för vart och ett av {cases_text(len(cases))}, med de handlingar "
                f"Ei har publicerat. {number_text(shown)} av dem har minst en.", ""]  # fmt: skip
        if files:
            out += ["## Filerna", "", f"{number_text(len(files))} filer, {size} MB, en mapp per ärende. filer.csv har en rad "
                    "per fil. Filnamnet börjar med handlingens nummer i ärendet.", ""]  # fmt: skip
        listed = sum(1 for case in cases.values() if case["listed"] and case["left_out"])
        if listed:
            out += [f"I {cases_text(listed)} är det bara noterat vad som är publicerat; filerna är inte hämtade.", ""]
        partly = [(n, case) for n, case in sorted(cases.items()) if case["left_out"] and not case["listed"]]
        if partly:
            out += ["I de här ärendena är bara en del av de publicerade filerna hämtade, de med vissa ord i namnet:", "",
                    *(f"- {number}: {case['left_out']} filer är inte med (hämtade på: {'; '.join(case['filters'])})"
                      for number, case in partly), ""]  # fmt: skip
        marked = [f for f in files if f["remark"]]
        if marked:
            out += ["Filer att se upp med:", "", *(f"- {f['path']}: {f['remark']}" for f in marked), ""]
        empty = [number for number, case in cases.items() if case["found"] and not case["documents"]]
        if empty:
            out += ["## Ärenden utan publicerade handlingar", "",
                    "Ärendet finns i e-diariet, men Ei har inte publicerat någon handling. Det betyder inte att handlingar "
                    f"saknas: de begärs ut hos Ei:s registratur, {REGISTRY}, med ärendets nummer.", "",
                    *(f"- {number} {cases[number]['facts'].get('Avsändare / Mottagare') or '(ingen angiven)'}: "
                      f"{cases[number]['facts'].get('Ärendemening', '')}" for number in sorted(empty)),
                    ""]  # fmt: skip
        unknown = [number for number, case in cases.items() if not case["found"]]
        if unknown:
            out += ["## Nummer som inte finns i e-diariet", "", *(f"- {number}" for number in sorted(unknown)), ""]
        hidden = [(number, case["unseen"]) for number, case in sorted(cases.items()) if case["found"] and case["unseen"]]
        if hidden:
            out += ["## Handlingar som inte är publicerade", "",
                    "Handlingarna i ett ärende numreras från 0001, och e-diariet visar bara dem Ei har publicerat. Att döma av numren "
                    f"saknas dessa. De begärs ut hos Ei:s registratur, {REGISTRY}.", "",
                    *(f"- {number}: {gaps}" for number, gaps in hidden), ""]  # fmt: skip
    return "\n".join(out)


# --- the commands ------------------------------------------------------------------------------------------------------


def parse_day(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise Stop(f"{text} är inget datum. Skriv det som 2024-01-31.", USAGE) from None


def case_numbers(texts: List[str]) -> List[str]:
    out: List[str] = []
    for text in texts:
        for part in re.split(r"[,\s]+", text.strip()):
            found = CASE_NUMBER.fullmatch(part)
            if not part:
                continue
            if not found:
                raise Stop(f"{part} är inget ärendenummer. Det ser ut som 2023-101770.", USAGE)
            if found.group(1) not in out:
                out.append(found.group(1))
    return out


def command_check(args: argparse.Namespace) -> None:
    good = True
    say(f"Python {sys.version.split()[0]}: duger.")
    if args.folder:
        folder = Path(args.folder).expanduser().resolve()
        near = next(path for path in [folder, *folder.parents] if path.exists())
        usable = near.is_dir() and os.access(near, os.W_OK)
        good &= usable
        state = "går att skriva i" if usable and near == folder else "skapas vid hämtningen" if usable else "går inte att skriva i"  # fmt: skip
        say(f"Mappen {folder}: {state}.")
    try:
        diary = Diary(Net())
        say(f"E-diariet svarar: {number_text(sum(diary.classes().values()))} ärenden.")
    except (Stop, Transient) as error:
        good = False
        say(f"E-diariet: {clean(error)}")
    if not good:
        raise Stop("Något ovan måste ordnas innan hämtningen kan fungera.", ENVIRONMENT)


def command_classes(args: argparse.Namespace) -> None:
    diary = Diary(Net())
    known = retried(diary, diary.classes)
    sought = same_class(args.match or "")
    shown = {name: count for name, count in merged(known).items() if sought in same_class(name)}
    if not shown:
        raise Stop(f"Ingen klassificering har \"{args.match}\" i namnet. Pröva en del av ordet, eller visa alla.")
    for name in sorted(shown, key=lambda text: ([int(n) for n in text.split(" ")[0].split(".") if n.isdigit()], text)):
        say(f"{name}: {number_text(shown[name])}")


def show(cases: List[Case]) -> None:
    for case in cases:
        say(f"{case.number}  {case.day}  {case.status}  {case.party or '(ingen angiven)'}: {case.title}")


def command_search(args: argparse.Namespace) -> None:
    first, last = (parse_day(text) if text else None for text in (args.first, args.last))
    if first and last and first > last:
        raise Stop("Från-datumet ligger efter till-datumet.", USAGE)
    if not (args.text or args.classes or args.status or first or last):
        raise Stop("Ange minst ett av --text, --class, --status, --from och --to.", USAGE)
    if "OR" in (args.text or "").split():  # 197 and 205 cases gave 224 one way and 237 the other, 2026-12-17
        raise Stop("E-diariet räknar fel på OR. Gör en sökning per alternativ.", USAGE)
    clock, diary = Clock(args.max_seconds), Diary(Net())
    classes = chosen_classes(args.classes, retried(diary, diary.classes)) if args.classes else []
    query = Query(" ".join((args.text or "").split()), tuple(classes), tuple(args.status), first, last)
    if len(class_names(classes)) > 1:
        say("Klassificeringar: " + "; ".join(class_names(classes)))
    if args.folder:
        place = Collection(Path(args.folder).expanduser().resolve() / slug(query))
        search = place.state["search"]
        if search and search["queue"]:
            say(f"Fortsätter: {number_text(len(search['cases']))} av {cases_text(search['total'])}.")
            collect(diary, search, clock, place.save)
            finish_search(place)
            return
    hits: Hits = retried(diary, lambda: diary.search(query))
    if not hits.cases:
        say("Inga ärenden.")
        say("Alla ord måste finnas i ärendets nummer, ärendemening eller avsändare/mottagare. Pröva färre ord, en annan "
            "böjning eller en asterisk: nätutvecklingsplan*.")  # fmt: skip
        return
    say(f"{cases_text(hits.total)}.")
    if not args.folder:
        show(hits.cases[:SHOWN])
        if hits.total > SHOWN:
            say(f"De {SHOWN} med högst nummer visas. Med --folder skrivs hela listan till en fil.")
            whole = sorted(merged(hits.classes).items(), key=lambda item: -item[1])
            say("Per klassificering: " + "; ".join(f"{name} {number_text(n)}" for name, n in whole[:8])
                + (" …" if len(whole) > 8 else ""))  # fmt: skip
        return
    whole = len(hits.cases) == hits.total
    place.state["search"] = search = {
        "query": query_to(query), "total": hits.total, "at": now(),
        "cases": {case.number: list(case) for case in hits.cases} if whole else {},
        "queue": [] if whole else [query_to(part) for part in split(query, hits)],
    }  # fmt: skip
    collect(diary, search, clock, place.save)
    finish_search(place)


def finish_search(place: Collection) -> None:
    search = place.state["search"]
    found, total = len(search["cases"]), search["total"]
    place.tables()
    say(f"Klart. {cases_text(found)} i {place.folder / 'arenden.csv'}")
    if found != total:
        raise Stop(f"Listan är inte hel: e-diariet räknar till {number_text(total)}. Dela sökningen i mindre delar, till "
                   "exempel ett år i taget.")  # fmt: skip


def now() -> str:
    return f"{datetime.now(timezone.utc):%Y-%m-%d kl. %H.%M} UTC"


def mentioned(number: str, hits: Hits) -> str:
    """What to say of a number the diary does not have."""
    if hits.cases:
        others = ", ".join(case.number for case in hits.cases[:5])
        return f"{number} finns inte som eget ärende i e-diariet, men nämns i {others}."
    return f"{number} finns inte i e-diariet."


def command_case(args: argparse.Namespace) -> None:
    (number,) = case_numbers([args.number])[:1] or [""]
    if not number:
        raise Stop("Ange ett ärendenummer.", USAGE)
    diary = Diary(Net())
    case, facts, documents, hits = retried(diary, lambda: diary.case(number))
    if not facts:
        raise Stop(mentioned(number, hits))
    say(number)
    for label, value in facts.items():
        if value:
            say(f"  {label}: {value}")
    if not documents:
        say(f"Inga handlingar är publicerade i ärendet. De begärs ut hos Ei:s registratur, {REGISTRY}.")
        return
    for document in documents:
        say(f"Handling {document.number} {document.title} ({document.day or 'utan datum'})")
        for shown, _, _ in document.files:
            say(f"    {shown}")
    hidden = unseen([document.number for document in documents])
    if hidden:
        say(f"Inte publicerade, att döma av numren: {hidden}. De begärs ut hos Ei:s registratur, {REGISTRY}.")


def read_cases(path: Path) -> List[str]:
    """The numbers of a list of cases, also after the user has saved it in a spreadsheet with semicolons."""
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        raise Stop(f"{path} går inte att läsa.", USAGE) from None
    heading = text.partition("\n")[0]
    rows = csv.DictReader(io.StringIO(text), delimiter=";" if heading.count(";") > heading.count(",") else ",")
    if "arendenummer" not in (rows.fieldnames or []):
        raise Stop(f"{path} har ingen kolumn arendenummer.", USAGE)
    return case_numbers([row["arendenummer"] or "" for row in rows])


def command_fetch(args: argparse.Namespace) -> None:
    if bool(args.numbers) == bool(args.cases):
        raise Stop("Ange antingen ärendenummer eller --cases med en lista.", USAGE)
    if args.cases:
        path = Path(args.cases).expanduser().resolve()
        numbers = read_cases(path)
        folder = Path(args.folder).expanduser().resolve() if args.folder else path.parent
    else:
        numbers = case_numbers(args.numbers)
        if not args.folder:
            raise Stop("Ange mappen med --folder.", USAGE)
        folder = Path(args.folder).expanduser().resolve() / "e-diarium"
    if not numbers:
        raise Stop("Listan har inga ärenden.", USAGE)
    place, clock, filters = Collection(folder), Clock(args.max_seconds), sorted(set(args.files))
    asked = {"numbers": numbers, "filters": filters, "listed": args.list}
    going = place.state["round"]
    if not going or not going["left"] or any(going[name] != value for name, value in asked.items()):
        going = place.state["round"] = {**asked, "left": list(numbers)}
    place.make()
    diary = Diary(Net())
    while going["left"]:
        number = going["left"][0]
        if clock.out() and clock.moved:
            place.tables()
            raise Stop(f"Inte klart än: {len(numbers) - len(going['left'])} av {cases_text(len(numbers))} genomgångna. Kör "
                       "samma kommando igen, så fortsätter hämtningen.", UNFINISHED)  # fmt: skip
        try:
            fetch_case(diary, place, number, filters, clock, args.list)
        except Stop:
            place.tables()
            raise
        going["left"].pop(0)
        clock.moved = True
        place.save()
    place.tables()
    summary(place, numbers, args.list)


def fetch_case(diary: Diary, place: Collection, number: str, filters: List[str], clock: Clock, listed: bool) -> None:
    """One case: its documents, and the files that are not already in the folder, unless only a list is asked for. A fault in the middle begins the
    case anew, in a new session, and keeps the files that came."""
    before = place.state["cases"].get(number, {"files": []})
    held = {(f["document"], f["place"], f["shown"]): f for f in before["files"]
            if (place.folder / f["path"]).is_file() and (place.folder / f["path"]).stat().st_size == f["bytes"]}  # fmt: skip

    def work() -> None:
        _, facts, documents, _ = diary.case(number)
        known = {"found": bool(facts), "at": now(), "facts": facts, "filters": filters, "listed": listed,
                 "documents": [{"number": d.number, "title": d.title, "day": d.day, "files": len(d.files)} for d in documents],
                 "unseen": unseen([document.number for document in documents]),
                 "left_out": 0, "files": []}  # fmt: skip
        taken = {f["path"].casefold() for f in held.values()}
        for document in documents:
            for index, (shown, kind, address) in enumerate(document.files):
                key = (document.number, index, shown)
                if key not in held and (listed or not wanted_file(shown, filters)):
                    known["left_out"] += 1
                    continue
                if key not in held:
                    if clock.out() and clock.moved:
                        raise Stop(f"Inte klart än: {number} är påbörjat. Kör samma kommando igen, så fortsätter hämtningen.",
                                   UNFINISHED)  # fmt: skip
                    data, sent = diary.file(address)
                    held[key] = store(place.folder, number, document, index, shown, kind, data, sent, taken)
                    place.state["cases"][number] = {**known, "files": [*held.values()]}
                    place.save()
                    clock.moved = True
                known["files"].append(held[key])
        place.state["cases"][number] = known

    retried(diary, work)


def store(folder: Path, number: str, document: Document, index: int, shown: str, kind: str, data: bytes, sent: str,
          taken: set) -> Dict[str, Any]:  # fmt: skip
    name = file_name(document.number, shown, sent or (f"x.{kind}" if kind else ""))
    stem, dot, ending = name.rpartition(".")
    path, copy = f"{number}/{name}", 2
    while path.casefold() in taken:
        path, copy = f"{number}/{stem} ({copy}){dot}{ending}" if dot else f"{number}/{name} ({copy})", copy + 1
    taken.add(path.casefold())
    try:
        (folder / number).mkdir(parents=True, exist_ok=True)
        write(folder / path, data)
    except OSError as error:
        raise Stop(f"Det går inte att skriva {folder / path} ({error.strerror}).", ENVIRONMENT) from None
    return {"document": document.number, "place": index, "title": document.title, "day": document.day, "path": path,
            "shown": shown, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
            "remark": remark(name, data)}  # fmt: skip


def summary(place: Collection, numbers: List[str], listed: bool) -> None:
    cases = {number: place.state["cases"][number] for number in numbers}
    files = [f for case in cases.values() for f in case["files"]]
    if listed:
        some = sum(1 for case in cases.values() if case["documents"])
        say(f"Klart. {cases_text(len(cases))} i {place.folder / 'oversikt.csv'}, varav {number_text(some)} med publicerade "
            "handlingar. Inga filer är hämtade.")  # fmt: skip
    else:
        say(f"Klart. {number_text(len(files))} filer ur {cases_text(len(cases))} i {place.folder}")
    if len(files) <= SHOWN and not listed:
        for item in files:
            say(f"  {item['path']}")
    groups = [
        ("Utan publicerade handlingar", [n for n, c in cases.items() if c["found"] and not c["documents"]]),
        ("Finns inte i e-diariet", [n for n, c in cases.items() if not c["found"]]),
        ("Ingen fil med de orden i namnet", [n for n, c in cases.items() if c["documents"] and not c["files"] and not listed]),
        ("Filer att se upp med", [f["path"] for f in files if f["remark"]]),
    ]
    for heading, items in groups:
        if items:
            say(f"{heading}: {number_text(len(items))} ({', '.join(items[:10])}{' …' if len(items) > 10 else ''})")


def parser() -> argparse.ArgumentParser:
    out = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    commands = out.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="whether a search and a fetch can work here")
    check.add_argument("--folder")
    check.set_defaults(run=command_check)
    classes = commands.add_parser("classes", help="the diary's classes and how many cases each has")
    classes.add_argument("--match", metavar="WORD", help="only classes with this in their name")
    classes.set_defaults(run=command_classes)
    search = commands.add_parser("search", help="find cases; with --folder the whole list is written to a file")
    search.add_argument("--text", help="words that must all be there; word*, \"a phrase\" and -word work")
    search.add_argument("--class", dest="classes", action="append", default=[], metavar="CLASS",
                        help="a code (3.7.1) or words out of the name; may be repeated")  # fmt: skip
    search.add_argument("--status", action="append", default=[], choices=["Öppet", "För avslut", "Avslutat"])
    search.add_argument("--from", dest="first", metavar="YYYY-MM-DD", help="registered on this day or later")
    search.add_argument("--to", dest="last", metavar="YYYY-MM-DD", help="registered on this day or earlier")
    search.add_argument("--folder", help="the folder the user named; the list gets a folder of its own in it")
    search.set_defaults(run=command_search)
    case = commands.add_parser("case", help="one case: its facts, its published documents and their files")
    case.add_argument("number")
    case.set_defaults(run=command_case)
    fetch = commands.add_parser("fetch", help="fetch the published files of one or more cases")
    fetch.add_argument("numbers", nargs="*", metavar="NUMBER")
    fetch.add_argument("--cases", metavar="FILE", help="a list from search instead of numbers")
    fetch.add_argument("--file", dest="files", action="append", default=[], metavar="WORDS",
                       help="only files with all these words in their name; repeated: with any of them")  # fmt: skip
    fetch.add_argument("--list", action="store_true", help="only list what is published in each case, fetch no file")
    fetch.add_argument("--folder", help="the folder the user named")
    fetch.set_defaults(run=command_fetch)
    for command in (search, fetch):
        command.add_argument("--max-seconds", type=float, default=45,
                             help="begin nothing new after this many seconds; the same command then continues")  # fmt: skip
    return out


def main(arguments: Optional[List[str]] = None) -> int:
    if sys.version_info < (3, 9):
        print("Python 3.9 eller senare behövs.", file=sys.stderr)
        return ENVIRONMENT
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):  # a console without å must not turn a finished fetch into a failed one
            stream.reconfigure(errors="backslashreplace")
    args = parser().parse_args(arguments)
    try:
        args.run(args)
    except Stop as stop:
        print(clean(stop, every=True), file=sys.stderr, flush=True)
        return stop.code
    return 0


def _unexpected(kind: Any, error: BaseException, trace: Any) -> NoReturn:
    """A fault in the script itself: where it happened, with a proxy's password removed."""
    import traceback

    print(clean("".join(traceback.format_exception(kind, error, trace)), every=True), file=sys.stderr, flush=True)
    raise SystemExit(FAILED)


if __name__ == "__main__":
    sys.excepthook = _unexpected
    sys.exit(main())
