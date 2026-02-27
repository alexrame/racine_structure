<link rel="stylesheet" href="style.css">

<!-- ==================== PAGE 1: COVER PAGE ==================== -->
<div class="page cover-page">

<div class="cover-top">
  <div class="cover-left">
    <div class="logo">RACINES</div>
    <p class="company-info">
      RACINE STRUCTURE - SAS<br>
      BET Structure Éco-conception<br>
      49, rue de Buzenval<br>
      75020 PARIS 20<br>
      <a href="mailto:contact@racine-structure.fr">contact@racine-structure.fr</a><br>
      <a href="http://racine-structure.fr">racine-structure.fr</a><br>
      (+33) 06 22 1 22 60 1<br>
      N°SIRET : 988 714 044 00019<br>
      N°TVA : FR96988714044
    </p>
  </div>
  <div class="cover-right">
    <p class="doc-type">PROPOSITION D'HONORAIRES<br>Conception Structure</p>
  </div>
</div>

<div class="cover-center">
  <h1 class="project-title">{{ projet.titre }}</h1>
  <p class="project-subtitle">CONCEPTION STRUCTURE</p>
  <hr class="title-rule">
  <p class="project-address">
    {{ projet.type }}<br>
    {{ projet.adresse }}<br>
    {{ projet.ville }}
  </p>
</div>

<div class="cover-bottom">
  <table class="info-table">
    <tr><td class="info-label">OBJET</td><td>{{ objet }}</td></tr>
    <tr><td class="info-label">LIEU</td><td>{{ projet.ville }}</td></tr>
    <tr><td class="info-label">MAÎTRISE D'OUVRAGE</td><td>{{ maitrise_ouvrage }}</td></tr>
    <tr><td class="info-label">DESTINATAIRE 1</td><td>{{ destinataire1 }}</td></tr>
    <tr><td class="info-label">DESTINATAIRE 2</td><td>{{ destinataire2 }}</td></tr>
    <tr><td class="info-label">DATE</td><td>{{ date_short }}</td></tr>
    <tr><td class="info-label">RÉDACTION / RELECTURE</td><td>{{ redaction }}</td></tr>
  </table>
</div>

</div>

<!-- ==================== PAGE 2: PRÉSENTATION + CONTEXTE ==================== -->
<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<h2>PRÉSENTATION</h2>

<p>RACINES est un bureau d'études structures mixtes, spécialisé en éco-conception des bâtiments.<br>
L'approche de la conception structurelle et constructive est responsable, frugale et pérenne.<br>
La durabilité s'inscrit dans le respect du contexte socio-environnemental du projet architectural,
mais aussi dans la durabilité du bâti.<br>
S'entourer d'un bureau d'études structure et construction, c'est s'entourer de tranquilité d'esprit et de s'assurer que
l'ensemble des risques liés au projet est environné avant que le chantier ne démarre.<br>
C'est une manière de maîtriser son budget et de limiter au mieux le risque (temps et argent) lié
aux aléas du chantier.</p>

<hr class="section-rule">

<h2>CONTEXTE DU PROJET</h2>

<p>Dans le cadre d'un projet de {{ projet.type_lower }} à {{ projet.ville_sans_cp }}, RACINES est contactée pour
réaliser une mission de Conception Structure et Construction avec les agences {{ destinataire1 }}
et {{ destinataire2 }}.</p>

<p><strong>Les études de conception décrites dans cette proposition d'honoraires portent sur :</strong></p>

{{ scope_md }}

<hr class="section-rule">

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 1/{{ total_pages }}</span>
</p>
</div>

<!-- ==================== PAGE 3: MATÉRIAUX + PLANNING ==================== -->
<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<h2>MATÉRIAUX</h2>

<p>RACINES possède une solide expérience dans différents types de matériaux structurels et s'assurera de proposer
les solutions structurelles (matériaux et conception structurelle) les plus adaptées au contexte du projet :<br>
-cohérence par rapport au planning prévisionnel,<br>
-cohérence par rapport au budget,<br>
-cohérence par rapport au projet architectural global.</p>

<p>Par son approche plurielle d'ingénierie des structures et d'architecture, RACINES s'inscrit dans une compréhension
à la fois générale liée à la conception de structures, que particulière pour le soin du détail constructif.<br>
RACINES a dans son ADN la capacité de répondre à des structures en Bois, en Pierre, en Béton armé, en Acier, en Terre
ou en techniques mixtes et complexes.</p>

