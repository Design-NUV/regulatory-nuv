"""Copy for the market pages (Canada, United States, International).

Canadian English throughout. Keep it short: the reader knows the regulators and the vocabulary.
Qualified language only (may, generally, can). No fees, review targets or dates that are not well established.

Each topic is a dict:
  slug, nav, blurb, icon               menu entry
  existing                             True when the page already exists and is not generated here
  h1, title, meta, lead                page head and hero
  facts   [(label, value)] x 4         at-a-glance strip in the hero
  reqs    [(title, text)]              what has to be in place
  services[(title, text)]              how we help
  faq     [(question, answer)]
  related [slug]                       sibling pages shown at the end
"""

MARKETS = {}

# --------------------------------------------------------------------------------------------- Canada
MARKETS['ca'] = {
    'code': 'CA', 'name': 'Canada', 'menu': 'Canada', 'hub': 'canada.html', 'regulator': 'Health Canada · CFIA', 'search_hint': 'NPN, MDEL, labels',
    'feature': ('Selling health products in Canada', 'Pick your product category or the licence step you are working on.'),
    'hub_h1': 'Regulatory pathways for Canada',
    'hub_lead': 'Devices, natural health products, food, non-prescription drugs, cosmetics and disinfectants each follow their own Canadian framework. Start with your product.',
    'hub_meta': 'Health Canada and CFIA pathways for medical devices, natural health products, food, OTC drugs, cosmetics and disinfectants, with licensing and post-market support.',
    'groups': [
        ('What are you bringing into Canada?', [
            {'slug': 'medical-devices.html', 'existing': True, 'nav': 'Medical Devices', 'blurb': 'Class I–IV, MDL and MDEL', 'icon': 'device', 'desc': 'Class I to IV classification, Medical Device Licences and establishment licences for devices sold in Canada.', 'tags': ['Classification', 'MDL', 'MDEL']},
            {
                'slug': 'ca-natural-health-products.html', 'nav': 'Natural Health Products', 'blurb': 'Product licence, NPN and site licence', 'icon': 'leaf',
                'h1': 'Natural health product licensing in Canada',
                'title': 'Natural Health Products · Canada',
                'meta': 'Product licences (NPN, DIN-HM), site licences, GMP evidence and bilingual labels for natural health products sold in Canada.',
                'lead': 'Product licences, site licences and labels for vitamins, minerals, herbals, probiotics and homeopathic medicines.',
                'facts': [('Regulator', 'Health Canada · NNHPD'), ('Framework', 'Natural Health Products Regulations'), ('Before sale', 'Product licence: NPN or DIN-HM'), ('Businesses', 'Site licence to make, package, label or import')],
                'reqs': [
                    ('Product licence', 'Each product needs a licence and its eight-digit NPN, or a DIN-HM for a homeopathic medicine, before it is sold.'),
                    ('Evidence for the claim', 'Safety and efficacy evidence that matches the recommended use. Monograph products need the least new evidence.'),
                    ('Site licence', 'Every Canadian business that manufactures, packages, labels or imports NHPs holds one.'),
                    ('GMP', 'Canadian sites follow GMP. Importers keep evidence that each foreign site meets an equivalent standard.'),
                    ('Bilingual label', 'English and French, showing the NPN, recommended use, dose and cautions in the required format.'),
                    ('After licensing', 'Adverse reactions reported, changes notified or filed, records kept.'),
                ],
                'services': [
                    ('Category and class check', 'We confirm the product is an NHP, not a drug or food, and which application class fits your evidence.'),
                    ('Monograph alignment', 'Ingredients, doses and claims compared with Health Canada monographs to keep the review simple.'),
                    ('Product licence application', 'Application prepared and filed, with responses to any information request.'),
                    ('Site licence and foreign sites', 'Site licence application, quality procedures and the foreign site evidence an importer needs.'),
                    ('Label review', 'Bilingual label checked against the licence: claims, dose, cautions and format.'),
                    ('Changes and renewals', 'Post-licence changes classified and filed; site licence renewals kept on schedule.'),
                ],
                'faq': [
                    ('Does a U.S. dietary supplement need a Canadian licence?', 'Generally, yes. Most products sold as supplements in the U.S. are NHPs in Canada and need their own product licence and a Canadian label.'),
                    ('NPN or DIN-HM: what is the difference?', 'Both are product licence numbers under the NHP Regulations. Homeopathic medicines receive a DIN-HM; other NHPs receive an NPN.'),
                    ('Can we import without a site licence?', 'Importers of NHPs generally need a site licence, plus GMP evidence for each foreign site they buy from.'),
                ],
                'related': ['ca-otc-drugs.html', 'cosmetics.html', 'us-dietary-supplements.html'],
            },
            {
                'slug': 'ca-food.html', 'nav': 'Food', 'blurb': 'SFC licence, preventive controls and labels', 'icon': 'food',
                'h1': 'Food import and labelling requirements in Canada',
                'title': 'Food · Canada',
                'meta': 'SFC licences, preventive control plans, traceability and bilingual food labels for importers and food businesses in Canada.',
                'lead': 'SFC licences, preventive controls and labels for food brought into Canada or traded between provinces.',
                'facts': [('Regulators', 'CFIA and Health Canada'), ('Framework', 'Safe Food for Canadians Regulations'), ('Importers', 'SFC licence and PCP, in most cases'), ('Labels', 'Bilingual, Nutrition Facts table, allergens')],
                'reqs': [
                    ('SFC licence', 'Generally needed to import food, and to prepare food for export or for sale in another province.'),
                    ('Preventive control plan', 'A written PCP showing how hazards are identified and controlled, for most licence holders.'),
                    ('Traceability', 'Records that follow the food one step back and one step forward.'),
                    ('Label content', 'Common name, ingredients and allergens, metric net quantity, Nutrition Facts table and dealer details, in English and French.'),
                    ('Front-of-package symbol', 'Foods high in sodium, sugars or saturated fat carry the nutrition symbol, unless exempt.'),
                    ('Special categories', 'Supplemented foods, novel foods and health claims have their own rules, some with pre-market steps.'),
                ],
                'services': [
                    ('Licence and PCP', 'SFC licence application and a preventive control plan written around how you actually import or produce.'),
                    ('Label review', 'Bilingual label checked line by line, including allergens, the Nutrition Facts table and the front-of-package symbol.'),
                    ('Nutrition Facts table', 'Table built from your formula or lab data, in the right format for the package.'),
                    ('Claims check', 'Nutrient content, health and marketing claims reviewed against what Canada permits.'),
                    ('Supplemented and novel foods', 'Category check, caution identifiers for supplemented foods, and novel food notification where needed.'),
                    ('Supplier and import file', 'Supplier controls, traceability records and import documents in place before the first shipment.'),
                ],
                'faq': [
                    ('Can we use our U.S. label in Canada?', 'Rarely as it is. Canadian labels need English and French, a Canadian Nutrition Facts table and different allergen and format rules.'),
                    ('Does every importer need a PCP?', 'Most SFC licence holders do. Some small businesses and some foods have exceptions, so check your activity first.'),
                    ('Who regulates what?', 'Health Canada sets food safety and nutrition standards. The CFIA licenses, inspects and enforces, including labelling.'),
                ],
                'related': ['ca-natural-health-products.html', 'cosmetics.html', 'us-dietary-supplements.html'],
            },
            {
                'slug': 'ca-otc-drugs.html', 'nav': 'OTC Drugs', 'blurb': 'DIN, DEL and drug labelling', 'icon': 'pill',
                'h1': 'Non-prescription drug approval in Canada',
                'title': 'OTC Drugs · Canada',
                'meta': 'DIN applications, Drug Establishment Licences, GMP and Canadian Drug Facts Table labels for non-prescription drugs in Canada.',
                'lead': 'DINs, establishment licences and Canadian labels for over-the-counter drugs.',
                'facts': [('Regulator', 'Health Canada'), ('Framework', 'Food and Drug Regulations'), ('Before sale', 'Drug Identification Number (DIN)'), ('Businesses', 'Drug Establishment Licence (DEL)')],
                'reqs': [
                    ('Classification', 'Ingredients, dose and claims decide whether the product is a drug, an NHP or a cosmetic.'),
                    ('DIN', 'Each non-prescription drug needs a DIN before sale. Products that fit a monograph or labelling standard follow a shorter route.'),
                    ('DEL', 'Required to fabricate, package, label, test, import or distribute drugs, depending on your role.'),
                    ('GMP', 'Drugs are made and tested under Canadian GMP. The importer holds evidence for each foreign site.'),
                    ('Drug label', 'Bilingual label with the Canadian Drug Facts Table, in plain-language format.'),
                    ('After approval', 'Changes filed, adverse reactions reported, annual drug notification kept current.'),
                ],
                'services': [
                    ('Classification', 'A clear view on drug, NHP or cosmetic, based on ingredients, dose and every claim you make.'),
                    ('Monograph route', 'Formula and label matched to the applicable monograph or labelling standard, where one exists.'),
                    ('DIN application', 'Submission prepared and filed, including responses to screening or review questions.'),
                    ('DEL and importer setup', 'DEL application, quality procedures and foreign site evidence for the importer.'),
                    ('Canadian label', 'Drug Facts Table and bilingual artwork reviewed before printing.'),
                    ('Lifecycle', 'Post-DIN changes assessed and filed; annual notification managed.'),
                ],
                'faq': [
                    ('Can a U.S. OTC monograph product be sold in Canada?', 'Not on its U.S. status. It needs a Canadian DIN, and the label usually needs rework for Canada.'),
                    ('Do we need a DEL to import?', 'Drug importers generally need a DEL that lists each foreign site supplying them.'),
                    ('When is a sunscreen an NHP?', 'It depends on the active ingredients. Some mineral-only formulas fall under the NHP rules; others are drugs. Check the current monographs.'),
                ],
                'related': ['ca-natural-health-products.html', 'cosmetics.html', 'ca-biocides-disinfectants.html'],
            },
            {'slug': 'cosmetics.html', 'existing': True, 'nav': 'Cosmetics', 'blurb': 'Ingredients, claims and CNF', 'icon': 'drop', 'desc': 'Ingredient screening, bilingual labels, cosmetic claims and the Cosmetic Notification Form.', 'tags': ['Hotlist', 'Labels', 'CNF']},
            {
                'slug': 'ca-biocides-disinfectants.html', 'nav': 'Biocides & Disinfectants', 'blurb': 'Surface disinfectants and sanitizers', 'icon': 'spray',
                'h1': 'Disinfectant and biocide authorization in Canada',
                'title': 'Biocides & Disinfectants · Canada',
                'meta': 'Which Canadian framework applies to hard-surface disinfectants and sanitizers, efficacy evidence, bilingual labels and transition planning.',
                'lead': 'Hard-surface disinfectants, sanitizers and other antimicrobial products: which framework applies, and what it takes to sell.',
                'facts': [('Regulator', 'Health Canada'), ('Framework', 'Food and Drugs Act; biocides framework being phased in'), ('Before sale', 'Authorization under the route that applies'), ('Labels', 'Bilingual, with supported efficacy claims')],
                'reqs': [
                    ('The right route', 'Disinfectants and sanitizers have been authorized as drugs (with a DIN) or as pest control products, depending on use. Canada is consolidating them under a dedicated biocides framework.'),
                    ('Efficacy evidence', 'Each claim, such as the organisms and the contact time, backed by data from recognized test methods.'),
                    ('Formulation and safety', 'Active ingredients, concentrations and hazard information documented.'),
                    ('Bilingual label', 'Directions, contact times, precautions and claims in English and French.'),
                    ('Establishment duties', 'Licensing, GMP and import requirements may apply, depending on the route.'),
                    ('Changes and transition', 'Formula, label and site changes filed; transition timelines tracked.'),
                ],
                'services': [
                    ('Route assessment', 'Which framework applies to your product today, and what changes as the transition proceeds.'),
                    ('Claims and efficacy plan', 'Claims matched to the data you have, with gaps found before you test.'),
                    ('Application', 'Submission prepared for the applicable route and filed.'),
                    ('Label review', 'Bilingual label checked for claims, directions and safety information.'),
                    ('Transition plan', 'A timeline for products moving to the biocides framework.'),
                ],
                'faq': [
                    ('Does a cleaner need authorization?', 'Not if it only cleans. A claim to kill or inactivate germs generally brings it under disinfectant or biocide rules.'),
                    ('Can we use our EPA-registered label?', 'No. U.S. EPA registration is not recognized in Canada, and the label needs Canadian content in both languages.'),
                    ('What happens to products that already have a DIN?', 'Transition provisions apply. Check the current Health Canada timelines for your product.'),
                ],
                'related': ['ca-otc-drugs.html', 'ca-natural-health-products.html', 'cosmetics.html'],
            },
        ]),
        ('Licences & lifecycle', [
            {'slug': 'regulatory-strategy.html', 'existing': True, 'nav': 'Strategy & classification', 'blurb': 'Your pathway in writing', 'icon': 'compass', 'desc': 'A written Canada Market Entry Roadmap for one product: class, pathway, evidence gaps and order of work.', 'tags': ['Roadmap', 'Classification', 'Evidence gaps']},
            {'slug': 'medical-device-licensing.html', 'existing': True, 'nav': 'MDL applications', 'blurb': 'Class II–IV licence files', 'icon': 'doc', 'desc': 'MDL applications for Class II to IV devices, prepared and checked before submission.', 'tags': ['Class II', 'Class III–IV', 'Responses']},
            {'slug': 'mdel-importer.html', 'existing': True, 'nav': 'MDEL & importers', 'blurb': 'Establishment licences and roles', 'icon': 'building', 'desc': 'MDEL applications, importer and distributor roles, procedures and the annual licence review.', 'tags': ['MDEL', 'Importers', 'Annual review']},
            {
                'slug': 'ca-investigational-testing.html', 'nav': 'Investigational testing', 'blurb': 'ITA for clinical studies', 'icon': 'flask',
                'h1': 'Investigational testing authorization for devices in Canada',
                'title': 'Investigational Testing (ITA) · Canada',
                'meta': 'ITA applications, Class I investigational records, REB support and amendments for medical device clinical studies in Canada.',
                'lead': 'ITA applications and study records for clinical testing of medical devices in Canada.',
                'facts': [('Regulator', 'Health Canada · Medical Devices Directorate'), ('Framework', 'Medical Devices Regulations, Part 3'), ('Class II–IV', 'ITA before testing starts'), ('Class I', 'Records and labelling, no application')],
                'reqs': [
                    ('Study scope', 'Device, class, sites and investigators defined.'),
                    ('ITA', 'Class II to IV studies need authorization before any device is shipped for testing.'),
                    ('Ethics approval', 'Research Ethics Board approval at each site.'),
                    ('Device information', 'Risk assessment, prior testing and a protocol summary.'),
                    ('Investigational labelling', 'Devices labelled as investigational, as the Regulations require.'),
                    ('During the study', 'Amendments for protocol, site or device changes; incidents reported.'),
                ],
                'services': [
                    ('ITA strategy', 'Whether an ITA is needed and how to structure the application.'),
                    ('Application package', 'Class II, III or IV application prepared and filed.'),
                    ('Class I records', 'Records and labelling for Class I studies, which need no application.'),
                    ('REB support', 'Documents that support the ethics submission at each site.'),
                    ('Amendments', 'Protocol, site and investigator changes filed as the study moves.'),
                    ('Special Access', 'Special Access or custom-made device requests, where they fit better than a study.'),
                ],
                'faq': [
                    ('Can we start with an FDA IDE?', 'No. Canadian sites need a Health Canada ITA for Class II to IV devices, separate from any IDE.'),
                    ('Does a Class I study need anything?', 'No application, but record-keeping and labelling requirements still apply.'),
                    ('Who applies?', 'Generally the manufacturer or its importer. The application lists each site and investigator.'),
                ],
                'related': ['medical-devices.html', 'medical-device-licensing.html', 'quality-systems.html'],
            },
            {
                'slug': 'ca-labelling.html', 'nav': 'Labelling & IFU', 'blurb': 'Bilingual labels and instructions', 'icon': 'tag',
                'h1': 'Medical device labelling for Canada',
                'title': 'Device Labelling & IFU · Canada',
                'meta': 'Medical device labels and instructions for use adapted to Canadian requirements, including English and French content, symbols and claims.',
                'lead': 'Labels and instructions for use adapted to the Medical Devices Regulations, in English and French where required.',
                'facts': [('Framework', 'Medical Devices Regulations, ss. 21–23'), ('Languages', 'English and French, with limited exceptions'), ('Covers', 'Label, IFU and packaging'), ('When', 'Before licensing and before print')],
                'reqs': [
                    ('Required content', 'Device name, manufacturer, control number, contents, and the conditions and warnings that apply.'),
                    ('Languages', 'English and French for required information. Some flexibility exists for devices sold only to professionals.'),
                    ('Directions for use', 'Supplied with the device unless it can be used safely without them.'),
                    ('One story', 'Label, IFU and licence say the same thing about intended use and indications.'),
                    ('Symbols', 'Recognized symbols, explained where needed.'),
                    ('Label changes', 'Some changes require a licence amendment.'),
                ],
                'services': [
                    ('Gap review', 'Current labels and IFU compared with Canadian requirements.'),
                    ('French content', 'French text coordinated and checked against the English.'),
                    ('Claims alignment', 'Indications and claims kept within what the licence supports.'),
                    ('Symbols and format', 'Symbols, glossary and layout reviewed.'),
                    ('Artwork check', 'Final artwork reviewed before printing.'),
                ],
                'faq': [
                    ('Can we start from our EU label?', 'Often, yes. It usually needs Canada-specific content and French text.'),
                    ('Does a label change need Health Canada approval?', 'Some do. Changes to indications or significant claims can require a licence amendment.'),
                    ('Do professional-use devices need French?', 'Requirements differ for devices sold to the public and to professionals. We check what applies to yours.'),
                ],
                'related': ['medical-device-licensing.html', 'post-market.html', 'medical-devices.html'],
            },
            {'slug': 'quality-systems.html', 'existing': True, 'nav': 'Quality systems & MDSAP', 'blurb': 'ISO 13485 and MDSAP readiness', 'icon': 'shield', 'desc': 'ISO 13485 and MDSAP readiness: gap assessment, procedures, audit preparation, and how one MDSAP audit serves five regulators.', 'tags': ['ISO 13485', 'MDSAP', 'Audit prep']},
            {'slug': 'readiness-reviews.html', 'existing': True, 'nav': 'Readiness reviews', 'blurb': 'Find the gaps before you file', 'icon': 'check', 'desc': 'Reviewer-style checks of licence files, labels, claims and quality records before submission or audit.', 'tags': ['File review', 'Labels & claims', 'Audit risk']},
            {'slug': 'post-market.html', 'existing': True, 'nav': 'Changes, renewals & reporting', 'blurb': 'Keeping the licence current', 'icon': 'cycle', 'desc': 'Licence amendments, annual renewals, incident reporting and recall readiness.', 'tags': ['Amendments', 'Renewals', 'Reporting']},
        ]),
    ],
}

