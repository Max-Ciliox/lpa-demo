import streamlit as st

# 1. SEITEN-KONFIGURATION & HESSISCHES FARBDESIGN (BRANDING)
st.set_page_config(
    page_title="LPA Hessen - KI-Assistenzsystem",
    page_icon="🏛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS für das offizielle Hessische Landesdesign
# Primärfarbe: Hessen-Blau (#003366)
# Akzentfarbe: Hessen-Rot/Orange (#E30613)
# Hintergrund: Ein professionelles, helles Behörden-Grau (#F5F7FA)
st.markdown("""
<style>
/* Haupt-Hintergrund und Textfarben */
.stApp {
    background-color: #F5F7FA;
    color: #1A1A1A;
}

/* Header-Styling */
.main-title {
    color: #003366;
    font-family: 'Helvetica Neue', Arial, sans-serif;
    font-weight: 700;
    margin-bottom: 5px;
}
.sub-title {
    color: #555555;
    font-size: 1.1rem;
    margin-bottom: 25px;
}

/* Sidebar-Styling */
[data-testid="stSidebar"] {
    background-color: #003366;
    color: white;
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] p, [data-testid="stSidebar"] span {
    color: white !important;
}

/* Tab-Design anpassen */
button[data-baseweb="tab"] {
    font-size: 1.1rem;
    font-weight: 600;
    color: #555555 !important;
}
button[aria-selected="true"] {
    color: #003366 !important;
    border-bottom-color: #E30613 !important;
    border-bottom-width: 3px !important;
}

/* Infoboxen & Warnungen (Hessisch akzentuiert) */
.stAlert {
    border-left: 5px solid #E30613 !important;
    background-color: white !important;
    border-radius: 4px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

/* Demo-Banner */
.demo-banner {
    background-color: #E30613;
    color: white;
    font-weight: 600;
    padding: 8px 16px;
    border-radius: 4px;
    text-align: center;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# 2. DEMO-BANNER (WICHTIG FÜR DEN ONLINE-BETRIEB)
st.markdown(
    '<div class="demo-banner">⚠️ UI-DEMO — Keine echten Daten eingeben! '
    'Diese Online-Instanz ist ohne KI-Backend (Ollama) und ohne Anbindung an das DMS 4.0.</div>',
    unsafe_allow_html=True
)

# 3. SIDEBAR (BEHÖRDEN-NAVIGATION & VERBINDUNGSSTATUS)
with st.sidebar:
    # Logo als Inline-Element statt externer URL (online-tauglich)
    st.markdown("<h1 style='font-size: 1.8rem;'>🏛 LPA-Portal</h1>", unsafe_allow_html=True)
    st.write("---")
    st.subheader("Systemstatus (Demo)")

    # Visuelles Feedback über den (simulierten) Status der KI-Infrastruktur
    st.success("🟢 Ollama ist aktiv *(simuliert)*")
    st.info("🤖 Modell: `qwen2.5-coder:7b` *(simuliert)*")

    st.write("---")
    st.caption("Datenschutzkonformes Assistenzsystem der hessischen Landesverwaltung. "
               "In dieser Demo-Bereitstellung läuft die App NICHT auf Landes-Infrastruktur – "
               "bitte keine persönlichen oder dienstlichen Daten eingeben.")

# 4. HAUPTBEREICH & HEADER
st.markdown('<h1 class="main-title">🏛 KI-Assistenzsystem Landesprüfungsamt</h1>',
            unsafe_allow_html=True)
st.markdown('<p class="sub-title">Intelligente Unterstützung für Anerkennungsverfahren, '
            'Wissensmanagement und administrative Recherche im Land Hessen.</p>',
            unsafe_allow_html=True)

# 5. TAB-STRUKTUR (Die drei Kern-Module)
tab_ocr, tab_chat, tab_search = st.tabs([
    "🔍 Dokumentenprüfung (OCR)",
    "📚 Interner Wissens-Chat",
    "🌐 Intelligente Web-Recherche"
])

# --- TAB 1: DOKUMENTENPRÜFUNG ---
with tab_ocr:
    st.subheader("Automatisierte Prüfung von Nachweisen")
    st.info("Dieses Modul extrahiert Daten aus eingereichten PDFs oder Bildscans (z.B. "
            "Pflegedienstnachweisen) und prüft sie gegen die gesetzlichen Mindestfristen "
            "(30-Tage-Regel). **In dieser Demo werden keine Dateien analysiert.**")

    col_upload, col_result = st.columns([1, 1])

    with col_upload:
        st.markdown("### 📥 Dokumenten-Upload")
        uploaded_file = st.file_uploader(
            "Ziehe den Nachweis hierher (PDF, PNG, JPG)",
            type=["pdf", "png", "jpg", "jpeg"]
        )
        if uploaded_file is not None:
            st.success(f"Datei '{uploaded_file.name}' erfolgreich geladen! "
                       "*Im echten System würde jetzt die lokale OCR-Analyse starten.*")
            st.button("Analyse starten", type="primary", disabled=True)
            st.caption("🔒 In der echten Version führt dieser Button eine Analyse "
                       "ausschließlich auf der lokalen KI-Infrastruktur aus.")

    with col_result:
        st.markdown("### 📊 Ausgelesene Stammdaten")
        # Beispiel-Tabelle zur Demonstration im Fachbereich
        demo_data = {
            "Datenfeld": ["Name", "Vorname", "Startdatum", "Enddatum",
                          "Fehltage", "Effektive Tage"],
            "Ergebnis (Beispieldaten)": ["Mustermann", "Max", "01.09.2023",
                                          "30.11.2023", "12", "67"]
        }
        st.table(demo_data)
        st.caption("*Beispieldaten für die UI-Präsentation – keine echte Extraktion.*")

# --- TAB 2: WISSENS-CHAT ---
with tab_chat:
    st.subheader("Lokaler Wissensassistent für Prüfungsordnungen")
    st.info("Durchsuche interne Beschlüsse, die ÄApprO, Erlasse des Ministeriums und Altfälle "
            "über die integrierte, datenschutzkonforme Vektor-Datenbank. "
            "**In dieser Demo antwortet ein simulierter Assistent ohne echte Recherche.**")

    # Chat-Historie initialisieren
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Standard-Begrüßung anzeigen
    if not st.session_state.messages:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Guten Tag. Ich bin Ihr lokaler Wissensassistent für das hessische "
                       "Prüfungsrecht. Wie kann ich Sie heute bei einer rechtlichen "
                       "Fragestellung oder Fallprüfung unterstützen? "
                       "*(Demo-Antwort, keine echte Recherche.)*"
        })

    # Chat-Verlauf darstellen
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Benutzereingabe
    if prompt := st.chat_input("Frage zu Approbationsordnungen, Erlassen oder anabin eingeben..."):
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Simulierte Demo-Antwort (kein echtes KI-Backend verfügbar)
        response = (f"*Simulierte Demo-Antwort auf Ihre Frage: '{prompt}'. "
                    "Im echten System würde hier die lokale Vektordatenbank (RAG) "
                    "mit ÄApprO, Erlassen und Altfällen antworten.*")

        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

# --- TAB 3: WEB-RECHERCHE ---
with tab_search:
    st.subheader("Sichere und anonyme Web-Recherche")
    st.info("Recherchiere anonym und geschützt auf offiziellen Portalen wie der "
            "anabin-Datenbank oder ausländischen Universitätsregistern, ohne digitale Spuren "
            "der Behörde zu hinterlassen. **In dieser Demo wird keine echte Suche ausgeführt.**")

    search_query = st.text_input(
        "Suchbegriff oder Universitätsname eingeben (z.B. 'Universität Riga ECTS'):"
    )

    if st.button("Geschützte Suche ausführen", type="primary") and search_query:
        st.markdown("### 🌐 Suchergebnisse")
        st.warning("**Demo-Modus:** Im echten System filtert das Suchmodul im Hintergrund "
                   "alle behördlichen IP-Adressen, und die Ergebnisse werden hier bereinigt "
                   "dargestellt. Diese Online-Demo führt aus Datenschutzgründen keine "
                   "Suchanfragen aus.")
        st.markdown(f"🔍 *Ergebnisse für: '{search_query}' – (Demo: keine Suchanfrage "
                    "ausgeführt.)*")