<hr class="section-rule">

<h2>PLANNING PRÉVISIONNEL</h2>

<p>{{ planning_text }}</p>

<hr class="section-rule">

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 2/{{ total_pages }}</span>
</p>
</div>

<!-- ==================== PAGE 4: DEVIS ==================== -->
<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<div class="devis-header">
  <div class="devis-left">
    <p class="company-info-small">
      RACINE STRUCTURE - SAS<br>
      BET Structure Éco-conception<br>
      49, rue de Buzenval<br>
      75020 PARIS 20<br>
      <a href="mailto:contact@racine-structure.fr">contact@racine-structure.fr</a><br>
      <a href="http://racine-structure.fr">racine-structure.fr</a><br>
      (+33) 06 22 1 22 60 1<br>
      N°SIRET : 988 714 044 00019<br>
      N°TVA : FR96988714044
    </p>
  </div>
  <div class="devis-right">
    <p>DESTINATAIRE : {{ destinataire.nom }}<br>
    {{ destinataire.societe }}<br>
    <a href="mailto:{{ destinataire.email }}">{{ destinataire.email }}</a><br>
    {{ destinataire.telephone }}</p>
  </div>
</div>

<p class="devis-meta">
  DEVIS N° : {{ devis_no }}<br>
  DATE : {{ date_short }}<br>
  VALABLE JUSQU'AU : {{ valid_until_short }}
</p>

<table class="devis-table">
  <tr>
    <th class="devis-th-left">DÉTAIL DES PRESTATIONS</th>
    <th class="devis-th-right">FORFAIT (H.T.)</th>
  </tr>
</table>

{% for prestation in prestations %}
<div class="prestation-block">
  <div class="prestation-header">
    <strong>{{ prestation.titre }}</strong>
    <span class="prestation-price">{{ prestation.prix_display }}</span>
  </div>
</div>

{{ prestation.details_md }}

{% endfor %}

<hr class="section-rule">

{% for inclus_item in inclus %}
<div class="inclus-line">
  <strong>{{ inclus_item.label }}</strong>
  <span class="inclus-value">{{ inclus_item.value }}</span>
</div>
{% endfor %}

<hr class="section-rule">

<div class="totals-block">
  <div class="total-line"><span>SOUS-TOTAL H.T. :</span><span class="total-value">{{ "%.2f"|format(subtotal) }} €</span></div>
  <div class="total-line"><span>TVA ({{ tva_pct }}%) :</span><span class="total-value">{{ "%.2f"|format(tva) }} €</span></div>
  <div class="total-line total-final"><span>TOTAL T.T.C. :</span><span class="total-value">{{ "%.2f"|format(grand_total) }} €</span></div>
</div>

<hr class="section-rule">

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 3/{{ total_pages }}</span>
</p>
</div>

<!-- ==================== PAGE 5: CONDITIONS + LIVRABLES + ACCEPTATION ==================== -->
<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<h2>CONDITIONS DE PAIEMENT</h2>

<p>{{ conditions_paiement }}</p>

<hr class="section-rule">

<h2>CONDITIONS D'INTERVENTION</h2>

<p>{{ conditions_intervention }}</p>

<hr class="section-rule">

<h2>ÉLÉMENTS CONNUS A DATE</h2>

<p>Cette offre se base, notamment, sur les éléments suivants :</p>

{{ elements_connus_md }}

<hr class="section-rule">

<h2>LIVRABLES</h2>

{{ livrables_md }}

<hr class="section-rule">

<h2>MISSIONS EN OPTION</h2>

<p>{{ missions_option_intro }}</p>

{% for mission in missions_option %}
**{{ mission.titre }}**

{{ mission.details_md }}

{% endfor %}

<hr class="section-rule">

<h2>ACCEPTATION DE LA PROPOSITION</h2>

<p>À :<br>
Le :<br>
Nom de la personne morale/physique :<br>
Signature, précédée de la mention "Lu et approuvé, bon pour accord"</p>

<hr class="section-rule">

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 4/{{ total_pages }}</span>
</p>
</div>