# --------------------------------------------------------------------------------------------- United States
MARKETS['us'] = {
    'code': 'US', 'name': 'United States', 'menu': 'USA', 'hub': 'united-states.html', 'regulator': 'U.S. FDA', 'search_hint': '510(k), U.S. Agent',
    'feature': ('Entering the U.S. market', 'Registration, representation and the premarket route for your product.'),
    'hub_h1': 'FDA pathways for the United States',
    'hub_lead': 'Registration, a U.S. Agent, the right premarket route and the duties that follow. Pick the step you are on.',
    'hub_meta': 'FDA support for foreign manufacturers: U.S. Agent, registration and listing, UDI, import, 510(k), De Novo, PMA, supplements, MoCRA and QMSR.',
    'groups': [
        ('Registration & representation', [
            {
                'slug': 'us-fda-agent.html', 'nav': 'U.S. FDA Agent', 'blurb': 'A U.S. contact for foreign firms', 'icon': 'badge',
                'h1': 'U.S. Agent for FDA registration',
                'title': 'U.S. FDA Agent · United States',
                'meta': 'What the FDA U.S. Agent role involves for foreign device, food, drug and cosmetic facilities, and how to set it up and keep it current.',
                'lead': 'Foreign facilities that register with the FDA generally name a U.S. Agent. We help you set the role up properly and keep it current.',
                'facts': [('Regulator', 'U.S. FDA'), ('Who needs one', 'Foreign establishments that register'), ('Location', 'Lives in, or has a place of business in, the U.S.'), ('When', 'At registration and each renewal')],
                'reqs': [
                    ('U.S. presence', 'The agent lives in or keeps a place of business in the U.S. and can be reached during business hours.'),
                    ('FDA point of contact', 'The FDA may contact the agent about your products, inspections or emergencies.'),
                    ('Named in registration', 'The agent is identified in your registration and confirms the appointment.'),
                    ('Rules by category', 'Devices, food, drugs and cosmetics each define the role in their own regulations.'),
                    ('Kept current', 'Any change of agent is updated in the registration.'),
                ],
                'services': [
                    ('Role definition', 'What the agent will and will not do, agreed in writing before appointment.'),
                    ('Appointment support', 'Help choosing and appointing an agent and confirming the designation with the FDA.'),
                    ('Registration link-up', 'Agent recorded correctly in each registration.'),
                    ('Communication plan', 'How FDA inquiries reach you, and who answers.'),
                    ('Updates', 'Agent changes made in each FDA account.'),
                ],
                'faq': [
                    ('Can our distributor act as U.S. Agent?', 'Yes, if they meet the requirements and accept the role. Many firms keep the two separate to avoid mixing commercial and regulatory roles.'),
                    ('Is the agent responsible for our compliance?', 'No. The agent is a point of contact. Compliance stays with the registered firm.'),
                    ('One agent for several product types?', 'Each registration names an agent. One agent can cover several registrations if they agree to.'),
                ],
                'related': ['us-registration-listing.html', 'us-import-readiness.html', 'us-cosmetics-mocra.html'],
            },
            {
                'slug': 'us-registration-listing.html', 'nav': 'Facility Registration', 'blurb': 'Establishment registration and listing', 'icon': 'list',
                'h1': 'FDA facility registration and product listing',
                'title': 'Facility Registration & Listing · United States',
                'meta': 'FDA establishment registration and product listing for devices, food, drugs and cosmetics, with renewal calendars and record updates.',
                'lead': 'Registration and listing for devices, food, drugs and cosmetics, and the renewals that keep them active.',
                'facts': [('Devices', 'Register and list every year'), ('Food facilities', 'Renew in even-numbered years'), ('Drugs', 'Register and list with NDCs'), ('Cosmetics', 'Register and list under MoCRA')],
                'reqs': [
                    ('Who registers', 'Facilities that make, process, pack or hold FDA-regulated products for the U.S., including many foreign sites.'),
                    ('FDA account', 'Set up in the right FDA system, with a unique facility identifier where required.'),
                    ('U.S. Agent', 'Named for each foreign establishment.'),
                    ('Listing', 'Each product listed under the right product code or category.'),
                    ('Fees', 'Device establishments pay an annual registration fee.'),
                    ('Renewal', 'Renewed on schedule. A lapsed registration can stop products at the border.'),
                ],
                'services': [
                    ('Scope check', 'Which of your sites and products must register.'),
                    ('Account and identifier', 'FDA account and facility identifier arranged before filing.'),
                    ('Registration and listing', 'Registration filed and products listed with the right codes.'),
                    ('Renewals', 'Renewal calendar kept, filings made in each window.'),
                    ('Updates', 'Ownership, address and product changes reflected.'),
                    ('Record check', 'Existing registrations and listings reviewed for accuracy.'),
                ],
                'faq': [
                    ('Is registration the same as FDA approval?', 'No. Registration and listing tell the FDA who you are and what you sell. Clearance or approval, where needed, is separate.'),
                    ('When do food facilities renew?', 'Between October 1 and December 31 of each even-numbered year.'),
                    ('Do contract manufacturers register?', 'Often, yes. Each facility’s role decides whether it registers.'),
                ],
                'related': ['us-fda-agent.html', 'us-udi-gudid.html', 'us-import-readiness.html'],
            },
            {
                'slug': 'us-udi-gudid.html', 'nav': 'UDI & GUDID', 'blurb': 'Device identifiers and database records', 'icon': 'barcode',
                'h1': 'UDI and GUDID for devices sold in the U.S.',
                'title': 'UDI & GUDID · United States',
                'meta': 'Unique Device Identifiers, issuing agencies, GUDID records and UDI label artwork for medical devices sold in the United States.',
                'lead': 'Unique Device Identifiers on the label and a record for each one in the FDA’s GUDID database.',
                'facts': [('Rule', 'FDA UDI rule'), ('On the label', 'UDI in plain text and machine-readable form'), ('Database', 'GUDID record per device identifier'), ('Issuing agencies', 'GS1, HIBCC or ICCBBA')],
                'reqs': [
                    ('Applicability', 'Most devices need a UDI. Some exceptions and alternatives apply.'),
                    ('Issuing agency', 'An account with an FDA-accredited agency to create device identifiers.'),
                    ('Labelling', 'UDI on labels and packages; direct marking for some reusable devices.'),
                    ('GUDID', 'A record for each device identifier, kept accurate as details change.'),
                    ('Dates', 'Dates on the label in the required format.'),
                ],
                'services': [
                    ('UDI plan', 'Which products and packaging levels need identifiers, and in what order.'),
                    ('Identifier setup', 'Issuing agency enrolment and identifier allocation.'),
                    ('GUDID records', 'Account setup, first records, corrections and bulk submissions.'),
                    ('Label and barcode', 'UDI placement and barcode format checked on artwork.'),
                    ('Maintenance', 'Records updated as products change.'),
                ],
                'faq': [
                    ('Does a Class I device need a UDI?', 'Most do. Some are exempt, so check the specific device.'),
                    ('Is it the same as the EU or Canadian system?', 'The concepts line up, but each market has its own database and rules.'),
                    ('Who submits to GUDID?', 'The labeler: usually the manufacturer, or the firm whose name is on the label.'),
                ],
                'related': ['us-registration-listing.html', 'us-510k.html', 'us-import-readiness.html'],
            },
            {
                'slug': 'us-import-readiness.html', 'nav': 'Import readiness', 'blurb': 'Fewer holds at the border', 'icon': 'box',
                'h1': 'Getting FDA-regulated products through U.S. import',
                'title': 'Import Readiness · United States',
                'meta': 'Entry data, FDA product codes, registration and premarket numbers checked before shipping, and support when a U.S. shipment is held.',
                'lead': 'Entry data, product codes and registration numbers lined up before you ship, and help if a shipment is held.',
                'facts': [('Agencies', 'FDA with U.S. Customs and Border Protection'), ('Screening', 'Entry data checked against FDA records'), ('Key data', 'Product code, registration, premarket number'), ('Risks', 'Hold, detention, refusal or import alert')],
                'reqs': [
                    ('Product code', 'The FDA product code on the entry matches the product.'),
                    ('Affirmations of compliance', 'Registration, listing and premarket numbers provided where they apply.'),
                    ('Labelling', 'Label meets U.S. requirements before the goods arrive.'),
                    ('Importer and broker', 'Roles clear, with the data each one needs.'),
                    ('Response plan', 'A plan for holds, sampling or detention.'),
                ],
                'services': [
                    ('Pre-shipment review', 'Registration, listing, labelling and entry data checked before the first shipment.'),
                    ('Code alignment', 'Product codes matched across registration, listing and entry.'),
                    ('Broker brief', 'A one-page data sheet for your customs broker.'),
                    ('Detention response', 'First response to a hold or detention, tied to the product’s regulatory status.'),
                    ('Import alert review', 'Check for any import alert that may apply to your product or firm.'),
                ],
                'faq': [
                    ('Why was our shipment held?', 'Common causes are mismatched product codes, missing registration or listing, and labelling problems.'),
                    ('Can we respond to a detention ourselves?', 'Yes. A clear, well-documented response tends to resolve it sooner.'),
                    ('Do we need a U.S. importer?', 'Every entry has an importer of record. It can be your own U.S. entity or a third party.'),
                ],
                'related': ['us-registration-listing.html', 'us-fda-agent.html', 'us-device-classification.html'],
            },
        ]),
        ('Premarket pathways', [
            {
                'slug': 'us-device-classification.html', 'nav': 'Classification & product code', 'blurb': 'Where the device sits', 'icon': 'layers',
                'h1': 'FDA device classification and product codes',
                'title': 'Device Classification · United States',
                'meta': 'FDA product codes, classification regulations, 510(k) exemptions, combination products and 513(g) requests for medical devices.',
                'lead': 'Product code, regulation number and class, settled before you plan testing or a submission.',
                'facts': [('Classes', 'I, II and III'), ('Sets', 'Pathway, controls and evidence'), ('Tools', 'Classification database and product codes'), ('If unclear', '513(g) request for information')],
                'reqs': [
                    ('Intended use', 'Written precisely, because it drives the classification.'),
                    ('Code search', 'Matching product codes and regulations identified, with the reasoning.'),
                    ('Exemptions', 'Whether the device is 510(k)-exempt, and the limits of that exemption.'),
                    ('Combination products', 'Which centre leads when a drug or biologic is involved.'),
                    ('Formal request', 'A 513(g) request when the class or requirements stay unclear.'),
                ],
                'services': [
                    ('Classification memo', 'Product code, regulation and class, with the reasoning written down.'),
                    ('Predicate scan', 'An early look at possible predicates and how close they are.'),
                    ('513(g) request', 'Request prepared and filed when you need the FDA’s view.'),
                    ('Combination product check', 'Jurisdiction questions assessed, with a pre-RFD package if needed.'),
                    ('Pathway memo', 'Recommended route: exempt, 510(k), De Novo or PMA.'),
                ],
                'faq': [
                    ('Can we use the Canadian class?', 'No. The two systems use different rules, and the class can differ for the same device.'),
                    ('How long does a 513(g) take?', 'The FDA’s target is 60 days, but plan for longer.'),
                    ('Is our software a device?', 'It can be. It depends on what the software does and what you claim.'),
                ],
                'related': ['us-510k.html', 'us-de-novo-pma.html', 'us-pre-submissions.html'],
            },
            {
                'slug': 'us-510k.html', 'nav': 'FDA 510(k)', 'blurb': 'Substantial equivalence', 'icon': 'check',
                'h1': 'FDA 510(k) premarket notification',
                'title': 'FDA 510(k) · United States',
                'meta': '510(k) predicate strategy, testing gap analysis, eSTAR preparation and responses to FDA additional information requests.',
                'lead': 'Predicate strategy, testing gaps and eSTAR preparation for devices that need 510(k) clearance.',
                'facts': [('Applies to', 'Most Class II and some Class I devices'), ('Standard', 'Substantial equivalence to a predicate'), ('Format', 'eSTAR, required for most 510(k)s'), ('Fees', 'FDA user fee; reduced for small businesses')],
                'reqs': [
                    ('Predicate', 'A legally marketed device with the same intended use and similar technology.'),
                    ('Performance data', 'Bench, biocompatibility, electrical safety, software and other testing, as applicable.'),
                    ('Labelling', 'Proposed labels and IFU consistent with the claims.'),
                    ('eSTAR', 'Submission built in the FDA’s eSTAR template.'),
                    ('User fee', 'Paid before review; small business status requested in advance.'),
                    ('Questions', 'Additional information requests answered within FDA timelines.'),
                ],
                'services': [
                    ('Route check', 'Traditional, Special or Abbreviated 510(k), and whether 510(k) is the right route at all.'),
                    ('Predicate comparison', 'Side-by-side comparison of intended use and technology.'),
                    ('Testing gap analysis', 'What testing exists, what is missing and which standards apply.'),
                    ('eSTAR preparation', 'Submission assembled and checked for completeness before filing.'),
                    ('Deficiency response', 'Response package for additional information requests.'),
                    ('Mock review', 'A reviewer-style read of your draft before it reaches the FDA.'),
                ],
                'faq': [
                    ('Does a Health Canada licence help?', 'The same test data often supports both, but each submission is built for its own regulator.'),
                    ('What if there is no predicate?', 'A novel low-to-moderate risk device may go through De Novo instead.'),
                    ('Do we need a Pre-Submission first?', 'Not always. It is worth it when the testing plan or predicate is uncertain.'),
                ],
                'related': ['us-device-classification.html', 'us-pre-submissions.html', 'us-de-novo-pma.html'],
            },
            {
                'slug': 'us-de-novo-pma.html', 'nav': 'De Novo & PMA', 'blurb': 'Novel and high-risk devices', 'icon': 'star',
                'h1': 'De Novo requests and PMA applications',
                'title': 'De Novo & PMA · United States',
                'meta': 'De Novo requests for novel devices without a predicate, original PMA planning, PMA supplements and Humanitarian Device Exemptions.',
                'lead': 'Routes for novel devices without a predicate, and for high-risk Class III devices.',
                'facts': [('De Novo', 'Novel, low-to-moderate risk, no predicate'), ('PMA', 'Most Class III devices'), ('Evidence', 'Clinical data usually central to a PMA'), ('After PMA', 'Supplements and annual reports')],
                'reqs': [
                    ('Route decision', 'De Novo, PMA or HDE, based on risk and available predicates.'),
                    ('Evidence plan', 'Bench, animal and clinical evidence matched to the route.'),
                    ('Special controls', 'For De Novo, proposed controls that manage the risks.'),
                    ('Manufacturing', 'For PMA, full manufacturing and quality information, with inspection.'),
                    ('After approval', 'PMA supplements for changes, and annual reports.'),
                ],
                'services': [
                    ('Route assessment', 'Which route fits, and the trade-offs of each.'),
                    ('De Novo request', 'Request prepared, including the proposed classification and special controls.'),
                    ('PMA planning', 'Module plan, evidence map and timeline for an original PMA.'),
                    ('PMA supplements', '180-day, real-time and panel-track supplements, and 30-day notices.'),
                    ('HDE', 'Humanitarian Device Exemption for devices that serve small patient groups.'),
                ],
                'faq': [
                    ('Does a granted De Novo become a predicate?', 'Yes. It creates a new classification that later devices can rely on.'),
                    ('Is clinical data always needed for a PMA?', 'Almost always. Clinical evidence is usually central.'),
                    ('Should we start with a Pre-Submission?', 'For these routes it is usually worth it.'),
                ],
                'related': ['us-510k.html', 'us-pre-submissions.html', 'us-device-classification.html'],
            },
            {
                'slug': 'us-pre-submissions.html', 'nav': 'Pre-Submissions', 'blurb': 'Ask the FDA before you file', 'icon': 'chat',
                'h1': 'FDA Pre-Submissions (Q-Sub)',
                'title': 'Pre-Submissions (Q-Sub) · United States',
                'meta': 'Pre-Submission question strategy, package preparation, FDA meeting preparation and minutes for device sponsors.',
                'lead': 'Written FDA feedback on your testing plan or pathway before you commit to it.',
                'facts': [('Program', 'Q-Submission'), ('Output', 'Written feedback, with an optional meeting'), ('Useful for', 'Testing plans, predicates, study design'), ('FDA fee', 'None')],
                'reqs': [
                    ('Clear questions', 'Specific questions the FDA can actually answer.'),
                    ('Device description', 'Enough detail for the FDA to understand the device and its use.'),
                    ('Proposed approach', 'The testing or pathway you plan, set out for comment.'),
                    ('Meeting', 'Meeting type requested, and minutes drafted afterwards.'),
                ],
                'services': [
                    ('Question strategy', 'Questions framed so the answers are useful.'),
                    ('Package', 'Pre-Submission written and filed.'),
                    ('Meeting preparation', 'Agenda, attendees and talking points.'),
                    ('Minutes and next step', 'Draft minutes and a plan for what follows.'),
                ],
                'faq': [
                    ('Is the feedback binding?', 'No, but the FDA generally stands by it unless the facts change.'),
                    ('How long does it take?', 'Plan for roughly two to three months from submission to feedback.'),
                    ('Is there a fee?', 'There is no FDA user fee for a Pre-Submission.'),
                ],
                'related': ['us-510k.html', 'us-de-novo-pma.html', 'us-device-classification.html'],
            },
        ]),
        ('Other product types', [
            {
                'slug': 'us-dietary-supplements.html', 'nav': 'Supplements', 'blurb': 'Labels, claims and cGMP', 'icon': 'capsule',
                'h1': 'Dietary supplement compliance for the U.S.',
                'title': 'Dietary Supplements · United States',
                'meta': 'Supplement Facts labels, structure/function claims, NDI notifications, cGMP and marketing review for dietary supplements sold in the U.S.',
                'lead': 'Labels, claims, notifications and cGMP for supplements sold in the U.S.',
                'facts': [('Framework', 'DSHEA and FDA rules'), ('Approval', 'No premarket approval'), ('Label', 'Supplement Facts panel'), ('Notifications', 'Structure/function claims; new dietary ingredients')],
                'reqs': [
                    ('Label', 'Statement of identity, net quantity, Supplement Facts, other ingredients and the responsible firm.'),
                    ('Claims', 'Structure/function claims with the required disclaimer; no disease claims.'),
                    ('Claim notification', 'FDA notified within 30 days of first marketing a structure/function claim.'),
                    ('New dietary ingredients', 'Notification at least 75 days before marketing, where an ingredient is new.'),
                    ('cGMP', 'Manufacturing, packaging, labelling and holding under 21 CFR Part 111.'),
                    ('Registration and reporting', 'Food facility registration and serious adverse event reporting.'),
                ],
                'services': [
                    ('Label review', 'Supplement Facts, serving size, %DV and statement placement checked.'),
                    ('Claims review', 'Structure/function and disease claims separated, with workable wording.'),
                    ('Marketing review', 'Website, marketplace listings, ads and social posts checked against the label.'),
                    ('Notifications', 'Claim notifications filed; NDI status assessed.'),
                    ('cGMP readiness', 'Gap check against Part 111 for your own or contract sites.'),
                ],
                'faq': [
                    ('Can we sell our Canadian NHP in the U.S. as is?', 'Usually not. The U.S. label format, claims and notifications differ.'),
                    ('Do testimonials count as claims?', 'They can. Testimonials and before-and-after content are read as claims.'),
                    ('Who is responsible for compliance?', 'The firm named on the label.'),
                ],
                'related': ['ca-natural-health-products.html', 'us-registration-listing.html', 'us-fda-agent.html'],
            },
            {
                'slug': 'us-cosmetics-mocra.html', 'nav': 'Cosmetics (MoCRA)', 'blurb': 'Registration, listing and safety', 'icon': 'sparkle',
                'h1': 'Cosmetics under MoCRA',
                'title': 'Cosmetics (MoCRA) · United States',
                'meta': 'MoCRA facility registration, product listing, responsible person labelling, safety substantiation and adverse event reporting for cosmetics.',
                'lead': 'Facility registration, product listing, safety records and adverse event reporting for cosmetics sold in the U.S.',
                'facts': [('Law', 'Modernization of Cosmetics Regulation Act of 2022'), ('Facilities', 'Register; renew every two years'), ('Products', 'Listed; updated every year'), ('Reporting', 'Serious adverse events within 15 business days')],
                'reqs': [
                    ('Facility registration', 'Facilities that make or process cosmetics for the U.S. register, foreign sites included.'),
                    ('Product listing', 'Each product listed by the responsible person, with its ingredients.'),
                    ('Responsible person', 'Named on the label, with a U.S. address, phone number or electronic contact for adverse event reports.'),
                    ('Safety substantiation', 'Records showing each product is safe for its intended use.'),
                    ('Adverse events', 'Serious events reported to the FDA; records kept.'),
                    ('Small businesses', 'Some exemptions apply, with exceptions for certain product types.'),
                ],
                'services': [
                    ('Scope check', 'Which facilities and products are in scope, and any exemptions.'),
                    ('Registration and listing', 'Cosmetics Direct account, facility registration and product listing.'),
                    ('Safety file review', 'Gap check on your safety substantiation records.'),
                    ('Label update', 'Responsible person and contact details added; claims checked.'),
                    ('Adverse event procedure', 'Intake, assessment and reporting set up.'),
                ],
                'faq': [
                    ('Do foreign manufacturers register?', 'Yes. Foreign facilities register too, and name a U.S. Agent.'),
                    ('What if the product also makes a drug claim?', 'Then drug rules apply as well.'),
                    ('What is the Canadian equivalent?', 'The Cosmetic Notification Form, with different content and timing.'),
                ],
                'related': ['cosmetics.html', 'us-fda-agent.html', 'us-registration-listing.html'],
            },
            {
                'slug': 'us-qmsr.html', 'nav': 'QMSR & inspections', 'blurb': 'Quality system for devices', 'icon': 'shield',
                'h1': 'QMSR and FDA inspection readiness',
                'title': 'QMSR & Inspections · United States',
                'meta': 'Gap checks against the FDA Quality Management System Regulation and ISO 13485, mock inspections and Form 483 responses.',
                'lead': 'The FDA’s Quality Management System Regulation, which incorporates ISO 13485, and getting ready for inspection.',
                'facts': [('Rule', '21 CFR Part 820 (QMSR)'), ('Basis', 'ISO 13485:2016, by reference'), ('In effect', 'Since February 2, 2026'), ('Inspections', 'Risk-based, under the new approach')],
                'reqs': [
                    ('ISO 13485', 'A quality system that meets the standard.'),
                    ('FDA additions', 'Requirements for complaints, labelling, records and other areas beyond the standard.'),
                    ('Records open to review', 'Management review, internal audit and supplier audit reports can now be inspected.'),
                    ('Inspection readiness', 'Front room, back room, staff briefing and fast document retrieval.'),
                    ('Responses', 'Form 483 observations answered promptly, usually within 15 business days.'),
                ],
                'services': [
                    ('QMSR gap check', 'Your QMS compared with the QMSR and ISO 13485.'),
                    ('Procedure updates', 'Procedures revised where the QMSR adds or changes requirements.'),
                    ('Mock inspection', 'A rehearsal with the people who will meet the investigator.'),
                    ('483 response', 'Response structure and corrective actions for observations.'),
                    ('MDSAP link', 'MDSAP audits used as part of your inspection strategy.'),
                ],
                'faq': [
                    ('Does MDSAP replace FDA inspections?', 'The FDA accepts MDSAP audit reports in place of routine inspections, but can still inspect for cause.'),
                    ('Is ISO 13485 certification enough?', 'It is a strong base. The QMSR adds FDA-specific requirements, and the FDA does not require certification.'),
                    ('Are foreign sites inspected?', 'Yes. Foreign manufacturers are inspected too.'),
                ],
                'related': ['quality-systems.html', 'quality-systems.html', 'us-510k.html'],
            },
        ]),
    ],
}

