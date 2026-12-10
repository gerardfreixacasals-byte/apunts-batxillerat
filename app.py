!pip install -q supabase

from supabase import create_client

URL = "https://tumosnbwlrvavrvxralw.supabase.co"
KEY = "sb_publishable_j-InO2PdBoxV2zDW_EyW-g_cUWwc-S7"
supabase = create_client(URL, KEY)

apunts_catala = [
    {
        "Assignatura": "Català",
        "Tema": "1. Sociolingüística",
        "Autor": "Gerard",
        "Contingut": r"""
La **sociolingüística** és la disciplina que estudia l'ús que els parlants fan d'una llengua dins la societat.

---

### 1. Situacions lingüístiques (individu i societat)

* **Monolingüisme:** Ús o coneixement d'una sola llengua.
  * *Individual:* Una persona usa únicament una llengua.
  * *Social:* Una societat usa únicament una llengua en tots els àmbits (ex.: **Islàndia** — islandès).
* **Bilingüisme:** Dues llengües es troben al mateix nivell i s'usen indistintament o alternativament.
  * *Individual:* Ex.: Daniel Day-Lewis (actor/director).
  * *Social:* En un mateix territori la població usa més d'una llengua (ex.: **Suïssa**).
  * *Territorial:* Un territori està dividit en dues àrees lingüístiques (ex.: **Bèlgica** — Nord/Flandes: neerlandès; Sud/Valònia: francès).
* **Plurilingüisme / Multilingüisme:** Ús o coneixement de diverses llengües, tant a nivell **individual** com **social**.

---

### 2. Llengües en contacte i conflicte lingüístic

Quan conviuen diverses llengües en un territori, es produeixen fenòmens de contacte:

* **Influència bidireccional:** Les llengües s'influeixen mútuament (ex.: zones de **Suïssa** on conviuen francès i alemany).
* **Influència unidireccional (superposició lingüística):** La llengua dominant influeix sobre la minoritzada (ex.: a la **Bretanya**, històricament s'hi parlava bretó, però ara hi predomina el francès).

#### El conflicte lingüístic i les seves sortides
Es produeix quan dues llengües conviuen en situació de **desigualtat**. Pot resoldre's de dues maneres:

1. **Normalització lingüística:** Procés per recuperar, protegir i donar presència a la llengua minoritzada perquè tingui un ús normal en tots els àmbits.
   * *Com s'aconsegueix?* Mitjançant **polítiques lingüístiques** (mesures del govern) i **planificació lingüística** (el projecte concret d'aplicació).
2. **Substitució lingüística:** Procés pel qual la llengua minoritzada va perdent parlants i àmbits d'ús fins a ser reemplaçada per la dominant.

---

### 3. Conceptes clau i distincions fonamentals

| Concepte A | Concepte B | Diferència i exemples |
| :--- | :--- | :--- |
| **Llengua minoritzada** | **Llengua minoritària** | **Minoritzada:** rep pressió d'una llengua dominant i està en perill.<br>**Minoritària:** té pocs parlants (oposat a *majoritària*).<br>⚠️ *No són equivalents:* el **danès** és minoritària però no minoritzada. |
| **Bilingüisme** | **Diglòssia** | **Diglòssia:** situació desequilibrada on una **llengua 1** (dominant/prestigi) s'usa en àmbits formals i una **llengua 2** (sense prestigi) en àmbits informals (ex.: el català durant els **Decrets de Nova Planta**). |
| **Normalització** | **Normativització** | **Normalització:** procés polític i social per frenar la substitució.<br>**Normativització:** dotar la llengua de gramàtica i ortografia. |

> **La normativització del català (Pompeu Fabra):**
> 1. *Normes Ortogràfiques* (1913)
> 2. *Gramàtica catalana* (1918)
> 3. *Diccionari General de la Llengua Catalana* (1932) — actualitzat amb el *DIEC* (1996).

<details>
<summary><b>Autoavaluació ràpida (clica per comprovar)</b></summary>
<p><b>1. Quina diferència hi ha entre una llengua minoritària i una de minoritzada?</b><br>
La minoritària té pocs parlants (criteri demogràfic), mentre que la minoritzada pateix la pressió d'una llengua dominant que en redueix l'ús social (criteri polític/social).</p>
<p><b>2. Per què Bèlgica és un exemple de bilingüisme territorial?</b><br>
Perquè el territori està dividit en àrees monolingües diferenciades: Flandes (neerlandès) al nord i Valònia (francès) al sud.</p>
</details>
"""
    },
    {
        "Assignatura": "Català",
        "Tema": "2. Els dialectes del català",
        "Autor": "Gerard",
        "Contingut": r"""
### 1. Classificació general dels dialectes

El **1861**, **Manuel Milà i Fontanals** va dividir el domini lingüístic català en dos grans blocs a partir del **vocalisme àton**:

| Bloc dialectal | Tractament de **a / e** àtones | Tractament de **o / u** àtones |
| :--- | :--- | :--- |
| **Català oriental** | Es neutralitzen en vocal neutra **[ə]** (*panet* [pəˈnɛt], *Peret* [pəˈɾɛt]) | Es neutralitzen en **[u]** (*solet* [suˈlɛt]) |
| **Català occidental** | **No es neutralitzen** (es mantenen diferenciades) | **No es neutralitzen** (es mantenen diferenciades) |

#### Segons el seu origen històric:
* **Dialectes constitutius:** Originats directament de l'evolució del llatí vulgar al nord (*català central, nord-occidental i rossellonès*).
* **Dialectes consecutius:** Formats arran de l'expansió catalana dels segles XIII i XIV (*balear, valencià i alguerès*).

---

### 2. Bloc Oriental
Comprèn l'est del Principat, la Catalunya Nord, les Illes Balears i la ciutat de l'Alguer.

#### A) Català central
* **Subdialectes:** Septentrional de transició (zona nord), barceloní (*bé, oi*), tarragoní (*[ə], [ɔ]*), salat (Costa Brava: *es, sa, ses*) i xipella (transició amb l'occidental).
* **Vocalisme:** 7 vocals tòniques ([a], [ɛ], [e], [i], [ɔ], [o], [u]) i 3 àtones ([ə], [i], [u]).
* **Consonantisme i morfosintaxi:**
  * 1a persona del singular del present d'indicatiu en **-o** pronunciada **[u]** (*jo estudio*).
  * Articles derivats del llatí: *el, la, els, les*.
  * Emmudiment de la **[t]** final dels grups *-nt* i *-lt* (*el sant alt*).

#### B) Català septentrional o rossellonès
*(Terres de la Catalunya Nord; molt influït per l'occità i el francès)*
* **Vocalisme:** 5 vocals tòniques ([a], [e], [i], [o], [u] — sense les obertes [ɛ] ni [ɔ]) i 3 àtones ([ə], [i], [u]). La **o tònica** es pronuncia **[u]** (*cançó* $\rightarrow$ [kənˈsu]).
* **Consonantisme i morfosintaxi:**
  * Desaparició de la *d* epentètica en els grups *-lr-* i *-nr-* (*molre, penre*).
  * Emmudiment de la **-r** a final de paraula (*anar* $\rightarrow$ *anà*).
  * Verb **ser** com a auxiliar en temps compostos (*Ets arribat?*).
  * Negació només amb **pas**, sense *no* (*Ho veig pas*).
  * 1a persona del present d'indicatiu en **-i** (*Jo perdi*).
  * Canvi de gènere d'algunes paraules (*el sang*).
* **Lèxic:** *eixir*, *votura* (cotxe, del fr. *voiture*), *veire* (got, del fr. *verre*), *gara* (estació, del fr. *gare*).

#### C) Balear *(mallorquí, menorquí, eivissenc)*
* **Vocalisme:** Presència de vocal neutra **[ə] en posició tònica** (*abella* [əˈbəʎə]). Caiguda de la **-a** final en esdrúixoles acabades en *-ia* (*històri* per *història*).
* **Consonantisme i morfosintaxi:**
  * Distinció fonètica entre **[v]** i **[b]** (*va bé*).
  * Emmudiment de la **-r** final en monosíl·labs (*cor*).
  * 1a i 2a persona del plural del present d'indicatiu (verbs en *-ar*) acabades en **-am** i **-au** (*nosaltres ajudam i vosaltres ajudau*).
  * **Article salat:** *es, sa, ses*.
  * Emmudiment de la **-o** a la 1a persona del singular del present d'indicatiu (*jo port*).
* **Lèxic:** *nin/nina* (nen), *allot/allota* (noi), *capell* (barret), *ca* (gos), *besada* (petó), *hora baixa* (tarda), *idò* (doncs), *granera* (escombra).

#### D) Alguerès *(ciutat de l'Alguer, Sardenya)*
* **Vocalisme:** 7 tòniques i 3 àtones: **[a], [i], [u]** (la *e* àtona passa a **[a]**: *vinagre* $\rightarrow$ *vinagra*).
* **Consonantisme i morfosintaxi:**
  * **Rotacisme:** Les consonants *-d-* i *-l-* intervocàliques passen a **-r-** (*vida* $\rightarrow$ *vira*, *vela* $\rightarrow$ *vera*).
  * Emmudiment de la **-o** a la 1a persona del singular (*jo port*).
  * Articles **lo / los** en lloc de *el / els* (*lo pare*).
  * Present d'indicatiu del verb *ser*: *jo só, tu ses, ell és, nos sem, vos seu, ells són*.
* **Lèxic:** *gonella* (faldilla), *sidaro* (tresor), *assai* (bastant, del fr. *assez*), *ecco* (vet aquí).

---

### 3. Bloc Occidental
Comprèn les comarques occidentals del Principat, el Principat d'Andorra i el País Valencià.

#### A) Català nord-occidental
* **Subdialectes:** Ribagorçà, pallarès, tortosí i lleidatà.
* **Vocalisme:** 7 tòniques i 5 àtones ([a], [e], [i], [o], [u]). La **o àtona inicial** sovint es pronuncia **[aw]** (*ocell* $\rightarrow$ *aucell*).
* **Consonantisme i morfosintaxi:**
  * 1a persona del present d'indicatiu en **-o** (*jo estudio*).
  * Articles **lo / los** en lloc de *el / els*.
  * Present de subjuntiu acabat en **-e** (*que ell cante*).
  * Plurals en **-ns** (*jove* $\rightarrow$ *jovens*).
* **Lèxic:** *moixó* (ocell), *mansana* (poma), *granera* (escombra).

> **Exemple il·lustratiu (Nord-occidental):**
> *"Jo estudio amb lo xic de Carles. Espero que ell cante a los jovens. Me dic lo moixó que menja la mansana, a la granera."*

#### B) Valencià
* **Subdialectes:** Valencià septentrional, valencià meridional i apitxat.
* **Vocalisme:** 7 vocals tòniques i 5 àtones ([a], [e], [i], [o], [u]).
* **Consonantisme i morfosintaxi:**
  * Noms de persona **sense article** (*Joan*).
  * Ús del **passat simple sintètic** (*cantí*) en lloc del perifràstic (*va cantar*).
  * Es pronuncien les consonants finals **-r** (*carrer*), **-nt** (*sant*) i **-lt**.
  * 1a persona del singular del present d'indicatiu acabada en **-e** (*pense*).
  * Demostratius: **este, eixe, aquell**.
  * Pronoms febles: **mos** en lloc de *ens*.
  * Imperfet de subjuntiu acabat en **-era / -ara** (*volguera*).
  * Numerals: **dèsset, díhuit, dèneu**.
  * Caiguda de la **-d-** intervocàlica (*vegada* $\rightarrow$ *vegà*, plural *vegades*).
* **Lèxic:** *furtar* (robar), *creïlla* (patata), *vesprada* (tarda).

> **Exemple il·lustratiu (Valencià):**
> *"Joan cantí al carrer del sant. Pense que eixe xicotet mos volguera díhuit vegà furtar la creïlla esta vesprada?"*

<details>
<summary><b>Autoavaluació ràpida (clica per comprovar)</b></summary>
<p><b>1. Quin tret diferencia l'alguerès de la resta del bloc oriental en el vocalisme àton?</b><br>
Que les vocals àtones són [a], [i], [u] en lloc de [ə], [i], [u] (la <i>e</i> àtona passa a [a]: <i>vinagra</i>).</p>
<p><b>2. Com es distingeix ràpidament el nord-occidental del valencià a la 1a persona del present d'indicatiu?</b><br>
El nord-occidental acaba en <b>-o</b> (<i>jo estudio</i>) i el valencià en <b>-e</b> (<i>jo pense</i>).</p>
</details>
"""
    },
    {
        "Assignatura": "Català",
        "Tema": "3. Categories gramaticals: El substantiu",
        "Autor": "Gerard",
        "Contingut": r"""
### 1. Classificació semàntica del substantiu

* **Comú:** Designa éssers o objectes d'una mateixa classe (*noi*).
  * **Concret:** Es percep pels sentits (*llibre*).
    * *Comptable:* Es pot comptar per unitats. Pot ser **individual** (*soldat*) o **col·lectiu** (*exèrcit*).
    * *No comptable:* No es pot comptar per unitats (*aigua, farina*).
  * **Abstracte:** Designa idees, sentiments o qualitats (*amistat*).
* **Propi:** Identifica un ésser o lloc únic.
  * *Topònim* (lloc): **Torelló**.
  * *Antropònim* (persona): **Ricard**.
  * *Zoònim* (animal): **Cugurí** (gos).
  * *Hipocorístic* (forma afectuosa/abreujada): **Adriano** $\rightarrow$ **Adri**.
  * *Sobrenom*: **"Matareyes"**.
* *(També es distingeix entre substantius **animats** —persones i animals— i **inanimats**).*

---

### 2. El gènere

* **Flexió regular (masculí / femení):** *nen / nena*, *alumne / alumna*, *gall / gallina*, *heroi / heroïna*, *psicòleg / psicòloga*, *emperador / emperadriu*.

#### Casos especials de gènere

| Tipus | Definició | Exemples |
| :--- | :--- | :--- |
| **1. Heterònims** | L'oposició de gènere es fa amb paraules d'arrel diferent. | *toro / vaca*, *cavall / euga*, *ase / somera*, *pare / mare* |
| **2. Comuns quant al gènere** | Mateixa forma per a masculí i femení; el determinant o l'adjectiu marca el gènere. | *el ciclista francès / la ciclista francesa* |
| **3. Ambigus quant al gènere** | Admeten tots dos gèneres amb el **mateix significat**. | *el mar / la mar* |
| **4. Homònims** | Mateix significant però **significats diferents** segons el gènere. | *el còlera* (malaltia) $\neq$ *la còlera* (ràbia)<br>*el pols* (batec) $\neq$ *la pols* (terra)<br>*un editorial* (article) $\neq$ *una editorial* (empresa) |
| **5. Epicens** | Tenen un únic gènere gramatical tant per al mascle com per a la femella. | *la pantera*, *un elefant*, *un personatge* |

#### Errors de gènere, apòstrof i concordança
* **6. Errors freqüents de gènere** *(truc: sovint tenen el gènere oposat al castellà)*:
  * **Masculins:** *el senyal*, *el pendent*.
  * **Femenins:** *una anàlisi*, *la síndrome* (és femení en català!).
* **7. L'apòstrof (*el / la*):**
  * Davant de vocal o *h* muda s'apostrofa (*l'illa*, *l'ungla*), **excepte** davant de *i / u* àtones en femení (*la Isabel*, *la universitat*).
* **8. Concordança:** Quan un adjectiu acompanya dos substantius de gènere diferent, concorda en masculí plural (o amb el més proper): *La camisa i el jersei nous / noves*.

---

### 3. El nombre (formació del plural)

* **Aguts (masculins) acabats en -s, -ç, -x, -ix, -tx:** Afegeixen **-os** (doble *ss* si la *s* és sorda).
  * Ex.: *cas* $\rightarrow$ *casos*, *empatx* $\rightarrow$ *empatxos*.
* **Plans acabats en -s, -x:** Afegeixen **-s**.
  * Ex.: *apèndix* $\rightarrow$ *apèndixs*.
* **Plurals dobles (mots acabats en -sc, -st, -xt, -ig):** Admeten tant **-s** com **-os**.
  * Ex.: *bosc* $\rightarrow$ *boscs / boscos*, *desig* $\rightarrow$ *desigs / desitjos*.
* **Invariables:** Mateixa forma per al singular i el plural.
  * Ex.: *el llapis / els llapis*, *el cactus / els cactus*.
* **Singularia tantum:** Només s'usen en singular.
  * Ex.: *la salut*, *el nord*.
* **Pluralia tantum:** Només s'usen en plural.
  * Ex.: *els queviures*, *les tisores*, *les ulleres*.

<details>
<summary><b>Autoavaluació ràpida (clica per comprovar)</b></summary>
<p><b>1. Quina diferència hi ha entre un substantiu ambigu i un d'homònim?</b><br>
L'ambigu manté el mateix significat en masculí i femení (<i>el mar / la mar</i>), mentre que l'homònim canvia de significat segons el gènere (<i>el pols / la pols</i>).</p>
<p><b>2. Per què s'escriu <i>l'ungla</i> però <i>la universitat</i>?</b><br>
Perquè l'article femení <i>la</i> no s'apostrofa davant de <i>i</i> o <i>u</i> àtones (en <i>ungla</i> la <i>u</i> és tònica; en <i>universitat</i> és àtona).</p>
</details>
"""
    }
]

supabase.table("Apunts 1r batxillerat").insert(apunts_catala).execute()
print("✅ Els 3 temes de Català s'han pujat correctament!")
Prem el botó Play (▶) directament sense modificar res.

Si et torna a sortir qualsevol avís vermell, copia'm les 3 o 4 línies del missatge d'error de Colab i ho mirem al moment.