<!-- ==================== PAGES 6-8: CONDITIONS GÉNÉRALES DE VENTE ==================== -->
<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<h2>CONDITIONS GÉNÉRALES DE VENTE</h2>

<hr class="section-rule">

<h3>0/ DÉFINITIONS</h3>

<p>-"Le Bureau d'Etudes" désigne l'entreprise RACINE STRUCTURE,<br>
-"La Maîtrise d'Ouvrage" désigne la personne physique ou morale destinataire finale du projet,<br>
-"La Clientèle" désigne la personne morale ou physique ayant signé la présente proposition d'honoraires,<br>
-"L'Architecte" désigne l'agence d'architecture mandatée,<br>
-"La Maîtrise d'Oeuvre" désigne l'ensemble des Bureaux d'études et Architectes participant à la conception du projet,<br>
-"L'Entreprise" désigne l'entreprise en charge des travaux d'exécution.</p>

<h3>1/ LE BUREAU D'ÉTUDES RACINE STRUCTURE</h3>

<p>RACINES est un bureau d'études STRUCTURE, spécialisé en éco-conception. Le bureau d'études RACINES dispose des
qualifications intellectuelles et techniques afin de réaliser les prestations commandées suivant les règles et normes en vigueur.</p>

<h3>2/ ACCEPTATIONS CONDITIONS</h3>

<p>Les conditions suivantes s'appliqueront aux relations contractuelles entre le bureau d'études RACINE STRUCTURE et la Clientèle
après la signature de la proposition d'honoraires établie par le bureau d'études RACINE STRUCTURE suivie par la mention
« LU ET APPROUVE, BON POUR ACCORD ».<br>
En application de l'ARTICLE 1103 du code civil, les présentes conditions générales font la loi des parties mentionnées ci-dessus.<br>
La Clientèle déclare expressément avoir la capacité juridique de s'engager au titre des conditions générales.</p>

<h3>3/ CONDITIONS D'EXÉCUTION</h3>

<p>Les missions d'études sont réalisées conformément aux normes françaises et européennes (EUROCODES) et les documents
techniques unifiés (DTU). L'évolution des normes et réglementation sera à prendre en compte lors des différentes phases de la
réalisation des projets confiés au bureau d'études RACINE STRUCTURE.<br>
Dans le cas où les documents du marché communiqués au bureau d'études RACINE STRUCTURE ne répondent pas aux normes,
RACINE STRUCTURE procédera au refus, à l'information et/ou au conseil de la Clientèle afin de trouver des mesures correctives
et réglementaires.<br>
L'exécution des études sera effectuée exclusivement selon les missions indiquées dans les propositions commerciales.<br>
Un avenant sera conclu entre les parties dans le cas d'études supplémentaires ou complémentaires afin de fixer les coûts unitaires
ou forfaitaires.<br>
Les modifications de conception des ouvrages seront prises en compte dans des propositions commerciales supplémentaires.<br>
Le bureau d'études RACINE STRUCTURE ne peut être tenu responsable :<br>
- pour une erreur de conception de la Maîtrise d'OEuvre ou de l'Architecte,<br>
- pour une erreur que le Bureau de Contrôle n'a pas indiquée dans son rapport initial ou dans ses avis de chantier (si présence de
Bureau de Contrôle sur l'opération)<br>
- pour une erreur du BET Géotechnique<br>
- pour une erreur de transmission de côtes ou d'implantation<br>
En cas de transmission de documents, nécessitant par la suite une nouvelle transmission avec modification, le bureau d'études
RACINE STRUCTURE se réserve le droit de transmettre un devis pour prendre en compte ces nouvelles demandes.</p>

<h3>4/ OBLIGATIONS DE LA CLIENTÈLE</h3>

<p>La Clientèle s'engage :<br>
- à payer les factures émises par le bureau d'études RACINE STRUCTURE à réception suivant le délai de paiement prévu au devis,<br>
- à ne pas s'immiscer dans les études,<br>
- à s'adresser pour toute question ou observation à la personne responsable de projet,<br>
- à répondre aux demandes du bureau d'étude,<br>
- à ne pas cacher d'éléments connus au bureau d'étude,<br>
En cas de défaillance de la Clientèle dans son rôle de conduite de travaux, le bureau d'études RACINE STRUCTURE se réserve le
droit de surseoir à l'exécution de ses études pour sauvegarder la bonne marche de sa société et la pérennité de celle-ci.</p>

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 5/{{ total_pages }}</span>
</p>
</div>