# --------------------------------------------------------------------------------------------- International
MARKETS['intl'] = {
    'code': 'INTL', 'name': 'International', 'menu': 'International', 'hub': 'international.html', 'regulator': 'Multi-market', 'search_hint': 'MDR, UKRP',
    'feature': ('Beyond North America', 'Plan the next markets around the evidence and quality system you already have.'),
    'hub_h1': 'Markets beyond North America',
    'hub_lead': 'EU and UK device rules, MDSAP countries, and the in-country roles each market needs. Built on the work you have already done.',
    'hub_meta': 'EU MDR and IVDR, UK MHRA registration, MDSAP markets, multi-market planning and local representatives for device manufacturers.',
    'groups': [
        ('Markets', [
            {
                'slug': 'intl-eu-mdr-ivdr.html', 'nav': 'European Union', 'blurb': 'MDR, IVDR and representation', 'icon': 'flag',
                'h1': 'EU MDR and IVDR market access',
                'title': 'European Union (MDR & IVDR) · International',
                'meta': 'MDR and IVDR classification, technical documentation, clinical and performance evaluation, notified body route and EU representation.',
                'lead': 'Classification, technical documentation, the notified body route and an authorised representative for devices and IVDs sold in the EU.',
                'facts': [('Rules', 'Regulations (EU) 2017/745 and 2017/746'), ('Conformity', 'Notified body for most devices above Class I'), ('Non-EU makers', 'EU Authorised Representative'), ('Database', 'EUDAMED and UDI')],
                'reqs': [
                    ('Qualification and class', 'Device or IVD, and the class under the applicable rules.'),
                    ('Technical documentation', 'Annex II and III files, with a GSPR checklist and supporting evidence.'),
                    ('Evidence', 'Clinical evaluation under the MDR; performance evaluation under the IVDR.'),
                    ('Notified body', 'Chosen by scope, then application and audit.'),
                    ('Economic operators', 'Authorised representative, importer and distributor duties, and a PRRC.'),
                    ('Post-market', 'PMS plan, PSUR or PMS report, and vigilance.'),
                ],
                'services': [
                    ('Qualification memo', 'Device, IVD or another framework, with the classification rule.'),
                    ('Technical documentation', 'Gap check or build of Annex II and III files.'),
                    ('Clinical evaluation', 'Evaluation plan and report, or performance evaluation for IVDs.'),
                    ('Notified body route', 'Selection, application and response management.'),
                    ('Representation', 'Coordination with your chosen authorised representative; PRRC set up.'),
                ],
                'faq': [
                    ('Are directive-era CE certificates still valid?', 'Extended transition periods apply to some legacy devices, under conditions. Check your device’s status.'),
                    ('Can we reuse our Canadian file?', 'Parts of it, especially test data. EU documentation has its own structure and evidence expectations.'),
                    ('Do Class I devices need a notified body?', 'Most do not. Sterile, measuring and reusable surgical Class I devices do, for those aspects.'),
                ],
                'related': ['intl-uk-mhra.html', 'intl-local-representation.html', 'quality-systems.html'],
            },
            {
                'slug': 'intl-uk-mhra.html', 'nav': 'United Kingdom', 'blurb': 'MHRA registration and UKRP', 'icon': 'flag',
                'h1': 'UK device registration with the MHRA',
                'title': 'United Kingdom (MHRA) · International',
                'meta': 'MHRA device registration for Great Britain, UK Responsible Person, CE and UKCA marking and GB post-market requirements.',
                'lead': 'Registering devices for Great Britain, appointing a UK Responsible Person, and the CE and UKCA transition.',
                'facts': [('Regulator', 'MHRA'), ('Market', 'Great Britain; Northern Ireland follows EU rules'), ('Non-UK makers', 'UK Responsible Person'), ('Marking', 'CE accepted for a transition period; UKCA available')],
                'reqs': [
                    ('Registration', 'Devices registered with the MHRA before they are placed on the GB market.'),
                    ('UK Responsible Person', 'Appointed by manufacturers outside the UK and named on the label.'),
                    ('Marking', 'CE or UKCA, depending on the route and the transition rules.'),
                    ('Post-market surveillance', 'GB-specific PMS requirements apply.'),
                    ('Northern Ireland', 'EU rules apply, with UKNI marking in some cases.'),
                ],
                'services': [
                    ('Route check', 'CE or UKCA, and what the transition means for your device.'),
                    ('Registration', 'MHRA account and device registration.'),
                    ('UKRP coordination', 'Support to appoint a UK Responsible Person and agree duties.'),
                    ('Label review', 'UK address and marking on labels and IFU.'),
                    ('PMS alignment', 'GB post-market requirements added to your system.'),
                ],
                'faq': [
                    ('Can we keep selling CE-marked devices in Great Britain?', 'For now. CE marks are accepted for a transition period with set end dates, so plan ahead.'),
                    ('Is Northern Ireland different?', 'Yes. Northern Ireland follows EU rules for devices.'),
                    ('Does UKCA need a UK body?', 'Yes, a UK Approved Body where third-party assessment applies.'),
                ],
                'related': ['intl-eu-mdr-ivdr.html', 'intl-local-representation.html', 'intl-multi-market.html'],
            },
            {'slug': 'quality-systems.html', 'existing': True, 'nav': 'MDSAP & ISO 13485', 'blurb': 'One audit, five regulators', 'icon': 'globe', 'desc': 'One MDSAP audit can serve Australia, Brazil, Canada, Japan and the U.S. ISO 13485 readiness and audit preparation.', 'tags': ['MDSAP', 'ISO 13485', 'Five regulators']},
        ]),
        ('How we approach it', [
            {
                'slug': 'intl-multi-market.html', 'nav': 'Multi-market strategy', 'blurb': 'Which market, in what order', 'icon': 'route',
                'h1': 'Planning entry into several markets',
                'title': 'Multi-market Strategy · International',
                'meta': 'Market sequencing for device makers based on existing evidence, class by market, shared quality system work and local roles.',
                'lead': 'Sequencing markets around the evidence you have, so one body of work supports more than one regulator.',
                'facts': [('Starts with', 'Product, evidence and target markets'), ('Reuses', 'Testing, clinical data, QMS'), ('Output', 'Market order and work plan'), ('Markets', 'Canada, U.S., EU, UK, MDSAP countries')],
                'reqs': [
                    ('Target list', 'Markets ranked by commercial priority.'),
                    ('Evidence inventory', 'What you already hold, mapped to each market.'),
                    ('Class by market', 'Class and pathway in each market.'),
                    ('Shared QMS', 'One quality system that meets each market’s needs.'),
                    ('Local roles', 'Representatives and importers each market requires.'),
                ],
                'services': [
                    ('Market map', 'Class, pathway and local roles for each target market.'),
                    ('Evidence reuse plan', 'Which tests and data serve several markets.'),
                    ('Sequence and budget', 'Order of work with budget ranges.'),
                    ('Quality system plan', 'MDSAP and ISO 13485 steps lined up.'),
                ],
                'faq': [
                    ('Which market should come first?', 'Often the one where your evidence is closest to ready, weighed against where you sell.'),
                    ('Can one test report serve every market?', 'Often, if the standards and versions match what each regulator expects.'),
                    ('Do we need a separate file per market?', 'Yes, but much of the content can be shared.'),
                ],
                'related': ['regulatory-strategy.html', 'quality-systems.html', 'intl-eu-mdr-ivdr.html'],
            },
            {
                'slug': 'intl-local-representation.html', 'nav': 'Local representation', 'blurb': 'In-country roles by market', 'icon': 'badge',
                'h1': 'Local representatives and in-country roles',
                'title': 'Local Representation · International',
                'meta': 'U.S. Agent, EU Authorised Representative, UK Responsible Person and other in-country roles: what each market needs and how to set it up.',
                'lead': 'Who you need on the ground in each market, and how to set the role up.',
                'facts': [('U.S.', 'U.S. Agent'), ('EU', 'Authorised Representative'), ('UK', 'UK Responsible Person'), ('Others', 'Australian sponsor, Brazil registration holder, Japan MAH')],
                'reqs': [
                    ('Role per market', 'Legal role, duties and liability as each market defines them.'),
                    ('Written mandate', 'An agreement setting out tasks and information flow.'),
                    ('Access to documents', 'The representative can reach the technical documentation they need.'),
                    ('Named where required', 'On labels, registrations or both.'),
                    ('Changes', 'Updates filed if the representative changes.'),
                ],
                'services': [
                    ('Role map', 'Which roles each market needs for your products.'),
                    ('Partner checks', 'Questions to ask and documents to request before appointing.'),
                    ('Mandate review', 'Draft agreement checked for its regulatory content.'),
                    ('Hand-over pack', 'What the representative needs from day one.'),
                ],
                'faq': [
                    ('Can one provider cover several markets?', 'Some cover the EU and UK together; others work in one market only.'),
                    ('Who carries liability?', 'It depends on the market. In the EU, the authorised representative can share liability with the manufacturer.'),
                    ('Does Canada need a local representative for devices?', 'There is no equivalent role. The manufacturer holds the MDL, and importers and distributors hold an MDEL.'),
                ],
                'related': ['us-fda-agent.html', 'intl-eu-mdr-ivdr.html', 'intl-uk-mhra.html'],
            },
        ]),
    ],
}


def all_topics():
    """Yield (market_key, group_name, topic) for every menu entry, in menu order."""
    for key, m in MARKETS.items():
        for gname, topics in m['groups']:
            for t in topics:
                yield key, gname, t


def by_slug():
    out = {}
    for k, _, t in all_topics():
        out.setdefault(t['slug'], (k, t))
    return out