<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<h2>CONDITIONS GÉNÉRALES DE VENTE</h2>

<hr class="section-rule">

<h3>5/ DIFFUSION / RÉCEPTION</h3>

<p>Les études seront transmises :<br>
- soit par e-mail<br>
- soit avec un lien de téléchargement<br>
- soit par courrier postal (la demande de la Maîtrise d'Ouvrage devra être effectuée avant l'établissement du devis).<br>
Les formats informatiques établis par le bureau d'études RACINE STRUCTURE sont : PDF et DWG (autre format sur demande).<br>
La diffusion des études est acceptée 15 jours après la diffusion de manière tacite par la Clientèle, l'Architecte, la Maîtrise
d'Ouvrage et le Bureau de Contrôle si aucune observation n'est faite dans ce délai.<br>
L'établissement d'un dossier des ouvrages exécutés (DOE) pourra être établi en fin d'études sans réserve.<br>
Cette mission fera l'objet d'une proposition commerciale complémentaire (si non incluse au devis).</p>

<h3>6/ CONTRAT</h3>

<p>La signature du devis vaut acceptation ferme et définitive des prestations précitées ainsi que le montant indiqué et le règlement
des acomptes avant le début des études.<br>
Dans le cas de force majeure conformément à l'ARTICLE 1231-1 du code civil, les parties ne sont nullement responsables de
l'inexécution, des manquements ou des retards dans la réalisation des obligations conclues.<br>
Ces obligations sont donc suspendues. Si la durée de la force majeure perdure plus de 30 jours, le contrat sera résilié entre les
parties sans remboursement des sommes déjà réglées. Cette résiliation de contrat ne peut en aucun cas être fautive.</p>

<h3>7/ RÉSILIATION</h3>

<p>En cas d'inexécution de ses obligations par l'une des parties, le contrat pourra être résilié par le créancier de l'obligation
inexécutée, huit jours après mise en demeure par lettre recommandée avec accusé de réception restée sans effet, sans préjudice
des dommages-intérêts qui pourraient être réclamés à la partie défaillante.<br>
Si les études ont déjà débuté, les sommes perçues par le bureau d'études, à ce titre, lui resteront acquises.</p>

<h3>8/ PRIX / PAIEMENT</h3>

<p>Les prix des prestations est expressément indiqué sur la proposition d'honoraires.<br>
Ces prix sont nets, TVA incluse, et payables en euros.<br>
La Clientèle s'oblige à verser à RACINE STRUCTURE un acompte dont le montant est défini au sein du Contrat.<br>
La Clientèle s'oblige à payer toute facture émise par RACINE STRUCTURE dans un délai de trente (30) jours courant à compter de
la date d'émission de la facture, sous réserve des dispositions contraires prévues au sein du Contrat.<br>
En cas d'accord de paiement échelonné entre les Parties, le non-paiement d'une seule échéance entraînera de plein droit et à la
seule initiative de RACINE STRUCTURE la déchéance du terme.<br>
Toute somme non payée à son échéance, au paiement de pénalité de retard, calculée sur la base du taux de onze virgule soixante-treize pour
cent (11.73%) par mois de retard ainsi qu'au paiement d'une indemnité forfaitaire pour frais de recouvrement d'un montant de
quarante euros (40€). Ces pénalités courent dès le jour suivant la date de règlement portée sur la facture et jusqu'au jour du
paiement effectif sachant que tout mois commencé est dû dans son entier.<br>
Le défaut de paiement à l'échéance entrainera, après l'envoi d'un courrier de mise en demeure par RACINE STRUCTURE à la
Clientèle, l'exigibilité immédiate de toutes les sommes restant dues par ce dernier et l'exigibilité à titre de clause pénale d'une
indemnité égale à quinze pour cent (15%) du montant des sommes dues, outre les intérêts et pénalités prévus à l'article 4.4 ainsi
que les frais judiciaires éventuels. En cas de défaut du paiement convenu et fixé sur la facture, le bureau d'études RACINE
STRUCTURE se réserve le droit de suspendre la réalisation des études sans préavis jusqu'au règlement des sommes dues.<br>
La Clientèle ne sera pas autorisée à retenir ou différer le paiement de toute somme due à RACINE STRUCTURE même en cas de
litige ou de réclamation.<br>
De même, RACINE STRUCTURE ne sera pas tenue de procéder à l'exécution des Services commandés par la Clientèle si celle-ci
ne lui en paye pas le prix en totalité ou en partie, dans les conditions et selon les modalités stipulées, sans préjudice de ses autres
droits et actions.<br>
Le Contrat pourra prévoir la fourniture par la Clientèle d'une garantie de paiement des Services agréée par un établissement
bancaire désigné. A défaut de fourniture d'une telle garantie, le Contrat sera résilié de plein droit selon les formalités prévues.</p>

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 6/{{ total_pages }}</span>
</p>
</div>

<div class="page">
<div class="page-header">
  <div class="logo-small">RACINES</div>
  <div class="header-center">{{ projet.adresse }}<br>{{ projet.ville }}</div>
  <div class="header-right">PROPOSITION D'HONORAIRES<br>MISSION STRUCTURE</div>
</div>
<hr class="section-rule">

<h2>CONDITIONS GÉNÉRALES DE VENTE</h2>

<hr class="section-rule">

<h3>9/ PROPRIÉTÉ INTELLECTUELLE</h3>

<p>Les études (plans et documents liés) restent la propriété pleine et entière du bureau d'études RACINE STRUCTURE jusqu'au parfait
paiement des montants et taxes compris. Les études et les documents de toute nature transmis ou envoyés restent toujours son
entière propriété ; ils doivent être rendus sur sa demande. Aucune exécution, transmission, ni reproduction n'est autorisée sans
l'accord du bureau d'études RACINE STRUCTURE.</p>

<h3>10/ ASSURANCES</h3>

<p>Le bureau d'étude RACINE STRUCTURE est assuré tant pour sa responsabilité civile professionnelle et décennale obligatoire
conformément aux ARTICLES 1792 et suivants du code civil auprès de la société AXA France dont l'agent général d'assurance est
la Société EIRL SAMUEL POTTIER, sis 76, av. de Grammont à TOURS (37000).RACINE STRUCTURE est assuré pour des ouvrages
dont le montant des travaux est inférieur à 15 millions d'Euros H.T.<br>
Une attestation nominative au chantier pourra être éditée par le bureau d'études RACINE STRUCTURE si le montant de l'ouvrage
est supérieur à 15 millions d'Euros H.T ; cette attestation sera facturée à la Clientèle hors mention contraire au présent devis.</p>

<h3>11/ NON-DÉNIGREMENT</h3>

<p>Il est interdit à la Clientèle de dénigrer le bureau d'études RACINE STRUCTURE, quelle que soit la cause, auprès de toute
personne physique ou morale, sur les réseaux sociaux et sites internet.<br>
Toute violation de cette interdiction entraînera des poursuites pénales systématiques.</p>

<h3>12/ NON-RENONCIATION</h3>

<p>Le fait que l'une des parties n'exige pas à quelque moment que ce soit l'exécution par l'autre partie de l'une quelconque de ses
obligations au titre du présent contrat n'affectera d'aucune façon le droit pour cette partie d'en exiger l'exécution à quelque
quelconque des dispositions du présent contrat ne vaudra pas renonciation par cette partie à faire moment que ce soit par la suite.
Le fait que l'une des parties renonce à faire valoir la violation par l'autre partie de l'unevaloir toute autre violation de la même
disposition ou de toute autre disposition, ni renonciation à l'obligation en question.</p>

<h3>13/ LITIGES</h3>

<p>Dans le cas de litige sans résolution à l'amiable entre les parties, le client devra s'adresser directement au conseil du bureau
d'études RACINE STRUCTURE.<br>
Les contestations non résolues à l'amiable entre les parties seront soumises à la loi française et aux juridictions désignées par le
code de procédure civile.</p>

<hr class="section-rule">

<p class="footer-bar">
  <span>PARIS XX,<br>LE {{ date_short }}<br>PAR : {{ auteur_initiales }}</span>
  <span class="footer-center">RACINE STRUCTURE SAS<br>988 714 044 00019 RCS PARIS</span>
  <span class="footer-right">PAGE : 7/{{ total_pages }}</span>
</p>
</div>